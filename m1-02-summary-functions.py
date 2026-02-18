#Task 2
def validate_keys(records):
    required_keys = {
        "ticket_id",
        "customer_id",
        "category",
        "resolution_minutes",
        "escalated"
    }

    bad_indices = []

    for index, record in enumerate(records):
        if not required_keys.issubset(record.keys()):
            bad_indices.append(index)
    return bad_indices


def invalid_resolution(records):
    bad_indices = []

    for index, record in enumerate(records):
        value = record.get("resolution_minutes")

        if (
                value is None or
                not isinstance(value, int) or
                value < 0):
            bad_indices.append(index)

    return bad_indices

#Task 4
def average_resolution_by_category(cleaned):
    totals = {}
    counts = {}

    for record in cleaned:
        cat = record["category"]
        time = record["resolution_minutes"]

        totals[cat] = totals.get(cat, 0) + time
        counts[cat] = counts.get(cat, 0) + 1

    averages = {cat: totals[cat] / counts[cat] for cat in totals}

    # Validation check
    assert sum(counts.values()) == len(cleaned)

    return averages


def tickets_per_customer(cleaned_records):
    counts = {}

    for record in cleaned_records:
        cust = record["customer_id"]
        counts[cust] = counts.get(cust, 0) + 1

    # Validation check
    assert sum(counts.values()) == len(cleaned_records)

    return counts


def escalation_rates(cleaned_records):
    total = len(cleaned_records)
    escalated_total = 0

    category_counts = {}
    category_escalated = {}

    for record in cleaned_records:
        cat = record["category"]
        esc = record["escalated"]
        if esc:
            escalated_total += 1
        category_counts[cat] = category_counts.get(cat, 0) + 1
        category_escalated[cat] = category_escalated.get(cat, 0) + (1 if esc else 0)

    overall_rate = escalated_total / total if total > 0 else 0
    category_rates = {cat: category_escalated[cat] / category_counts[cat] for cat in category_counts}

    # Validation check
    assert sum(category_counts.values()) == total

    return overall_rate, category_rates
