# Retail Sales

## Four-Step Dimensional Design Process

### Step 1: Select the Business Process

A Business Process is a low-level activity performed by an organization. To understand yout organization's business processes, there are several common characteristics:
- Expresed as action verbs
- Supported by an operationall system
- Generate or Capture KPI
- Triggered by an input and result in an output

### Step 2: Declare the Grain

Next, we need to declare what the grain for every fact table would be. This means specifying what an individual fact table represents. The grain should be expressed in business terms, these are some examples:
- One row per scan of an individual product on a customer's sales transaction
- One row per line item on a bill from a doctor
- One row per individual boarding pass scanned at an airport gate
- One row per bank account each month
- One row per daily snapshot of the inventory level for each item in the warehouse

### Step 3: Identify the Dimensions

Fact tables need to be decorated with dim tables to represent all possible descriptions. After the grain is clearly declared, identifying the dimension is a pretty simple process since they represent the 5W + 1H associated with the event. Common examples are date, product, customer, employee, and facility. 

### Step 4: Identify the Facts

Finally we identify the facts that will be required. Facts are measurements that usually are numeric additive figures such as quantity or price. While considering the facts, it is important to cosider both business requirements and the source data. Ignorance would lead to the failure of the DW/BI. 

> Facts with different grain should NEVER be combined into one fact table. 

## Retail Case Study

Here is a summary of the case:
- About the Business
  - Large grocery chain
  - 100 stores across 5 states
  - Multiple departments in each store
  - Around 60,000 SKUs in each store
- Data Collection
  - POS system scans
  - Vendor deliveries
- Unique Condition: Promotions
  - Temporary price reduction
  - Ads in newspapers
  - Displays in the grocery store
  - Coupons

### Four Step Dimensional Design Process
1. Business Process: POS retail sales transactions
2. Declare the Grain: One row per product in a POS transaction
3. Identify the Dimensions:
   1. Product - Primary Dimension*
   2. Transaction - Primary Dimension*, Degenerate Dimension**
   3. Datetime
   5. Store
   6. Promotion
   7. Cashier
   8. Method of Payment
4. Identify the Facts: 
   1. Sales Quantitiy
   2. Regular Unit Price
   3. Discount Unit Price
   4. Net Unit Price
   5. Extended Discount Dollar Amount
   6. Extended Sales Dollar Amount
   7. Extended Cost Dollar Amount
   8. Extended Gross Profit Dollar Amount***

> ***Primary Dimension** determines the grain of the fact table. Other dimensions are additional dimension that does not create new rows, but provide additional description for the row. If a additional dimension violates the grain by causing additional row, the grain statement needs to be revisited.

> ** **Degenerate Dimensions** are dimensions that does not have its own dimension table.

> *** **Derived Facts** are facts that can be calculated from other facts, on this case: $\text{Gross Profit} = \text{Sales} - \text{Cost}$. It is usually the better to calculate inside of the DW system rather than BI system. To prevent different calculation methods, which lead to different numbers. However non-additive metrics such as percentage or ratio must be computed inside of the BI app.

### Transaction Fact Tables

Transactional business processes are the most common, these facts usualy share several characteristics:
- The grain grain can be expressed in the context of the transaction (one row per transaction or one row per transaction line).
- They are oftenly sparse since not every combination will appear on each transaction.
- Even though they are sparse, transaction fact can be enormous.
- Transaction fact tends to be highly dimensional
- The metrics are typically additive as long as they are quantitiy amount rather than per unit metrics

## Dimension Table Details

### Date Dimension

Date dimensions is usually the most used and first created dimension table. It is use for most fact tables since facts is usually tracked against a certain measure of time. Here are a list of columns for Date Dimension

### Product Dimension

The product dimension describes every SKU in the grocery store. While the store currently stock 60,000 SKUs, when we account for merchandinsing schems and historical products, the dimension may have 300,000 or more rows. The dimension should be sourced from operational product master file. Retailers usually administer the master file at HQ, it is the HQ's responsibility to define the appropriate product master record.

#### Flatten Many-to-One Hierarchies

The product dimension represent many descriptive attributes of each SKU. Typically, individual SKUs roll up to brands, to categories, to departments which are many to one relationships. These relationships should be flatten, NOT normalized into multiple tables. 

#### Attributes with Embedded Meaning

Operational codes usually have meaning based on its numbers, number 1-4 may mean year, 5-7 category, etc. These operational codes should be preserved and its meaning should be broken down.

#### Numeric Values as Attributes or Facts

Sometimes there are numeric values that don't clearly fall into the fact or dimension attribute categories. A classic example is product price, it is a numeric value however it changes infrequently. If the value is used for calculation then is should be placed on fact tables, if it is used for filtering it should be place on dim tables, if both then put it on both. 

### Store Dimension

The store dimension describes every store in the grocery chain. Unlike product that have a master file, there may not be a comprehensive store master file. With these kind of data, the DW team must assemble the necessary components from multiple operational sources. For this case, the retail may have a real estate department that can help defining a store master file.  

### Promotion Dimension

The promotion dimension descrives the promotion conditions under which a product is sold. It includes price reductions, end aisle displays, newspaper ads, and coupons. This dimension is often called a *causal dimension* because it describes factors thought to cause a change in product sales. Since the dimension consist of the combination of multiple promotions, if the promotions are not highly correlated it would have a lot of rows to accomodate the combination of promotions. Therefore it can also be seperated into four seperate dimensions. Both are a viable option with its own drawbacks. 

#### Null Foreign Keys, Attributes, and Facts

Not all off the product that the consumer buys is under a promotion, therefore we need an indicator to show the no promotion condition. We cannot assign null since it will violate the integrity of the fact table, therefore a unique key such as -2 or -1 are usually placed. And this unique key should be added into the dimension with its own description to indicate the no promotion condition. The usual descritive value is "not applicable" or "unknown". However on fact tables keep them as null since nulls will be properly handled by summarization/aggregation functions. 

### Other Retail Sales Dimension



### Degenerate Dimensions for Transaction Numbers
### Date Dimension

## Retail Schema in Action

## Retail Schema Extensibility

## Factless Fact Tables

## Dimension and Fact Table Keys

## Resisting Normailzation Urges

## Summary