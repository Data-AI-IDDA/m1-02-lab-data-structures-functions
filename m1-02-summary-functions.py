def checking_required_tickets(records):
    required_tickets = {"Ticket_id", "Category", "Priority", "Status", "Resolution_Minutes"}

    errors = []

    for i in range(len(records)):
        record = records[i]

        for key in required_tickets:
            if key not in record:
                errors.append(i)

    return errors

def invalid_minutes(minutes):

    invalid_data_index = []
    invalid_data = []
    
    
    for i in range(len(minutes)):
        value = minutes[i]["Resolution_Minutes"]
        if value == None or value == "Unknown" or value < 0:
            invalid_data_index.append(i)
            invalid_data.append(value)

    return invalid_data,invalid_data_index

def average_category(categories):

    totals = {}
    counts = {}

    for i in categories:
        category = i["Category"]
        minutes = i["Resolution_Minutes"]

        if minutes is None:
            continue

        if category not in totals:
            totals[category] = 0
            counts[category] = 0

        totals[category] += minutes
        counts[category] += 1

    averages = {}

    for category in totals:
        averages[category] = totals[category] / counts[category]

    return averages

def count_customer(count):

    customer_counts = {}

    for i in count:
        customer = i["Customer_id"]

        if customer not in customer_counts:
            customer_counts[customer] = 0

        customer_counts[customer] += 1

    if sum(customer_counts.values()) == len(tickets):
        print("True")

    return customer_counts


def escalation_rate(rate):

    totals = {}
    escalations = {}

    for i in rate:
        category = i["Category"]

        if category not in totals:
            totals[category] = 0
            escalations[category] = 0

        totals[category] += 1

        if i["Escalated"] == True:
            escalations[category] += 1

    rates = {}

    for category in totals:
        rates[category] = escalations[category] / totals[category]

    if sum(totals.values()) == len(tickets):
        print("True")

    return rates
