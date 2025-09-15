months = ["Month 1", "Month 2", "Month 3"]
total_sales = [62000.00, 75000.00, 60000.00]
prod_cost = [42500.00, 50000.00, 45500.00]
profits = []
for month, sales, cost in zip(months, total_sales, prod_cost):
    profit = sales - cost
    profits.append(profit)
    print(f"Profit {month}: {profit:,.0f}")

total_profit = sum(profits)
print(f"Total Profit for 3 months: {total_profit:,.0f}")

