def find_missing_keys(tickets):
    bad_indices = []
    for idx, record in enumerate(tickets):
        if not required_keys.issubset(record.keys()):
            bad_indices.append(idx)
    return bad_indices
def find_invalid(tickets):
    invalid_records = []
    for dct in tickets:
        resolution = dct.get('resolution_minutes')
        if not isinstance(resolution, int) or resolution <= 0:
            invalid_records.append(dct.copy())
    return invalid_records
def clean_tickets(raw_tickets):
    cleaned = []
    for ticket in raw_tickets:
        resolution = ticket.get("resolution_minutes")
        category = ticket.get("category")
        if not isinstance(resolution, int) or resolution <= 0:
            continue   
        if isinstance(category, str):
            normalized_category = category.strip().lower()
        else:
            normalized_category = "unknown"
        cleaned_ticket = ticket.copy()
        cleaned_ticket["resolution_minutes"] = resolution
        cleaned_ticket["category"] = normalized_category
        cleaned.append(cleaned_ticket)
    return cleaned
def avg_resolution(cleaned_tickets):
    resolution_per_category = {}
    for dct in cleaned_tickets:
        category = dct["category"]
        resolution = dct["resolution_minutes"]
        if category not in resolution_per_category:
            resolution_per_category[category] = []
        resolution_per_category[category].append(resolution)
    average_resolution = {category: (sum(resolutions) / len(resolutions)) for category, resolutions in resolution_per_category.items()}
    return average_resolution
def count_tickets_per_customer(cleaned_tickets):
    customer_counts = {}
    for dct in cleaned_tickets:
        customer = dct["customer_id"]
        customer_counts[customer] = customer_counts.get(customer, 0) + 1
    return customer_counts
def escalation_rates(cleaned_tickets):
    total_tickets = len(cleaned_tickets)
    total_escalated = 0
    category_totals = {}
    category_escalated = {}
    
    for dct in cleaned_tickets:
        category = dct["category"]
        escalated = dct["escalated"]
        category_totals[category] = category_totals.get(category, 0) + 1
        
        if escalated:
            total_escalated += 1
            category_escalated[category] = category_escalated.get(category, 0) + 1
    overall_rate = total_escalated / total_tickets if total_tickets > 0 else 0
    by_category = {
        category: category_escalated.get(category, 0) / category_totals[category]
        for category in category_totals
    }
    
    return {
        "overall_rate": overall_rate,
        "by_category": by_category
    }
def build_report(cleaned_tickets):
    return {
        "total_tickets": len(cleaned_tickets),
        "average_resolution_per_category": avg_resolution(cleaned_tickets),
        "tickets_per_customer": count_tickets_per_customer(cleaned_tickets),
        "escalation": escalation_rates(cleaned_tickets)
    }