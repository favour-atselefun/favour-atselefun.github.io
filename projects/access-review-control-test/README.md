# Access Review Control Test

A small IT-audit style control test, built as portfolio practice.
**All data is fictional sample data** — "Northbridge Logistics" and
every account in `data/sample_access.csv` are invented for this
exercise. This is not client or employer work.

## Scenario

A fictional SME exports its user-access list (24 accounts) for a
quarterly access review. The question an auditor asks: who still has
access, should they, and can we prove someone checked?

## Method

`analyse_access.py` (Python, standard library only) tests the export
against six rules:

1. Leaver accounts still enabled — **High**
2. Privileged accounts without MFA — **High**
3. Shared accounts, where actions cannot be attributed — **High**
4. Dormant accounts (no login in over 90 days) — **Medium**
5. Finance-system access held outside Finance and IT — **Medium**
6. Access not re-attested by a manager in over 180 days — **Low**

Run it with:

```bash
python3 analyse_access.py
```

## What I produced

`findings.md` — the script's output on the sample data: 18
exceptions across 22 enabled accounts (7 high, 6 medium, 5 low),
including 3 leaver accounts still enabled and 3 privileged accounts
without MFA, each with a severity and a recommended action.

## What I learned

The highest-risk findings were not exotic. They were basic
joiner/mover/leaver hygiene: accounts that should have been switched
off, and powerful accounts missing a second factor. Writing the
rules as code also forced me to define every threshold (90 days
dormant, 180 days attestation) instead of leaving "review regularly"
vague — which is exactly the difference between a policy statement
and a testable control.

## How this maps to a GRC / IT Audit role

Access reviews are a core IT general control. This project shows
control design (rules and thresholds), evidence handling (a
repeatable script over an export, not eyeballing a spreadsheet),
risk-based severity ratings, and remediation recommendations —
the same cycle used in ISO 27001 Annex A access-control themes and
NIST CSF PR.AA, applied to sample data.
