import sqlite3

conn = sqlite3.connect("dataco.db")
cursor = conn.cursor()

# Verify data
result = cursor.execute("SELECT COUNT(*) FROM orders")
total_rows = result.fetchone()[0]
print(f"DataCo Supply Chain Analysis")
print(f"Total records: {total_rows:,}")
print("=" * 60)

# --- SECTION 1: ORDER FULFILLMENT PERFORMANCE ---
print("\n" + "=" * 60)
print("SECTION 1: ORDER FULFILLMENT PERFORMANCE")
print("=" * 60)

# 1.1 Overall delivery status breakdown
print("\n--- 1.1 Delivery Status Overview ---")
result = cursor.execute("""
    SELECT Delivery_Status,
           COUNT(*) AS order_count,
           ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 1) AS pct
    FROM orders
    GROUP BY Delivery_Status
    ORDER BY order_count DESC
""")
for row in result:
    print(f"  {row[0]}: {row[1]:,} orders ({row[2]}%)")

# 1.2 Late delivery rate by shipping mode
print("\n--- 1.2 Late Delivery Rate by Shipping Mode ---")
result = cursor.execute("""
    SELECT Shipping_Mode,
           COUNT(*) AS total_orders,
           SUM(CASE WHEN Delivery_Status = 'Late delivery' THEN 1 ELSE 0 END) AS late_orders,
           ROUND(SUM(CASE WHEN Delivery_Status = 'Late delivery' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS late_pct
    FROM orders
    GROUP BY Shipping_Mode
    ORDER BY late_pct DESC
""")
for row in result:
    print(f"  {row[0]}: {row[2]:,} late out of {row[1]:,} ({row[3]}%)")

# 1.3 Late delivery rate by market
print("\n--- 1.3 Late Delivery Rate by Market ---")
result = cursor.execute("""
    SELECT Market,
           COUNT(*) AS total_orders,
           SUM(CASE WHEN Delivery_Status = 'Late delivery' THEN 1 ELSE 0 END) AS late_orders,
           ROUND(SUM(CASE WHEN Delivery_Status = 'Late delivery' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS late_pct
    FROM orders
    GROUP BY Market
    ORDER BY late_pct DESC
""")
for row in result:
    print(f"  {row[0]}: {row[3]}% late delivery rate")

# 1.4 Orders with negative profit that were also delivered late
print("\n--- 1.4 Late AND Unprofitable Orders ---")
result = cursor.execute("""
    SELECT COUNT(*) AS problem_orders,
           ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 1) AS pct_of_total
    FROM orders
    WHERE Delivery_Status = 'Late delivery'
    AND CAST(Order_Profit_Per_Order AS REAL) < 0
""")
row = result.fetchone()
print(f"  Orders that were both late AND lost money: {row[0]:,} ({row[1]}% of all orders)")

# --- SECTION 2: PRODUCT PROFITABILITY ---
print("\n" + "=" * 60)
print("SECTION 2: PRODUCT PROFITABILITY")
print("=" * 60)

# 2.1 Profitability by category
print("\n--- 2.1 Profit by Product Category ---")
result = cursor.execute("""
    SELECT Category_Name,
           COUNT(*) AS num_orders,
           ROUND(SUM(CAST(Order_Profit_Per_Order AS REAL)), 2) AS total_profit,
           ROUND(AVG(CAST(Order_Profit_Per_Order AS REAL)), 2) AS avg_profit
    FROM orders
    GROUP BY Category_Name
    ORDER BY total_profit DESC
""")
for row in result:
    print(f"  {row[0]}: {row[1]:,} orders | Total: ${row[2]:,.2f} | Avg: ${row[3]:,.2f}")

# 2.2 Loss-making products
print("\n--- 2.2 Top 10 Loss-Making Products ---")
result = cursor.execute("""
    SELECT Product_Name,
           Category_Name,
           COUNT(*) AS num_orders,
           ROUND(SUM(CAST(Order_Profit_Per_Order AS REAL)), 2) AS total_loss
    FROM orders
    GROUP BY Product_Name, Category_Name
    HAVING total_loss < 0
    ORDER BY total_loss ASC
    LIMIT 10
""")
for row in result:
    print(f"  {row[0]} ({row[1]}): ${row[3]:,.2f} loss across {row[2]:,} orders")

# 2.3 Products with high volume but negative profit
print("\n--- 2.3 High-Volume Loss Makers (>50 orders, negative profit) ---")
result = cursor.execute("""
    SELECT Product_Name,
           COUNT(*) AS num_orders,
           ROUND(SUM(CAST(Order_Profit_Per_Order AS REAL)), 2) AS total_profit,
           ROUND(AVG(CAST(Order_Profit_Per_Order AS REAL)), 2) AS avg_profit
    FROM orders
    GROUP BY Product_Name
    HAVING num_orders > 50 AND total_profit < 0
    ORDER BY total_profit ASC
""")
for row in result:
    print(f"  {row[0]}: {row[1]:,} orders, ${row[2]:,.2f} total, ${row[3]:,.2f} per order")

# 2.4 Profit comparison: above vs below category average
print("\n--- 2.4 Products vs Category Average Profit ---")
result = cursor.execute("""
    SELECT Product_Name,
           Category_Name,
           ROUND(AVG(CAST(Order_Profit_Per_Order AS REAL)), 2) AS product_avg_profit,
           (SELECT ROUND(AVG(CAST(Order_Profit_Per_Order AS REAL)), 2)
            FROM orders o2
            WHERE o2.Category_Name = orders.Category_Name) AS category_avg_profit
    FROM orders
    GROUP BY Product_Name, Category_Name
    HAVING product_avg_profit < category_avg_profit * 0.5
    ORDER BY product_avg_profit ASC
    LIMIT 10
""")
print("  Products performing at less than half their category's average profit:")
for row in result:
    print(f"  {row[0]} ({row[1]}): ${row[2]:,.2f} vs category avg ${row[3]:,.2f}")

    # --- SECTION 3: MARKET PERFORMANCE ---
print("\n" + "=" * 60)
print("SECTION 3: MARKET PERFORMANCE")
print("=" * 60)

# 3.1 Revenue and profit by market
print("\n--- 3.1 Market Revenue and Profit ---")
result = cursor.execute("""
    SELECT Market,
           COUNT(*) AS num_orders,
           ROUND(SUM(CAST(Sales_per_customer AS REAL)), 2) AS total_revenue,
           ROUND(SUM(CAST(Order_Profit_Per_Order AS REAL)), 2) AS total_profit,
           ROUND(SUM(CAST(Order_Profit_Per_Order AS REAL)) * 100.0 / 
                 SUM(CAST(Sales_per_customer AS REAL)), 1) AS profit_margin_pct
    FROM orders
    GROUP BY Market
    ORDER BY total_revenue DESC
""")
for row in result:
    print(f"  {row[0]}: {row[1]:,} orders | Revenue: ${row[2]:,.2f} | Profit: ${row[3]:,.2f} | Margin: {row[4]}%")

# 3.2 Customer segment performance by market
print("\n--- 3.2 Customer Segment by Market ---")
result = cursor.execute("""
    SELECT Market,
           Customer_Segment,
           COUNT(*) AS num_orders,
           ROUND(AVG(CAST(Order_Profit_Per_Order AS REAL)), 2) AS avg_profit
    FROM orders
    GROUP BY Market, Customer_Segment
    ORDER BY Market, avg_profit DESC
""")
current_market = ""
for row in result:
    if row[0] != current_market:
        current_market = row[0]
        print(f"\n  {current_market}:")
    print(f"    {row[1]}: {row[2]:,} orders, ${row[3]:,.2f} avg profit")

# 3.3 Market + Category combinations losing money
print("\n--- 3.3 Unprofitable Market-Category Combinations ---")
result = cursor.execute("""
    SELECT Market,
           Category_Name,
           COUNT(*) AS num_orders,
           ROUND(SUM(CAST(Order_Profit_Per_Order AS REAL)), 2) AS total_profit
    FROM orders
    GROUP BY Market, Category_Name
    HAVING total_profit < 0
    ORDER BY total_profit ASC
""")
for row in result:
    print(f"  {row[0]} + {row[1]}: ${row[3]:,.2f} loss across {row[2]:,} orders")

 


# Late delivery rate by Customer Segment
print("\n--- Late Delivery Rate by Customer Segment ---")
result = cursor.execute("""
    SELECT Customer_Segment,
           COUNT(*) AS total_orders,
           SUM(CASE WHEN Delivery_Status = 'Late delivery' THEN 1 ELSE 0 END) AS late_orders,
           ROUND(SUM(CASE WHEN Delivery_Status = 'Late delivery' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS late_pct
    FROM orders
    GROUP BY Customer_Segment
    ORDER BY late_pct DESC
""")
for row in result:
    print(f"  {row[0]}: {row[2]:,} late out of {row[1]:,} ({row[3]}%)")

print("\n--- Percentage of loss making orders by category ---")
result = cursor.execute("""
    SELECT Category_Name,
           COUNT(*) AS total_orders,
           SUM(CASE WHEN Order_Profit_Per_Order < 0 THEN 1 ELSE 0 END) AS loss_orders,
           ROUND(SUM(CASE WHEN Order_Profit_Per_Order < 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS loss_pct
    FROM orders
    GROUP BY Category_Name
    ORDER BY loss_pct DESC
""")
for row in result:
    print(f"  {row[0]}: {row[2]:,} loss out of {row[1]:,} ({row[3]}%)")


       # --- SUMMARY ---
    print("\n" + "=" * 60)
    print("KEY FINDINGS SUMMARY")
    print("=" * 60)
    print("""
    1. FULFILLMENT: 
    2. PROFITABILITY: [Write your finding after running the queries]  
    3. MARKETS: [Write your finding after running the queries]
    """)

conn.close()