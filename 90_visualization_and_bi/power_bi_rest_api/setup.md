# Setup Guide — Power BI Embed with RLS

This guide walks through everything needed to run the Power BI REST API project in this
folder: where to find the Azure / Power BI identifiers used in `.env`, how to enable a
service principal, and how to run and call the API.

The project follows Microsoft's **embed for your customers** (app-owns-data) pattern:

- A **Flask** server authenticates to Microsoft Entra ID using a **service principal**
  (client credentials) via `msal`.
- The server calls the **Power BI REST API** to get the report's embed URL and to mint a
  short-lived **embed token**.
- The embed token carries an **RLS identity** (the viewer's email + role), so every user
  sees only the rows their role is allowed to see.
- The browser renders the report with the **Power BI JavaScript SDK**.

```
Browser (index.html) ── POST /get-embed-config {email} ──▶ Flask (token_generator.py)
        ▲                                                        │
        │                  embed_url + embed_token                │ MSAL client-credentials
        └─────────────────────────────────────────────────────────┤
                                                                  ▼
                                   Microsoft Entra ID ──▶ Power BI REST API (GenerateToken + RLS)
```

## Prerequisites

- A Microsoft Entra ID (Azure AD) tenant and an account that can register apps.
- A Power BI account (Pro or PPU) to create/manage the workspace, and a **Power BI
  admin** for the tenant-setting step (Part 2.1) if your account isn't admin already.
- A Power BI **workspace** containing a **report** and its **dataset**, with an **RLS role**
  already defined (see [Part 3](#part-3--find-the-power-bi-ids)).
- Python **3.12** and [`uv`](https://docs.astral.sh/uv/) installed.

> **Capacity note:** embedding in development/test works without a paid capacity.
> Moving to production requires an **A, EM, or P SKU** capacity (or Fabric F64+).

---

## Part 1 — Azure / Microsoft Entra ID values

### 1.1 Create an app registration

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Go to **Microsoft Entra ID → App registrations → New registration**.
3. **Name**: something like `powerbi-embed-demo`.
4. **Supported account types**: *Accounts in this organizational directory only*
   (single-tenant).
5. Click **Register**.

### 1.2 Find `CLIENT_ID` and `TENANT_ID`

After registering, you land on the app's **Overview** page:

- `CLIENT_ID` = **Application (client) ID**
- `TENANT_ID` = **Directory (tenant) ID**

### 1.3 Create the client secret (`CLIENT_SECRET`)

1. In the app registration, go to **Certificates & secrets → Client secrets →
   New client secret**.
2. Give it a description and an expiration period, then **Add**.
3. **Copy the Value immediately** — it is only displayed once and cannot be viewed again.

> ⚠️ **Do not add API permissions** for this app. Per Microsoft's current guidance, a
> service principal authenticating with its own credentials does not use delegated or
> application permissions — adding them "can cause errors that are hard to troubleshoot".

---

## Part 2 — Enable the service principal in Power BI

The service principal (your app registration) needs two things to talk to the Power BI API:

### 2.1 Allow service principals in the tenant

1. Sign in to the [Power BI service](https://app.powerbi.com) as a **Power BI admin**.
2. Go to **Settings (gear) → Admin portal → Tenant settings → Developer settings**.
3. Enable **Allow service principals to use Power BI APIs**.
4. (Recommended) Restrict it to a **specific security group** instead of the whole
   organization — create the group in Entra ID and add your app's service principal to it.

### 2.2 Add the service principal to your workspace

1. In the Power BI service, open your **workspace → More options (⋯) → Workspace access**.
2. **Add people**, search for the app registration's **name** (apps appear in the picker),
   and give it **Member** access.

   PowerShell alternative:

   ```powershell
   # Requires the Power BI management cmdlets (MicrosoftPowerBIMgmt)
   Import-Module MicrosoftPowerBIMgmt
   Connect-PowerBIServiceAccount

   $spObjectId = "<service-principal-object-id>" # Entra ID → Enterprise applications → your app → Object ID
   Add-PowerBIWorkspaceUser -Id "<WORKSPACE_ID>" -AccessRight Member `
     -PrincipalType App -Identifier $spObjectId
   ```

> Notes: **My Workspace is not supported** for service principals; you can't sign in to
> the Power BI portal as the service principal; enabling the tenant setting requires Power
> BI admin rights.

---

## Part 3 — Find the Power BI IDs

Open the report in the Power BI service and read the GUIDs from the browser URL:

```
https://app.powerbi.com/groups/<WORKSPACE_ID>/reports/<REPORT_ID>
```

- `WORKSPACE_ID` = the GUID after `/groups/`
- `REPORT_ID` = the GUID after `/reports/`

For the dataset:

1. In the workspace, go to the **dataset (semantic model) → ⋯ → Settings**.
   The URL contains the dataset GUID, e.g.
   `https://app.powerbi.com/groups/<WORKSPACE_ID>/datasets/<DATASET_ID>`.
2. Alternative — query the REST API (you'll need a Power BI access token):

   ```bash
   curl -s -H "Authorization: Bearer <access_token>" \
     "https://api.powerbi.com/v1.0/myorg/groups/<WORKSPACE_ID>/datasets"
   ```

### The RLS role (`RLS_ROLE_NAME`)

RLS roles are defined in **Power BI Desktop**:

1. Open the report in Power BI Desktop.
2. Go to **Modeling → Manage roles → New**, and write a DAX row filter, e.g. the standard
   dynamic-RLS pattern:

   ```dax
   [Country] = LOOKUPVALUE('Users'[Country], 'Users'[Email], USERPRINCIPALNAME())
   ```

3. **Publish** the report to the workspace so the role ships with the dataset.

> The role names in `src/users.csv` — the **column headers** (e.g. `Branch_RLS`,
> `Regional_RLS`, `Area_RLS`, `Product_RLS`) — must match the Power BI role names
> **exactly** (case-sensitive). Every non-empty value in a column is a user that can
> claim that role, so if you add or rename a role in Power BI Desktop, update the
> header in `users.csv` (and vice versa).

> RLS only takes effect because the code passes the viewer's `username` + `roles` as the
> **effective identity** in the `GenerateToken` call. If no identity were supplied,
> viewers would see the full (unfiltered) dataset.

---

## Part 4 — Run it

### 4.1 Configure the environment

```bash
cp .env.example .env
```

Fill in the values from Parts 1–3 (`RLS_ROLE_NAME` is no longer required — roles come
from the `users.csv` column headers).

### 4.2 Start the API

```bash
uv sync
uv run python src/token_generator.py
```

The Flask server starts at `http://127.0.0.1:5000` (debug mode).

### 4.3 Serve the frontend

```bash
cd src
python -m http.server 8000
```

Open `http://localhost:8000`, pick a user from the dropdown, and the report embeds with
that user's RLS-filtered data. The dropdown is populated from `src/users.csv`.

---

## Part 5 — Use the API directly

**Endpoint:** `POST http://127.0.0.1:5000/get-embed-config`

**Request body** (JSON):

```json
{ "email": "KOTA", "role": "Branch_RLS" }
```

> `email` is the selected user and `role` is the selected RLS level (a `users.csv`
> column header, e.g. `Branch_RLS`). The user can be any value in that column — a
> branch (`KOTA`), region (`Regional 0`), area (`Area 3`) or product (`CS New`).

**Example:**

```bash
curl -s -X POST http://127.0.0.1:5000/get-embed-config \
  -H "Content-Type: application/json" \
  -d '{"email": "KOTA", "role": "Branch_RLS"}'
```

**Success response (200):**

```json
{
  "report_id": "11111111-1111-1111-1111-111111111111",
  "embed_url": "https://app.powerbi.com/reportEmbed?reportId=...&groupId=...",
  "embed_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9..."
}
```

**Error responses:**

- `400` — `{"error": "Email is required"}` (empty/missing `email`) or
  `{"error": "Role is required"}` (empty/missing `role`)
- `404` — `{"error": "User '<user>' not found in users.csv"}` or
  `{"error": "User '<user>' is not a member of role '<role>'"}`
- `500` — `{"error": "Authentication failed", "details": {...}}` or
  `{"error": "Failed to get report metadata" | "Failed to generate embed token", "details": "..."}`

**How it works under the hood:**

1. The server authenticates to Entra ID with `CLIENT_ID` + `CLIENT_SECRET`
   (client-credentials flow).
2. `GET /v1.0/myorg/groups/{workspace}/reports/{report}` → `embedUrl`.
3. `POST .../reports/{report}/GenerateToken` with `accessLevel: "View"` and an
   `identities` entry `{username: user, roles: [selected_role], datasets: [DATASET_ID]}`.
4. The browser receives the token and calls `powerbi.embed(...)`.

**Notes:**

- RLS roles are **not hardcoded** anymore. They come from `src/users.csv`: each
  **column name is an RLS role** and its **cell values are the users** (e.g. role
  `Branch_RLS` contains users like `KOTA`, role `Product_RLS` contains `CS New`).
  The server validates that the selected user belongs to the selected role and
  passes **exactly that role** to `GenerateToken`.
- The UI has two dependent dropdowns filled from the same file: **RLS Level**
  (one of the columns) and **User** (the values in that column).
- Embed tokens are **short-lived (~1 hour)** and minted fresh for every request — that's
  why the frontend calls the API on each dropdown selection instead of reusing a token.

---

## Troubleshooting

| Symptom | Likely cause / fix |
|---|---|
| `AADSTS7000215` / `AADSTS700016` | Wrong `CLIENT_SECRET`, `CLIENT_ID`, or `TENANT_ID`. Re-check Part 1. |
| `403` on the report metadata call | Service principal not enabled in tenant settings (Part 2.1), not added to the workspace (Part 2.2), or added with too little access. |
| `Authentication failed` in the API response | `token_result` has no `access_token`; inspect `details` — often the client secret expired. |
| `Failed to generate embed token` | Wrong `DATASET_ID`, or the dataset has no role named exactly `RLS_ROLE_NAME`. |
| RLS isn't filtering data | Role-name mismatch (case-sensitive), or the identity isn't passed in `GenerateToken`. |
| Frontend shows `Access Denied` | Server not running, wrong `API_URL` in `src/script.js`, or CORS blocked (the server enables CORS via `flask-cors`). |
| `Could not load users.csv` | Open the page through `http://localhost:8000`, not `file://`. |
| Reports/datasets missing | Service principals cannot use **My Workspace**. |

---

## References

- [Embed Power BI content with service principal and an application secret](https://learn.microsoft.com/en-us/power-bi/developer/embedded/embed-service-principal)
- [Register a Power BI Embedded app](https://learn.microsoft.com/en-us/power-bi/developer/embedded/register-app)
- [Permission tokens needed to embed a Power BI app](https://learn.microsoft.com/en-us/power-bi/developer/embedded/embed-tokens)
- [Security features in Power BI embedded analytics (RLS / OLS)](https://learn.microsoft.com/en-us/power-bi/developer/embedded/embedded-row-level-security)
- [Power BI REST API reference](https://learn.microsoft.com/en-us/rest/api/power-bi/)
