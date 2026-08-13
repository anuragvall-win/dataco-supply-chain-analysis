# DataCo Supply Chain SQL Analysis

A structured SQL analysis of the DataCo Smart Supply Chain dataset (541,557 orders), uncovering fulfillment bottlenecks, unprofitable products, and market performance patterns. Built with Python and SQLite.

## Why I Built This

I wanted to demonstrate the ability to take a large, real-world dataset and extract actionable business insights using SQL. As someone building expertise in supply chain analytics, this project reflects the kind of analysis a supply chain data analyst would do — connecting data points across fulfillment, product performance, and market operations to identify what needs fixing.

## What It Does

- Loads a 541K-row supply chain CSV into a SQLite database
- Runs 15+ structured SQL queries across three analysis areas
- Produces a terminal-based report with formatted findings
- Identifies specific products, shipping modes, and market-category combinations that need attention

## Key Findings

1. **54.8% of orders are delivered late, but First Class shipping is 95.3% late** — the fulfillment problem is concentrated by shipping mode, not by market or customer segment. First Class is essentially a broken service.
2. **Only 3 products are net loss-makers**, but categories like Men's Clothing and Health & Beauty have 23-24% of individual orders losing money — suggesting a discounting or returns problem.
3. **All 5 markets operate at nearly identical 12% margins with uniform 10% discounts** — indicating a one-size-fits-all global strategy that likely leaves money on the table.

Full analysis and recommendations: [findings.md](findings.md)

## Tech Stack

- **Python** — data loading and output formatting
- **SQLite** — database engine
- **SQL** — all analysis queries (SELECT, JOIN, GROUP BY, HAVING, CASE WHEN, subqueries)

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/anuragvall-win/dataco-supply-chain-analysis.git
   cd dataco-supply-chain-analysis
   ```

2. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis) and place `DataCoSupplyChainDataset.csv` in the project folder.

3. Load the data:
   ```bash
   python load_data.py
   ```

4. Run the analysis:
   ```bash
   python analysis.py
   ```

## Project Structure

```
dataco-supply-chain-analysis/
├── README.md              # Project overview
├── findings.md            # Detailed findings and recommendations
├── load_data.py           # CSV to SQLite loader
├── analysis.py            # All SQL queries and analysis
├── requirements.txt       # Dependencies
├── .gitignore             # Excludes data files
└── examples/
    └── sample_output.txt  # Example analysis output
```

## Analysis Structure

```
Section 1: Order Fulfillment Performance
├── Delivery status breakdown (54.8% late overall)
├── Late delivery rate by shipping mode (95.3% First Class)
├── Late delivery rate by market (~55% uniform)
├── Late delivery rate by customer segment (~55% uniform)
└── Late AND unprofitable order overlap (10.3%)

Section 2: Product Profitability
├── Profit by product category (50+ categories)
├── Top loss-making products (3 products)
├── High-volume loss makers
├── Products vs category average profit
└── Loss-making order percentage by category

Section 3: Market Performance
├── Revenue and profit by market (5 markets, ~12% margin)
├── Customer segment performance by market
└── Unprofitable market-category combinations (2 found)
```

## SQL Techniques Used

- Aggregate functions (SUM, AVG, COUNT, MIN, MAX)
- GROUP BY with single and multiple columns
- HAVING for group-level filtering
- CASE WHEN for conditional counting (late delivery rates, loss-making order percentages)
- Subqueries in SELECT, WHERE, FROM, and HAVING
- CAST for type conversion on text-stored numerical data
- Percentage calculations using subqueries for denominators
- JOINs between derived tables for query performance optimization
- Data exploration queries for quality assessment

## What I Learned

- Real datasets require exploration before analysis — checking column names, data types, value formats, and missing data before writing queries
- Correlated subqueries that work on small datasets can freeze on 500K+ rows — rewriting them as JOINs between derived tables solved the performance problem
- Data quality issues are themselves findings — uniform 10% discounts across all markets raised the question of whether the company is optimizing regionally
- The most impactful analysis moves from broad patterns to specific action items — not just "deliveries are late" but "First Class shipping is 95.3% late and should be suspended"
- CAST is essential when CSV data loads everything as text — forgetting it produces wrong calculations silently

## Future Improvements

- Add time-series analysis to identify trends by month and year
- Build a Power BI dashboard visualizing the key findings
- Connect to the Claude API to generate natural language summaries of SQL results
- Add customer-level analysis for retention and lifetime value
- Investigate correlation between late delivery and order cancellation rates

## About

Built as part of an AI and data analytics learning curriculum. I am an MBA student at SP Jain School of Global Management, building technical skills in SQL, Python, and AI to bridge business strategy and data-driven decision making in supply chain and manufacturing.
