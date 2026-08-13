# DataCo Supply Chain Analysis — Key Findings

## Overview

Analysis of 541,557 supply chain orders spanning 5 global markets (Europe, LATAM, Pacific Asia, USCA, Africa), 50+ product categories, and 3 customer segments. Total revenue: ~$99.2M. Total profit: ~$11.9M (12% margin).

## Finding 1: Fulfillment Is Broken — and Shipping Mode Is the Culprit

54.8% of all orders (296,931) are delivered late. But the problem is not uniform — it concentrates heavily by shipping mode:

- First Class: 95.3% late (79,539 of 83,442 orders)
- Second Class: 76.6% late
- Same Day: 45.7% late
- Standard Class: 38.1% late

Meanwhile, late delivery rates across markets (54.4%–55.2%) and customer segments (54.7%–55.1%) are nearly identical. This tells us the root cause is tied to how shipping modes are managed — not where customers are or who they are.

First Class at 95.3% late is essentially a broken service. Customers paying a premium for faster shipping are almost guaranteed to receive late deliveries.

Additionally, 10.3% of all orders (55,659) are both late AND unprofitable — these orders lose money and damage customer trust simultaneously.

4.3% of all orders (23,262) are cancelled outright.

**Recommendation:** Suspend or restructure First Class shipping immediately. Audit Second Class operations. Investigate whether "late" classification is a logistics failure or a promise gap (unrealistic delivery windows set at order time).

## Finding 2: Product Losses Are Concentrated, Not Widespread

The portfolio is broadly profitable across all 50+ categories. However, losses concentrate in specific products:

- SOLE E35 Elliptical (Strength Training): $2,895 loss across 45 orders
- Bushnell Pro X7 Jolt Slope Rangefinder (Kids' Golf Clubs): $768 loss across 33 orders
- SOLE E25 Elliptical (Basketball): $509 loss across 30 orders

These are the only products with net negative total profit. No products with more than 50 orders are net loss-makers.

By category, the highest rate of loss-making orders is in Men's Clothing (24.0%), Health and Beauty (23.5%), and Video Games (21.6%). These categories aren't net unprofitable, but roughly 1 in 4-5 orders in them loses money — likely due to discounting or returns.

Only 2 market-category combinations are actively unprofitable:
- LATAM + As Seen on TV: $1,196 loss across 78 orders
- Africa + Boxing & MMA: $453 loss across 93 orders

**Recommendation:** Reprice or discontinue the three loss-making products. For categories with high loss-order rates (20%+), investigate whether the issue is aggressive discounting, high return rates, or incorrect cost allocation. Exit the two unprofitable market-category combinations.

## Finding 3: Markets Are Remarkably Consistent — Almost Too Consistent

All five markets operate at nearly identical profit margins (11.5%–12.4%) and average profit per order ($20–$24). Customer segment performance within each market follows similar patterns.

| Market | Orders | Revenue | Profit | Margin |
|--------|--------|---------|--------|--------|
| Europe | 150,756 | $29.3M | $3.5M | 12.0% |
| LATAM | 154,782 | $27.7M | $3.4M | 12.2% |
| Pacific Asia | 123,780 | $22.3M | $2.6M | 11.5% |
| USCA | 77,397 | $13.7M | $1.7M | 12.4% |
| Africa | 34,842 | $6.2M | $0.8M | 12.2% |

This uniformity is surprising. Different markets have different cost structures, competitive environments, and price sensitivities. Identical margins suggest the company is applying a global pricing strategy without local optimization. There may be margin upside in markets where customers would accept higher prices, and volume upside in markets where lower prices would drive growth.

Discount rates are also uniform at 10% across all markets, reinforcing the one-size-fits-all hypothesis.

**Recommendation:** Pilot market-specific pricing in one region (USCA or Africa, given smaller order volumes) to test price elasticity. Review whether uniform discounting is leaving money on the table in less price-sensitive markets.

## Methodology

- **Data:** DataCo Smart Supply Chain Dataset (Kaggle, 541,557 rows)
- **Tools:** Python, SQLite, SQL
- **Analysis approach:** Structured SQL queries across three pillars — fulfillment, profitability, and market performance. Each section moves from broad overview to specific problem identification. All monetary values in USD.
