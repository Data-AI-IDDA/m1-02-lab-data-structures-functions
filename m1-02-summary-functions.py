# 2
invalid_tickets = []
def validate_presence_of_fields(data):
    required_fileds = ["ticket_id", "customer_id", "category", "resolution_minutes", "escalated"]
    for ticket in data:
        global invalid_tickets
        for field in required_fileds:
            if field not in ticket:
                invalid_tickets.append(ticket)
                break
    return invalid_tickets

def validate_resolution_minutes(data):
    for ticket in data:
        global invalid_tickets
        if ticket["resolution_minutes"] is None:
            invalid_tickets.append(ticket)
        elif not isinstance(ticket["resolution_minutes"],int) or ticket["resolution_minutes"]<0:
            invalid_tickets.append(ticket)
    return invalid_tickets

#4
def average_resolution_time_per_category(data):
    category_times_means={}
    for ticket in data:
        ticket_category=ticket.get("category")
        duration=ticket.get("resolution_minutes")
        if ticket_category and isinstance(duration, (int, float)):
            if ticket_category not in category_times_means:
                category_times_means[ticket_category]={"total_duration":0, "count":0}
            category_times_means[ticket_category]["total_duration"]+=duration
            category_times_means[ticket_category]["count"]+=1
    averages={}
    for category, stats in category_times_means.items():
        averages[category]=stats["total_duration"]/stats["count"]
    return averages

def counts_of_tickets_per_customer(data):
    counts_of_tickets_per_customer={}
    for ticket in data:
        customer_id=ticket.get("customer_id")
        if customer_id not in counts_of_tickets_per_customer:
            counts_of_tickets_per_customer[customer_id]=1
        else:
            counts_of_tickets_per_customer[customer_id]+=1
    return counts_of_tickets_per_customer

def escalation_rate_overall_and_by_category(data):
    overall_esc_count=0
    categories_total={}
    categories_esc={}
    for ticket in data:
        ticket_category=ticket.get("category")
        ticket_isesc=ticket.get("escalated")
        categories_total[ticket_category]=categories_total.get(ticket_category,0)+1
        if ticket_isesc is True:
            overall_esc_count+=1
            categories_esc[ticket_category]=categories_esc.get(ticket_category,0)+1
    total_tickets=len(data)
    if total_tickets==0:
        overall_rate=0
    else:
        overall_rate=(overall_esc_count/total_tickets)*100
    categories_rate={}
    for ticket_category in categories_total:
        total=categories_total[ticket_category]
        esc=categories_esc.get(ticket_category,0)
        categories_rate[ticket_category]=(esc/total)*100
    return round(overall_rate,2), categories_rate