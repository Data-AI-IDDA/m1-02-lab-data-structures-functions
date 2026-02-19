def get_average_resolution_per_category(data):
    """Computes the average resolution time for each category."""
    category_totals = {}
    category_counts = {}
    
    for ticket in data:
        cat = ticket['category']
        res = ticket['resolution_minutes']
        
        # Accumulate total minutes and count per category
        category_totals[cat] = category_totals.get(cat, 0) + res
        category_counts[cat] = category_counts.get(cat, 0) + 1
        
    # Compute averages: Total / Count
    averages = {cat: category_totals[cat] / category_counts[cat] for cat in category_totals}
    return averages

# Compute the summary
avg_resolution_times = get_average_resolution_per_category(cleaned_tickets_list)
print("Average Resolution Times per Category:", avg_resolution_times)
# 1. Check if the number of categories is within expected bounds (we defined 4 categories)
assert len(avg_resolution_times) <= 4, "Error: More categories found than expected!"

# 2. Logic Check: Ensure all values in the dictionary are positive numbers
for cat, avg in avg_resolution_times.items():
    assert avg >= 0, f"Error: Negative average resolution time found for {cat}!"

print("Validation successful: All checks passed.")