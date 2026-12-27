"""Access-review control test on fictional sample data.

Reads a user-access export (CSV) and flags exceptions an IT auditor
would raise: leavers still enabled, dormant accounts, privileged
accounts without MFA, shared accounts, finance-system access held
outside Finance/IT, and access not re-attested by a manager in
180 days. Standard library only.

Usage: python3 analyse_access.py [csv_path]
"""

import csv
import sys
from pathlib import Path

DORMANT_DAYS = 90
ATTESTATION_DAYS = 180
FINANCE_ALLOWED_DEPARTMENTS = {"Finance", "IT"}


def find_exceptions(rows):
    exceptions = []
    for row in rows:
        if row["account_status"] != "enabled":
            continue
        user = row["username"]
        if row["employment_status"] == "left":
            exceptions.append((user, "High", "Leaver account still enabled"))
        if int(row["last_login_days_ago"]) > DORMANT_DAYS:
            exceptions.append(
                (user, "Medium", f"Dormant: no login for {row['last_login_days_ago']} days")
            )
        if row["privileged"] == "yes" and row["mfa_enabled"] == "no":
            exceptions.append((user, "High", "Privileged account without MFA"))
        if row["shared_account"] == "yes":
            exceptions.append((user, "High", "Shared account — actions cannot be attributed"))
        if (
            row["finance_system_access"] == "yes"
            and row["department"] not in FINANCE_ALLOWED_DEPARTMENTS
        ):
            exceptions.append(
                (user, "Medium", f"Finance-system access held by {row['department']}")
            )
        if int(row["last_attested_days_ago"]) > ATTESTATION_DAYS:
            exceptions.append(
                (user, "Low", f"Access not manager-attested for {row['last_attested_days_ago']} days")
            )
    order = {"High": 0, "Medium": 1, "Low": 2}
    return sorted(exceptions, key=lambda e: (order[e[1]], e[0], e[2]))


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data" / "sample_access.csv"
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    enabled = [r for r in rows if r["account_status"] == "enabled"]
    exceptions = find_exceptions(rows)
    counts = {level: sum(1 for e in exceptions if e[1] == level) for level in ("High", "Medium", "Low")}

    print("# Access review — findings (fictional sample data)")
    print()
    print(f"- Accounts reviewed: {len(rows)} ({len(enabled)} enabled)")
    print(f"- Exceptions: {len(exceptions)} "
          f"({counts['High']} high, {counts['Medium']} medium, {counts['Low']} low)")
    print()
    print("| Account | Severity | Finding |")
    print("|---|---|---|")
    for user, severity, finding in exceptions:
        print(f"| {user} | {severity} | {finding} |")
    print()
    print("Recommended actions: disable leaver accounts the same day employment ends;")
    print("enforce MFA on every privileged account and retire shared accounts;")
    print("review dormant accounts monthly; re-attest all access every six months,")
    print("with finance-system access limited to Finance and IT.")


if __name__ == "__main__":
    main()
