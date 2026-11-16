import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    import os

    import msal
    import pandas as pd
    import requests
    from dotenv import load_dotenv

    load_dotenv()
    return msal, os, pd, requests


@app.cell
def _(msal, os, requests):
    def get_powerbi_embed_config(
        workspace_id, report_id, dataset_id, rls_role, user_email
    ):
        """
        Generates a Power BI Embed URL and Embed Token with Dynamic RLS.
        """

        CLIENT_ID = os.getenv("CLIENT_ID")
        CLIENT_SECRET = os.getenv("CLIENT_SECRET")
        TENANT_ID = os.getenv("TENANT_ID")

        # 1. Authenticate with Azure to get an Access Token
        authority = f"https://login.microsoftonline.com/{TENANT_ID}"
        app = msal.ConfidentialClientApplication(
            CLIENT_ID, authority=authority, client_credential=CLIENT_SECRET
        )

        token_result = app.acquire_token_for_client(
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
        report_url = f"https://api.powerbi.com/v1.0/myorg/groups/{workspace_id}/reports/{report_id}"
        report_response = requests.get(report_url, headers=headers)

        if report_response.status_code != 200:
            return {
                "error": "Failed to get report metadata",
                "details": report_response.text,
            }

        embed_url = report_response.json().get("embedUrl")

        # 3. Generate the Embed Token with RLS Identity
        embed_token_url = f"https://api.powerbi.com/v1.0/myorg/groups/{workspace_id}/reports/{report_id}/GenerateToken"

        payload = {
            "accessLevel": "View",
            "identities": [
                {
                    "username": user_email,
                    "roles": [rls_role],
                    "datasets": [dataset_id],
                }
            ],
        }

        token_response = requests.post(embed_token_url, headers=headers, json=payload)

        if token_response.status_code == 200:
            return {
                "report_id": report_id,
                "embed_url": embed_url,
                "embed_token": token_response.json().get("token"),
            }
        else:
            return {
                "error": "Failed to generate embed token",
                "details": token_response.text,
            }

    return (get_powerbi_embed_config,)


@app.cell
def _(get_powerbi_embed_config, os, pd):
    user_emails = [
        "Daan@gmail.com",
        "WTC@gmail.com",
        "Tangerang@gmail.com",
        "Serang@gmail.com",
    ]

    all_configs = []

    for email in user_emails:
        result = get_powerbi_embed_config(
            workspace_id=os.getenv("WORKSPACE_ID"),
            report_id=os.getenv("REPORT_ID"),
            dataset_id=os.getenv("DATASET_ID"),
            rls_role=os.getenv("RLS_ROLE_NAME"),
            user_email=email,
        )

        if "error" not in result:
            all_configs.append(
                {
                    "UserEmail": email,
                    "EmbedURL": result["embed_url"],
                    "EmbedToken": result["embed_token"],
                    "Status": "Success",
                }
            )
        else:
            all_configs.append(
                {
                    "UserEmail": email,
                    "EmbedURL": None,
                    "EmbedToken": None,
                    "Status": f"Error: {result['error']}",
                }
            )

    df = pd.DataFrame(all_configs)
    df.to_csv("pbi_tokens.csv", index=False)
    df


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
