import os

import msal
import pandas as pd
import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS

# Load variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

# --- CONFIGURATION ---
WORKSPACE_ID = os.getenv("WORKSPACE_ID")
REPORT_ID = os.getenv("REPORT_ID")
DATASET_ID = os.getenv("DATASET_ID")

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TENANT_ID = os.getenv("TENANT_ID")

# --- Row-Level Security ---
# RLS roles are read from `users.csv`: each *column name* is an RLS role and
# the *values* in that column are the users who belong to it.
RLS_USERS_CSV = os.path.join(os.path.dirname(__file__), "users.csv")


def load_rls_mapping(csv_path=RLS_USERS_CSV):
    """Build a {user: {role, ...}} lookup from users.csv.

    Column headers are the RLS role names and the cell values are the users.
    A user may appear under several columns (roles) and then gets all of them.
    """
    if not os.path.exists(csv_path):
        return {}

    df = pd.read_csv(csv_path, dtype=str)
    mapping = {}

    for column in df.columns:
        role = column.strip()
        for raw_value in df[column].dropna():
            user = str(raw_value).strip()
            if user:
                mapping.setdefault(user, set()).add(role)

    return mapping


RLS_MAPPING = load_rls_mapping()


def get_powerbi_embed_config(rls_roles, user_email):
    """
    Generates a Power BI Embed URL and Embed Token with Dynamic RLS.
    """
    authority = f"https://login.microsoftonline.com/{TENANT_ID}"

    # Use a different name than 'app' to avoid conflict with Flask
    msal_app = msal.ConfidentialClientApplication(
        CLIENT_ID, authority=authority, client_credential=CLIENT_SECRET
    )

    # 1. Authenticate with Azure to get an Access Token
    token_result = msal_app.acquire_token_for_client(
        scopes=["https://analysis.windows.net/powerbi/api/.default"]
    )

    if "access_token" not in token_result:
        return {"error": "Authentication failed", "details": token_result}

    access_token = token_result["access_token"]
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }

    # 2. Get the Report Embed URL
    report_url = f"https://api.powerbi.com/v1.0/myorg/groups/{WORKSPACE_ID}/reports/{REPORT_ID}"
    report_response = requests.get(report_url, headers=headers)

    if report_response.status_code != 200:
        return {
            "error": "Failed to get report metadata",
            "details": report_response.text,
        }

    embed_url = report_response.json().get("embedUrl")

    # 3. Generate the Embed Token with RLS Identity
    embed_token_url = f"https://api.powerbi.com/v1.0/myorg/groups/{WORKSPACE_ID}/reports/{REPORT_ID}/GenerateToken"

    payload = {
        "accessLevel": "View",
        "identities": [
            {
                "username": user_email,
                "roles": rls_roles,
                "datasets": [DATASET_ID],
            }
        ],
    }

    token_response = requests.post(embed_token_url, headers=headers, json=payload)

    if token_response.status_code == 200:
        return {
            "report_id": REPORT_ID,
            "embed_url": embed_url,
            "embed_token": token_response.json().get("token"),
        }
    else:
        return {
            "error": "Failed to generate embed token",
            "details": token_response.text,
        }


@app.route("/get-embed-config", methods=["POST"])
def get_config():
    data = request.json or {}
    user_email = (data.get("email") or "").strip()
    rls_level = (data.get("rls_role") or "").strip()

    if not user_email:
        return jsonify({"error": "Email is required"}), 400

    if not rls_level:
        return jsonify({"error": "Role is required"}), 400

    # Validate against users.csv: the column name is the RLS role and the
    # (non-empty) values in that column are the users who belong to it.
    users_roles = RLS_MAPPING.get(user_email, set())

    if not users_roles:
        return jsonify({"error": f"User '{user_email}' not found in users.csv"}), 404

    if rls_level not in users_roles:
        return jsonify({"error": f"User '{user_email}' is not a member of role '{rls_level}'"}), 404

    config = get_powerbi_embed_config([rls_level], user_email)

    # Return 500 if there's an error in the config generation
    if "error" in config:
        return jsonify(config), 500

    return jsonify(config)


if __name__ == "__main__":
    app.run(port=5000, debug=True)
