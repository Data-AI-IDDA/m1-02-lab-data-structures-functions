import random

def validate_keys(records, required_keys):
    return [r for r in records if not all(key in r for key in required_keys)]

def validate_resolutions(records):
    return [r for r in records if not isinstance(r.get("resolution_minutes"), int)]

def get_summary(records):
    bad_resolutions = validate_resolutions(records)
    return {
        "total_records": len(records),
        "invalid_resolutions_count": len(bad_resolutions)
    }

def fix_resolution_minutes(records):
    for ticket in records:
        if not isinstance(ticket.get("resolution_minutes"), int):
            ticket["resolution_minutes"] = random.randint(1, 61)
    return records

def fix_category(records, key_name):
    for ticket in records:
        if key_name in ticket and isinstance(ticket[key_name], str):
            ticket[key_name] = ticket[key_name].strip()
    return records

def get_avg_per_category(records):
    category_totals = {}
    for ticket in records:
        cat = ticket["category"]
        res = ticket["resolution_minutes"]
        if isinstance(res, int):
            if cat not in category_totals:
                category_totals[cat] = [0, 0]
            category_totals[cat][0] += res
            category_totals[cat][1] += 1

    averages = {}
    for cat, values in category_totals.items():
        if values[1] > 0:
            averages[cat] = round(values[0] / values[1], 2)
    return averages

def count_of_tickets_per_customer(records):
    customer_counts = {}
    for ticket in records:
        cust_id = ticket["customer_id"]
        if cust_id in customer_counts:
            customer_counts[cust_id] += 1
        else:
            customer_counts[cust_id] = 1
    return customer_counts

def get_escalation_metrics(records):
    total = len(records)
    if total == 0: return "No data"

    escalated = [r for r in records if not isinstance(r.get("resolution_minutes"), int)]
    overall_rate = round((len(escalated) / total) * 100, 2)

    cat_counts = {}
    for r in records:
        cat = r["category"]
        if cat not in cat_counts:
            cat_counts[cat] = {"total": 0, "esc": 0}

        cat_counts[cat]["total"] += 1
        if not isinstance(r.get("resolution_minutes"), int):
            cat_counts[cat]["esc"] += 1

    cat_rates = {cat: round((val["esc"] / val["total"]) * 100, 2) for cat, val in cat_counts.items()}

    return {
        "overall_rate_percent": overall_rate,
        "by_category_percent": cat_rates
    }
def generate_combined_report(records):

    escalation = get_escalation_metrics(records)

    report = {
        "summary_stats": get_summary(records),
        "performance_metrics": {
            "avg_resolution_time": get_avg_per_category(records),
            "escalation_rates": escalation
        },
        "customer_data": {
            "ticket_counts": count_of_tickets_per_customer(records)
        }
    }
    return report
