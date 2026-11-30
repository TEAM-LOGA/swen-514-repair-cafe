"""Seed the standard environment from the private four-account roster."""
import json
import os
from datetime import datetime, timedelta, timezone

from seed_cognito_users import cognito, roster
from seed_volunteer_demo import FIXTURES, repair_fixture, seed_repair


def main():
    emails = sorted(roster(), key=str.casefold)
    if len(emails) < 4:
        raise SystemExit("Standard setup requires at least four distinct roster accounts.")
    identities = {}
    for role, email in zip(("requester", "requester-b", "volunteer-a", "volunteer-b"), emails):
        account = {"UserPoolId": os.environ["COGNITO_POOL_ID"], "Username": email}
        user = cognito("admin-get-user", account)
        identities[role] = {"sub": next(a["Value"] for a in user["UserAttributes"] if a["Name"] == "sub")}
        if role.startswith("volunteer"):
            cognito("admin-add-user-to-group", {**account, "GroupName": "Volunteers"})
    tables = json.loads(os.environ["DEMO_TABLE_NAMES"])
    today = datetime.now(timezone.utc).replace(microsecond=0)
    for days, fixture in enumerate(FIXTURES, 1):
        request, note = repair_fixture(fixture, identities, today - timedelta(days=days))
        seed_repair(request, note, tables)


if __name__ == "__main__":
    main()
