# Cross-Tool Verification (Part E)

Python, SQL and Excel were run independently on the same 16 tickets.
SLA rule: a ticket is breached only when `status = Closed` AND `resolution_hours > sla_hours`.

| Metric | Python | SQL | Excel | Match? |
| --- | --- | --- | --- | --- |
| Total tickets | 16 | 16 | 16 | Yes |
| Open tickets | 4 | 4 | 4 | Yes |
| Closed tickets | 12 | 12 | 12 | Yes |
| SLA breaches | 4 | 4 | 4 | Yes |
| Average resolution hours | 13.5 | 13.50 | 13.50 | Yes |
| Hardware tickets | 4 | 4 | 4 | Yes |
| Software tickets | 4 | 4 | 4 | Yes |
| Access tickets | 4 | 4 | 4 | Yes |
| Network tickets | 4 | 4 | 4 | Yes |
| HR tickets | 4 | 4 | 4 | Yes |
| Finance tickets | 4 | 4 | 4 | Yes |
| IT tickets | 4 | 4 | 4 | Yes |
| Sales tickets | 4 | 4 | 4 | Yes |

## Supporting detail

- Breached tickets: 102 (30h > 24h), 104 (5h > 4h), 109 (10h > 8h), 111 (9h > 8h)
- Open tickets (not counted as breached): 103, 108, 113, 116
- Average = 162 total hours / 12 closed tickets = 13.5
- Priority counts: Low 3, Medium 5, High 5, Critical 3
- Differences shown only as `13.5` vs `13.50` are display formatting, not real differences.
