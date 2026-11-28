# Smart IT Helpdesk Analytics & Assistant

Integrated practical: the same 16 helpdesk tickets analysed independently in
**Python, SQL and Excel**, plus a simple **FAQ / rule-based assistant** and a **Git & GitHub** workflow.
Python, SQL and Excel are not connected to each other - matching answers are the verification.

## Files

| File | Purpose |
| --- | --- |
| `helpdesk_python.py` | Part A - 15 Python tasks (standard library; optional Pandas extension) |
| `helpdesk_sql.sql` | Part B - CREATE TABLE, INSERT and 15 SQL queries |
| `helpdesk_excel.xlsx` | Part C - tickets, SLA_Result formulas, analysis, dashboard, verification sheet |
| `helpdesk_ai_assistant.py` | Part D - JSON request, FAQ retrieval, rule-based agent |
| `comparison_results.md` | Part E - Python vs SQL vs Excel comparison |
| `test_helpdesk.py` | Unit tests used by GitHub Actions |
| `.github/workflows/python-ci.yml` | Syntax check + unit tests on every push / PR |

## How to run

```bash
python helpdesk_python.py          # analytics report
python helpdesk_ai_assistant.py    # JSON + FAQ + agent demo (asks one question)
python -m unittest discover -v     # run tests
```

SQL: paste `helpdesk_sql.sql` into an online SQL editor (MySQL 8 / PostgreSQL / SQLite 3.25+).
Excel: open `helpdesk_excel.xlsx` (sheets: Dashboard, Tickets, Analysis, Verification).

## Key results

Total 16 | Open 4 | Closed 12 | SLA breaches 4 (tickets 102, 104, 109, 111) | Average resolution 13.5 hours

## SLA rule

A ticket is breached only when it is **Closed** and `resolution_hours > sla_hours`. Open tickets are *Pending*.

## Limitations

The assistant is keyword-based and does not use an LLM, embeddings or external APIs.
