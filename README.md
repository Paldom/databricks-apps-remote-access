# databricks-apps-remote-access

Call Databricks App endpoints remotely using service principal M2M OAuth

## Why OAuth (not a PAT)?

Databricks Apps sit behind the workspace's OAuth proxy, so the `Authorization: Bearer <token>` header must carry an **OAuth** access token — not a Personal Access Token. A PAT will return 401 or redirect to a login page.

The Databricks SDK's `Config.authenticate()` helper obtains and auto-refreshes OAuth tokens, so you don't have to manage token lifecycle manually.

## Prerequisites: create a service principal

1. **Create a service principal** in your Databricks account:
   Account Console → Settings → Service principals → Add service principal.
2. **Generate an OAuth secret** for it:
   Service principal → Secrets → Generate secret → copy the **client ID** and **secret**.
3. **Grant "Can Use" permission** on the target app:
   Workspace → Apps → *your app* → Permissions → Add → select the service principal.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
cp .env.example .env
# Edit .env with your values
```

```
DATABRICKS_HOST=<you-databricks-host>
DATABRICKS_CLIENT_ID=<your-sp-client-id>
DATABRICKS_CLIENT_SECRET=<your-sp-client-secret>
APP_URL=https://<your-app-base-url>
```

## Usage

```bash
uv run call_app.py
```

If `/health` isn't exposed by your app, edit the path in `main()` (or pass `/`) to confirm reachability first.

## Permissions

The caller (user or service principal) must have **"Can Use"** permission on the app in the Databricks workspace, otherwise you'll get 403.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| 401 / redirect to login | Using a PAT instead of an OAuth token |
| 403 | Caller lacks "Can Use" permission on the app |
| Token expires after ~1h | Use the SDK (`config.authenticate()`) instead of raw `databricks auth token` output — it refreshes automatically |
