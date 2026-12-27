# Access review — findings (fictional sample data)

- Accounts reviewed: 24 (22 enabled)
- Exceptions: 18 (7 high, 6 medium, 5 low)

| Account | Severity | Finding |
|---|---|---|
| i.adams | High | Privileged account without MFA |
| k.wilson | High | Leaver account still enabled |
| o.carter | High | Leaver account still enabled |
| ops-shared | High | Privileged account without MFA |
| ops-shared | High | Shared account — actions cannot be attributed |
| r.brown | High | Privileged account without MFA |
| t.davies | High | Leaver account still enabled |
| g.king | Medium | Dormant: no login for 101 days |
| h.roberts | Medium | Finance-system access held by Marketing |
| k.wilson | Medium | Dormant: no login for 140 days |
| l.evans | Medium | Dormant: no login for 120 days |
| t.davies | Medium | Dormant: no login for 95 days |
| v.mitchell | Medium | Finance-system access held by Sales |
| d.thomas | Low | Access not manager-attested for 190 days |
| f.green | Low | Access not manager-attested for 195 days |
| k.wilson | Low | Access not manager-attested for 200 days |
| ops-shared | Low | Access not manager-attested for 300 days |
| t.davies | Low | Access not manager-attested for 210 days |

Recommended actions: disable leaver accounts the same day employment ends;
enforce MFA on every privileged account and retire shared accounts;
review dormant accounts monthly; re-attest all access every six months,
with finance-system access limited to Finance and IT.
