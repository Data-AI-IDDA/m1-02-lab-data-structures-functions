def validate_required_keys(records):
    required_keys = {
        "ticket_id",
        "customer_id",
        "category",
        "resolution_minutes",
        "escalated"
    }

    bad_indices = []

    for i, record in enumerate(records):
        if set(record.keys()) != required_keys:
            bad_indices.append(i)

    return bad_indices


def find_invalid_resolutions(records):
    bad_indices = []

    for i, record in enumerate(records):
        value = record.get("resolution_minutes")

        if not isinstance(value, int) or value < 0:
            bad_indices.append(i)

    return bad_indices

def average_resolution_by_category(records):
    totals = {}
    counts = {}

    for record in records:
        cat = record["category"]
        res = record["resolution_minutes"]

        totals[cat] = totals.get(cat, 0) + res
        counts[cat] = counts.get(cat, 0) + 1

    return {cat: totals[cat] / counts[cat] for cat in totals}


def ticket_count_per_customer(records):
    customer_counts = {}

    for record in records:
        cust = record["customer_id"]
        customer_counts[cust] = customer_counts.get(cust, 0) + 1

    return customer_counts


def escalation_rates(records):
    total = len(records)
    escalated_total = 0

    category_totals = {}
    category_escalated = {}

    for record in records:
        cat = record["category"]
        esc = record["escalated"]

        if esc:
            escalated_total += 1

        category_totals[cat] = category_totals.get(cat, 0) + 1

        if esc:
            category_escalated[cat] = category_escalated.get(cat, 0) + 1

    overall_rate = escalated_total / total if total > 0 else 0

    category_rates = {
        cat: category_escalated.get(cat, 0) / category_totals[cat]
        for cat in category_totals
    }

    return {
        "overall_rate": overall_rate,
        "by_category": category_rates
    }

def build_final_report(records):
    avg_resolution = average_resolution_by_category(records)
    customer_counts = ticket_count_per_customer(records)
    escalation_summary = escalation_rates(records)

    return {
        "total_records": len(records),
        "average_resolution_by_category": avg_resolution,
        "top_5_customers_by_ticket_volume": dict(
            sorted(customer_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        ),
        "escalation": escalation_summary
    }