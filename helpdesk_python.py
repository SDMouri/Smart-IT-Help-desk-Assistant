
import json

tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24},
]

VALID_STATUSES = ("Open", "Closed")


def count_by_status(tickets, status):
    if status not in VALID_STATUSES:
        print(f"  Invalid status '{status}'. Valid values: {', '.join(VALID_STATUSES)}")
        return None

    return sum(1 for t in tickets if t["status"] == status)


def get_sla_breaches(tickets):
    return [
        t["ticket_id"] for t in tickets
        if t["status"] == "Closed"
        and t["resolution_hours"] is not None
        and t["resolution_hours"] > t["sla_hours"]
    ]


def department_summary(tickets):
    summary = {}

    for t in tickets:
        summary[t["department"]] = summary.get(t["department"], 0) + 1

    return summary


def count_by(tickets, field, order=None):
    counts = {}

    for t in tickets:
        counts[t[field]] = counts.get(t[field], 0) + 1

    if order:
        return {k: counts.get(k, 0) for k in order}

    return dict(sorted(counts.items()))


def average_resolution(tickets):
    hours = [
        t["resolution_hours"] for t in tickets
        if t["status"] == "Closed" and t["resolution_hours"] is not None
    ]

    return sum(hours) / len(hours) if hours else 0


def main():
    print("Task 1 - Ticket IDs:")

    for t in tickets:
        print(" ", t["ticket_id"])

    total = len(tickets)
    print("\nTask 2 - Total tickets:", total)

    open_count = count_by_status(tickets, "Open")
    closed_count = count_by_status(tickets, "Closed")
    print("\nTask 3 - Open:", open_count, "| Closed:", closed_count)

    print("\nTask 4 - By priority:", count_by(tickets, "priority", ["Low", "Medium", "High", "Critical"]))
    print("\nTask 5 - By department:", count_by(tickets, "department"))
    print("\nTask 6 - By category:", count_by(tickets, "category"))

    avg = round(average_resolution(tickets), 2)
    print("\nTask 7 - Average resolution hours (Closed only):", avg)

    print("\nTask 8 - SLA breached closed tickets:")
    breaches = get_sla_breaches(tickets)

    for t in tickets:
        if t["ticket_id"] in breaches:
            print(f"  Ticket {t['ticket_id']} ({t['employee']}): {t['resolution_hours']}h > SLA {t['sla_hours']}h")

    print("\nTask 9 - Critical tickets:")

    for t in tickets:
        if t["priority"] == "Critical":
            print(f"  {t['employee']} - ticket {t['ticket_id']}")

    print("\nTask 10 - count_by_status(tickets, 'Open'):", count_by_status(tickets, "Open"))
    print("Task 11 - get_sla_breaches(tickets):", get_sla_breaches(tickets))
    print("Task 12 - department_summary(tickets):", department_summary(tickets))

    print("\nTask 13 - Invalid status handling:")
    result = count_by_status(tickets, "Pending")
    print("  Returned:", result)

    report = {
        "total": total,
        "open": open_count,
        "closed": closed_count,
        "sla_breaches": len(breaches),
        "average_resolution_hours": avg,
    }

    print("\nTask 14 - report dictionary:", report)
    print("\nTask 15 - report as JSON:")
    print(json.dumps(report, indent=4))

    try:
        import pandas as pd
    except ImportError:
        print("\nPandas not installed - skipping optional extension A3.")
        return

    df = pd.DataFrame(tickets)

    print("\n--- Optional A3: Pandas ---")
    print("Total:", len(df))
    print(df["status"].value_counts().to_dict())
    print(df.groupby("department").size().to_dict())
    print(df.groupby("category").size().to_dict())

    closed = df[df["status"] == "Closed"]

    print("Average resolution (Closed):", round(closed["resolution_hours"].mean(), 2))
    print("Breaches:", closed[closed["resolution_hours"] > closed["sla_hours"]]["ticket_id"].tolist())


if __name__ == "__main__":
    main()
