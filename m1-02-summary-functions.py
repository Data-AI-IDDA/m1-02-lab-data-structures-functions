
#task 2
def check_keys(records):
    required = ["ticket_id", "customer_id", "category", "resolution_minutes", "escalated"]
    invalid=[]

    for i,r in enumerate(records):
        
        if not all(k in r for k in required):
            invalid.append(i)

    return invalid
    


def invalid_record(records):

    invalid=[]
    for r in records:
        val=r["resolution_minutes"]
        if not isinstance(val,int) or val<0:
            invalid.append(r)

    return invalid


#task3


def cleaned_records(records):
   
    valid_res = [r["resolution_minutes"] for r in records
                 if isinstance(r["resolution_minutes"], int) and r["resolution_minutes"] > 0]
    mean_res = int(sum(valid_res) / len(valid_res)) if valid_res else 60

    cleaned = []

    for r in records:
        new_r = r.copy()  

        val = new_r.get("resolution_minutes")
        if not isinstance(val, int) or val <= 0:
            new_r["resolution_minutes"] = mean_res

        
        cat = new_r.get("category", "")
        new_r["category"] = cat.strip().lower()

        
        cleaned.append(new_r)

    return cleaned


#task 4

#funtion 1
def avg_resolution_per_category(records):
    sums = {}     
    counts = {}   

    for r in records:
        cat = r["category"]
        res = r["resolution_minutes"]


        if cat not in sums:
            sums[cat] = 0
            counts[cat] = 0

        sums[cat] += res
        counts[cat] += 1

    
    avg_per_cat = {}
    for cat in sums:
        avg_per_cat[cat] = sums[cat] / counts[cat]

    
    total_count = sum(counts.values())
    if total_count != len(records):
        print("Warning: category counts do not match total records!")


    return avg_per_cat


#function 2
def count_ticket_per_customer(records):
    count={}

    for r in records:
        customer=r["customer_id"]


        if customer not in count:
            count[customer]=0
        count[customer]+=1


    return count
        

#function 3

def escalation_rates(records):

    total = len(records)
    escalated_total = 0
    by_category_counts = {}
    by_category_escalated = {}

    for r in records:
        cat = r["category"]
        esc = r["escalated"]

    
        if cat not in by_category_counts:
            by_category_counts[cat] = 0
            by_category_escalated[cat] = 0

        by_category_counts[cat] += 1
        if esc:
            escalated_total += 1
            by_category_escalated[cat] += 1

    
    overall_rate = escalated_total / total if total else 0


    by_category_rate = {}
    for cat in by_category_counts:
        by_category_rate[cat] = by_category_escalated[cat] / by_category_counts[cat]

    
    if not (0 <= overall_rate <= 1):
        print("Warning: overall escalation rate is invalid!")
    if sum(by_category_counts.values()) != total:
        print("Warning: category counts do not match total records!")

    return {"overall": overall_rate, "by_category": by_category_rate}



#task 5


def build_final_report(records):
    report = {
        "average_resolution_per_category": avg_resolution_per_category(records),
        "ticket_count_per_customer": count_ticket_per_customer(records),
        "escalation_rates": escalation_rates(records)
    }

    return report
    
            

