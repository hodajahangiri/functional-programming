from rich.console import Console
console = Console()
# Task 3: Filter Function with Customer Data
customers = [
    {'name': 'Alice Johnson', 'total_spent': 1250, 'orders': 8, 'vip_member': True},
    {'name': 'Bob Smith', 'total_spent': 750, 'orders': 12, 'vip_member': False},
    {'name': 'Carol Davis', 'total_spent': 2100, 'orders': 15, 'vip_member': True},
    {'name': 'David Wilson', 'total_spent': 450, 'orders': 3, 'vip_member': False},
    {'name': 'Emma Brown', 'total_spent': 980, 'orders': 7, 'vip_member': False},
    {'name': 'Frank Miller', 'total_spent': 1800, 'orders': 20, 'vip_member': True}
]

# TODO: Use filter() to find customers who qualify for premium promotion
# Criteria: (total_spent >= 1000 AND orders >= 5) OR vip_member == True
premium_customers = list(filter(lambda customer: (customer['total_spent'] >= 1000 and customer['orders'] >= 5) or (customer['vip_member'] == True), customers))


console.print("\n[blue] =============== Task 3: Filter Function =========== ")
# Test your result
console.print("Premium Customers [blue]for[/blue] Special Promotion:")
for customer in premium_customers:
    console.print(f"  {customer['name']} - Spent: $[red]{customer['total_spent']}[/red], Orders: [red]{customer['orders']}[/red]")
