"""
Call a Databricks App endpoint remotely.

Prerequisites:
  1. Create a service principal in your Databricks account
     (Account Console → Settings → Service principals → Add service principal).
  2. Generate an OAuth secret for it
     (Service principal → Secrets → Generate secret → copy client ID and secret).
  3. Grant the service principal "Can Use" permission on the target app
     (Workspace → Apps → <app> → Permissions → Add → select the SP).
  4. Populate .env with DATABRICKS_HOST, DATABRICKS_CLIENT_ID,
     DATABRICKS_CLIENT_SECRET, and APP_URL (see .env.example).

Auth: uses M2M OAuth via the Databricks SDK. A plain PAT will not work —
Databricks Apps require an OAuth token.
"""

import os
import sys

import requests
from databricks.sdk import WorkspaceClient
from dotenv import load_dotenv

load_dotenv()

APP_URL = os.environ["APP_URL"]


def get_auth_headers() -> dict:
    """Return headers with a valid OAuth bearer token for Databricks.

    Reads DATABRICKS_HOST, DATABRICKS_CLIENT_ID, and DATABRICKS_CLIENT_SECRET
    from the .env file. The SDK exchanges these for an OAuth token automatically.
    """
    w = WorkspaceClient()
    return w.config.authenticate()


def call_app(path: str = "/health") -> requests.Response:
    headers = get_auth_headers()
    url = f"{APP_URL}{path}"
    resp = requests.get(url, headers=headers, timeout=30)
    return resp


def main() -> int:
    resp = call_app("/health")
    print(f"Status: {resp.status_code}")
    print(f"Body:   {resp.text[:500]}")
    return 0 if resp.ok else 1


if __name__ == "__main__":
    sys.exit(main())
