See README.md for assignment instructions

# Case Study: SmartInventory - Preventing Stock Shortages at QuickMart Grocery
## Business Issue: The Empty Shelf Problem

### Company: QuickMart (a fictional neighborhood grocery chain)
**Problem**: Frequent stock shortages on popular items, especially during weekends and holidays, leading to lost sales and frustrated customers who switch to competitors.

### Customer Impact:
**Example**: Maria plans her weekly family dinner and visits QuickMart on Saturday at 6 PM for ingredients. The ground beef, pasta sauce, and milk are all sold out. She leaves frustrated, purchases everything at a competitor, and decides to shop elsewhere going forward.

### Root Cause Hypothesis:
Inventory is reordered based on a fixed schedule rather than actual sales patterns, and management doesn't track how quickly specific items sell at different times.

## Project Solution: Sales Pattern Analysis System
**Objective**: Generate and analyze simulated sales data to identify which items sell fastest and when, enabling data-driven inventory decisions. Complete this for at least a 90-day period.

### Tools for Beginner Programmers:
- Python, Faker (for product/sales data)
- Lovable (for visualization)
- Datetime (for time patterns)

## Required Data
You need to effectively capture `product` and `sales` information, so you will require the following pieces of information:
**Product**:
* Product ID (UUID)
* Product Name (String)
* Categories of products: `Dairy`, `Meat`, `Produce`, `Bakery`, `Beverages`, `Frozen` (Random array index)
* Base sale rate (Integer)
* Day of the week the sale took place (Date - Day Format)
* A weekend muliplies/booster (Decimal Number)

**Sales**:
* Sales date (Date)
* Day of the week (Date - Day format)
* Product ID (borrowed from `Product`)
* Product name (borrowed from `Product`)
* Category (borrowed from `Product`)
* Units sold (use `base sale rate` from `Product` but convert to integer)
* Weekend tracker (Boolean)

## How to Use the Data
1. Create a function that does the following:
    1. Create a way to store 50 `products ` worth of data
    2. Create a way to define your `categories` for later use
    3. Generates at least 50 records *iteratively* to store in `products`
        1. In doing so, assign the product a random `category`
        2. As the function iteratively generate new records, the `product` should add new pieces of data to our `products` table, including a product ID, product name, category, base sale rate, and a weekend multiplier
    4. Over a **90 day** period, the function should determine:
        1. What day of the week it is
        2. Per each product on any given day of the week, generate a random base sale rate (how many items of a product are sold in a day)
        3. Per each product, determine how much the sales boost is worth depending on the day of the week (i.e, Saturday and Sunday include a weekend boost)
        4. Per each product, determine how much the sales boost is worth depending on the month of the year (i.e, July and December include a holiday boost)
        5. After all of the above is evaluated, the `sales` should add new pieces of data to our `sales` table, including the current day, the day of the week in day format (i.e. "Monday, "Tuesday", etc), product ID, product name, number of units sold, and if the day the sale took place was a weekend day
2. Create a dataframe with `Pandas` to create a basic representation of the `sales` table
3. Use `pandas` to export a `.csv` file to be used in Lovable in the next section    

## Sample Findings from Generated Data
Use Lovable to generate a dashboard based on the following sample findings with the data generate respective to your case study:
- Top Selling Products Heatmap: Show which products sell fastest by day of week
- Category Performance Timeline: Track sales patterns for product categories over 90 days
- Weekend vs Weekday Comparison: Bar chart comparing average sales

## Expected Deliverables
1. Python script that generates and analyzes the data
2. 3 Lovable visualizations showing key patterns
3. One-page business memo with inventory recommendations
4. Presentation explaining findings to "management"