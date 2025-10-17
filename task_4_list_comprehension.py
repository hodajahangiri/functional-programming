from functools import reduce
from rich.console import Console
console = Console()
# Task 4: List Comprehensions with Sales Data


# Task 4a: Calculate Annual Totals
sales_data = [
    {'product': 'Laptop', 'q1': 150, 'q2': 180, 'q3': 160, 'q4': 200},
    {'product': 'Mouse', 'q1': 300, 'q2': 280, 'q3': 320, 'q4': 350},
    {'product': 'Keyboard', 'q1': 200, 'q2': 190, 'q3': 210, 'q4': 230},
    {'product': 'Monitor', 'q1': 80, 'q2': 95, 'q3': 85, 'q4': 110},
    {'product': 'Headphones', 'q1': 120, 'q2': 140, 'q3': 130, 'q4': 160}
]
# TODO: Use list comprehension to create a new list with annual totals
# Include product name and total_sales
# [{'product': <product name>, 'total_sales': q1 + q2 + q3 + q4}]

annual_sales = [{'product': product['product'], 'total_sales' : product['q1'] + product['q2'] + product['q3'] +product['q4']} for product in sales_data]


# Test your result
console.print("\n[blue] ============= Task 4a: Annual Sales Totals: =============")
for item in annual_sales:
    console.print(f"  {item['product']}: [red]{item['total_sales']}[/red] units")



# Task 4b: Find High-Performing Products
# TODO: Use list comprehension to find products with total sales > 600
# Return just the product names
high_performers = [product['product'] for product in annual_sales if product['total_sales'] > 600]

# Test your result
console.print("\n[blue]============== Task 4b: High-Performing Products (>[red]600[/red] units): =================")
for product in high_performers:
    print(f"  {product}")


# Task 4c: Growth Analysis
# TODO: Use list comprehension to calculate Q4 vs Q1 growth percentage
# Formula: ((Q4 - Q1) / Q1) * 100
# Include products that had positive growth
growth_analysis = [{'product': product['product'], 'growth_percentage' : ((product['q4'] - product['q1']) / product['q1']) * 100} for product in sales_data]

# Test your result
console.print("\n[blue]============== Task 4c: Products with Positive Growth (Q4 vs Q1): ============")
for item in growth_analysis:
    console.print(f"  {item['product']}: [red]{item['growth_percentage']:.1f}[/red]% growth")

