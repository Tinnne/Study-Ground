# 2. Kimball Dimensional Modeling Techniques

- [2. Kimball Dimensional Modeling Techniques](#2-kimball-dimensional-modeling-techniques)
  - [2.1. Fundamental Concepts](#21-fundamental-concepts)
    - [2.1.1. Gather Business Requirements and Data Realities.](#211-gather-business-requirements-and-data-realities)
    - [2.1.2. Collaborative Dimensional Modeling Workshops](#212-collaborative-dimensional-modeling-workshops)
    - [2.1.3. Four-Step Dimensional Design Process](#213-four-step-dimensional-design-process)
    - [2.1.4. Business Processes](#214-business-processes)
    - [2.1.5. Grain](#215-grain)
    - [2.1.6. Dimensions for Descriptive Context](#216-dimensions-for-descriptive-context)
    - [2.1.7. Facts For Measurements](#217-facts-for-measurements)
    - [2.1.8. Star Schemas and OLAP Cubes](#218-star-schemas-and-olap-cubes)
    - [2.1.9. Graceful Etensions to Dimensional Models](#219-graceful-etensions-to-dimensional-models)
  - [2.2. Basic Fact Table Techniques](#22-basic-fact-table-techniques)
    - [2.2.1. Fact Table Structure](#221-fact-table-structure)
    - [2.2.2. Additive, Semi-Additive, and Non-Additive Facts](#222-additive-semi-additive-and-non-additive-facts)
    - [2.2.3. Nulls in Fact Tables](#223-nulls-in-fact-tables)
    - [2.2.4. Conformed Facts](#224-conformed-facts)
    - [2.2.5. Transaction Fact Tables](#225-transaction-fact-tables)
    - [2.2.6. Periodic Snapshot Fact Tables](#226-periodic-snapshot-fact-tables)
    - [2.2.7. Accumulating Snapshot Fact Tables](#227-accumulating-snapshot-fact-tables)
    - [2.2.8. Factless Fact Tables](#228-factless-fact-tables)
    - [2.2.9. Aggregate Fact Tables or OLAP Cubes](#229-aggregate-fact-tables-or-olap-cubes)
    - [2.2.10. Consolidated Fact Tables](#2210-consolidated-fact-tables)
  - [2.3. Basic Dimension Table Techniques](#23-basic-dimension-table-techniques)
    - [2.3.1. Dimension Table Structure](#231-dimension-table-structure)
    - [2.3.2. Dimension Surrogate Keys](#232-dimension-surrogate-keys)
    - [2.3.3. Natural, Durable, and Supernatural Keys](#233-natural-durable-and-supernatural-keys)
    - [2.3.4. Drilling Down](#234-drilling-down)
    - [2.3.5. Degenerate Dimensions](#235-degenerate-dimensions)
    - [2.3.6. Denormalized Flattened Dimensions](#236-denormalized-flattened-dimensions)
    - [2.3.7. Multiple Hierarchies in Dimension](#237-multiple-hierarchies-in-dimension)
    - [2.3.8. Flags and Indicators as Textual Attributes](#238-flags-and-indicators-as-textual-attributes)
    - [2.3.9. Null Attributes in Dimensions](#239-null-attributes-in-dimensions)
    - [2.3.10. Calendar Date Dimensions](#2310-calendar-date-dimensions)
    - [2.3.11. Role-Playing Dimensions](#2311-role-playing-dimensions)
    - [2.3.12. Junk Dimensions](#2312-junk-dimensions)
    - [2.3.13. Snowflaked Dimensions](#2313-snowflaked-dimensions)
    - [2.3.14. Outrigger Dimensions](#2314-outrigger-dimensions)
  - [2.4. Integration via Conformed Dimensions](#24-integration-via-conformed-dimensions)
    - [2.4.1. Conformed Dimensions](#241-conformed-dimensions)
    - [2.4.2. Shrunken Dimensions](#242-shrunken-dimensions)
    - [2.4.3. Drilling Across](#243-drilling-across)
    - [2.4.4. Value Chain](#244-value-chain)
    - [2.4.5. Enterprise Data Warehouse Bus Matrix](#245-enterprise-data-warehouse-bus-matrix)
    - [2.4.6. Detailed Implementation Bus Matrix](#246-detailed-implementation-bus-matrix)
    - [2.4.7. Opportunity/Stakeholder Matrix](#247-opportunitystakeholder-matrix)
  - [2.5. Dealing with Slowly Changing Dimension Attributes](#25-dealing-with-slowly-changing-dimension-attributes)
    - [2.5.1. Type 0: Retain Original](#251-type-0-retain-original)
    - [2.5.2. Type 1: Overwrite](#252-type-1-overwrite)
    - [2.5.3. Type 2: Add New Row](#253-type-2-add-new-row)
    - [2.5.4. Type 3: Add New Attribute](#254-type-3-add-new-attribute)
    - [2.5.5. Type 4: Add Mini-Dimension](#255-type-4-add-mini-dimension)
    - [2.5.6. Type 5: Add Mini-Dimension and Type 1 Outrigger](#256-type-5-add-mini-dimension-and-type-1-outrigger)
    - [2.5.7. Type 6: Add Type 1 Attributes to Type 2 Dimension](#257-type-6-add-type-1-attributes-to-type-2-dimension)
    - [2.5.8. Type 7: Dual Type 1 and Type 2 Dimensions](#258-type-7-dual-type-1-and-type-2-dimensions)
  - [2.6. Dealing with Dimension Hierarchies](#26-dealing-with-dimension-hierarchies)
    - [2.6.1. Fixed Depth Positional Hierarchies](#261-fixed-depth-positional-hierarchies)
    - [2.6.2. Slightly Ragged/Variable Depth Hierarchies](#262-slightly-raggedvariable-depth-hierarchies)
    - [2.6.3. Ragged/Variable Depth Hierarchies with Hierarchy Bridge Tables](#263-raggedvariable-depth-hierarchies-with-hierarchy-bridge-tables)
  - [2.7. Advance Fact Table Techniques](#27-advance-fact-table-techniques)
    - [2.7.1. Fact Table Surrogate Keys](#271-fact-table-surrogate-keys)
    - [2.7.2. Centipede Fact Tables](#272-centipede-fact-tables)
    - [2.7.3. Numeric Values as Attributes or Facts](#273-numeric-values-as-attributes-or-facts)
    - [2.7.4. Lag/Duration Facts](#274-lagduration-facts)
    - [2.7.5. Header/Line Fact Tables](#275-headerline-fact-tables)
    - [2.7.6. Allocated Facts](#276-allocated-facts)
    - [2.7.7. Profit and Loss Fact Tables Using Allocations](#277-profit-and-loss-fact-tables-using-allocations)
    - [2.7.8. Multiple Currency Facts](#278-multiple-currency-facts)
    - [2.7.9. Multiple Units of Measure Facts](#279-multiple-units-of-measure-facts)
    - [2.7.10. Year to Date Facts](#2710-year-to-date-facts)
    - [2.7.11. Multiplass SQL to Avoid Fact-to-Fact Table Joins](#2711-multiplass-sql-to-avoid-fact-to-fact-table-joins)
    - [2.7.12. Timespan Tracking in Fact Tables](#2712-timespan-tracking-in-fact-tables)
    - [2.7.13. Late Arriving Facts](#2713-late-arriving-facts)
  - [2.8. Advance Dimension Techniques](#28-advance-dimension-techniques)
    - [2.8.1. Dimension-to-Dimension Table Joins](#281-dimension-to-dimension-table-joins)
    - [2.8.2. Multivalued Dimensions and Bridge Tables](#282-multivalued-dimensions-and-bridge-tables)
    - [2.8.3. Time Varying Multivalued Bridge Tables](#283-time-varying-multivalued-bridge-tables)
    - [2.8.4. Behavior Tag Time Series](#284-behavior-tag-time-series)
    - [2.8.5. Behaviour Study Groups](#285-behaviour-study-groups)
    - [2.8.6. Aggregated Facts as Dimension Attributes](#286-aggregated-facts-as-dimension-attributes)
    - [2.8.7. Dynamic Value Bands](#287-dynamic-value-bands)
    - [2.8.8. Text Comments Dimensions](#288-text-comments-dimensions)
    - [2.8.9. Multiple Time Zones](#289-multiple-time-zones)
    - [2.8.10. Measure Type Dimensions](#2810-measure-type-dimensions)
    - [2.8.11. Step Dimensions](#2811-step-dimensions)
    - [2.8.12. Hot Swappable Dimensions](#2812-hot-swappable-dimensions)
    - [2.8.13. Abstract Generic Dimensions](#2813-abstract-generic-dimensions)
    - [2.8.14. Audit Dimensions](#2814-audit-dimensions)
    - [2.8.15. Late Arriving Dimensions](#2815-late-arriving-dimensions)
  - [2.9. Special Purpose Schemas](#29-special-purpose-schemas)
    - [2.9.1. Supertype and Subtype Schemas for Heterogeneous Products](#291-supertype-and-subtype-schemas-for-heterogeneous-products)
    - [2.9.2. Real-Time Fact Tables](#292-real-time-fact-tables)
    - [2.9.3. Error Event Schemas](#293-error-event-schemas)

## 2.1. Fundamental Concepts

### 2.1.1. Gather Business Requirements and Data Realities.

Before creating a dimensional model, the team must understand the business needs and the underlying data source.

### 2.1.2. Collaborative Dimensional Modeling Workshops

Dimensional models should be designed in collaboration with domain experts and data governance representative.

### 2.1.3. Four-Step Dimensional Design Process

Dimensional models is designed with four key decisions:

- Select the business process
- Declare the grain
- Identify the dimensions
- Identify the facts

These decisions are answered while doing colaboration sessions with the users.

### 2.1.4. Business Processes

Business processes are the operational activities performed by the organization. Business processes generate events that will be translated into a fact table. Most fact table focus on the results of a single business process. Using a specific process is important since it defines the design target and declares the grain, dimension, and facts.

### 2.1.5. Grain

The grain establish what each row on the fact table represents. Atomic Grain refers to the lowest level a which the data is captured by a give business process.

### 2.1.6. Dimensions for Descriptive Context

Dimensions provide the 5W + 1H context around a business process event. Dimension tables are usually called the soul of the data warehouse since they contain the entry point and descriptive labels that enable the DW/BI system.

### 2.1.7. Facts For Measurements

Facts are the measurements that result from a business process event, which most of the time is numeric. A fact should correspond to an observable event, and not to the demands of a report.

### 2.1.8. Star Schemas and OLAP Cubes

Star schemas are dimensional structures deployed in a relational database management system. THey consist of fact tables linked to associated dimension tables via PK and FK relationships. An OLAP Cube is a dimensional structure implemented in a multidomensional database.

### 2.1.9. Graceful Etensions to Dimensional Models

Dimensional Models are resilient when data relationships change. These changes can be implemented without altering BI query or application:

- Facts consistent with the grain of an existing fact table can be added by creating new columns.
- Dimensions can be added to an existing fact table by creating new foreign key as long it does not alter the fact table's grain.
- Attributes can be added to an existing dimension table by creating new columns
- The grain of a fact can be made more atomic by adding attributes, and then restating the fact at a lower grain, while being careful to preserve the existing column names.

## 2.2. Basic Fact Table Techniques

### 2.2.1. Fact Table Structure

A fact table contains the numerice measures produced by operational measurement events. A fact table always contains foreign keys for each associated dimensions, also an optional degerate dimension and date/time stamps.

### 2.2.2. Additive, Semi-Additive, and Non-Additive Facts

Numeric measures inside of a fact table falls into three categories:

- Fully-Additive - Measures can be summed accross all of the dimensions associated with the fact table.
- Semi-Additive - Measures can be summed accross sum dimensions, but not all. (e.g: balance amounts)
- Non-Additive - Measures cannot be summed at all. (e.g: ratios)

The usual practice is to profide Fully-Additive data on the dw, and let the bi tools handle the semi or non additive facts.

### 2.2.3. Nulls in Fact Tables

Null values behave gracefully in fact tables with aggregation functions do the "right thing" with nulls. However nulls should not exist on foreign keys, dimensions should have a default key for unknown and not applicable condition.

### 2.2.4. Conformed Facts

When the same measurement with the same name appears in seperate fact table, it must be ensured that they gave identical meanings. If the fact definition is consistent, the conformed fact should be identicaly name, but if it is incompatible, they should be named differently.

### 2.2.5. Transaction Fact Tables

Transaction fact table corresponds to a measurement event at a point in space and time. There are two kinds of granularity of transaction fact: line-item grain where there is more than one row per transaction (eg: an order with multiple products), atomic grain where each transaction has one row.

### 2.2.6. Periodic Snapshot Fact Tables

Periodic Snapshot Fact Tables summarixze many measurement events occuring over a standard period, such as a day, week, or a month. The grain is the period not the individual transaction.

### 2.2.7. Accumulating Snapshot Fact Tables

An Accumulating Snapshot data updates the data according to certain pipeline or workflow. It accumulates the data when the tracked id has reached a certain checkpoint.

### 2.2.8. Factless Fact Tables

Some data may not have a recorded numeric fact, however the row of data itself contains the information. The factless fact which is a cartesian product of all of the events, could also be used to list out the events that did not happen by substracting it with an activity table.

### 2.2.9. Aggregate Fact Tables or OLAP Cubes

Atomic fact tables usually are aggregated for performance purposes. This table should only be made for performance purposes, and the bi users should always be exposed to the atomic grain fact table.

### 2.2.10. Consolidated Fact Tables

Fact tables with the same grain level can be combined into one consolidated fact table. This makes it easier for the user to do analytics and improves the performance of the bi tools. This increases the burden to the ETL processing to ease out the burden on the bi tools. This should be considered to be used when doing cross-process metrics.

## 2.3. Basic Dimension Table Techniques

### 2.3.1. Dimension Table Structure

Every Dimension Table has a single primary key column. Dimension tables are usually wide, flat, and denormalized tables with many low cardinality text attributes.

> The most powerful dimension are filled with verbose descriptions.

### 2.3.2. Dimension Surrogate Keys

A Dimension Table has a single column that is used as key. The key itself cannot be operational system's natural key since it have duplicates when changes are being tracked. Therefore dimensional uses a generated integer sequence as the primary key, which is called as surrogate key.

### 2.3.3. Natural, Durable, and Supernatural Keys

Operational keys (natural keys) may change as the business rule changes, therefore the DW/BI system needs its own key that will stay consistent (durable keys). Durable keys should be maintained by the DW/BI system and stay the same even if there are changes on operational systems.

### 2.3.4. Drilling Down

Drilling down means adding a new dimension to the query. By using drill downs, user can get a more specific data aggregation.

### 2.3.5. Degenerate Dimensions

Degenerate Dimensions are dimension that only have a primary key. Therefore the degenerate dimension is placed directly on the fact table, with the knoledge that there is no dims associated with it.

### 2.3.6. Denormalized Flattened Dimensions

Since dimensions should not be normalized tables to prevent multiple hops while slicing. Normalized tables are flatten into a single dimension.

### 2.3.7. Multiple Hierarchies in Dimension

Dimensions usualy contain hierarchy(e.g: date or location). It is okay for seperate hierarchies to be contained in one dimension table.

### 2.3.8. Flags and Indicators as Textual Attributes

Abbreviations, flags, codes, and indicators should be suplemented in dimension tables with text containing the meaning of those messages.

### 2.3.9. Null Attributes in Dimensions

Nulls on dimension tables should be avoided, therefore on cases where the dimension is not applicable or unknown to the data, it is reccomended to substitute the dimension with descriptive string such as unknown or not applicable.

### 2.3.10. Calendar Date Dimensions

Calendar date dimensions are the table connected to every date column on facts. By using date dimensions, users are able to navigate through dates, months, year, special dates, and other date related attributes. Since date can be transformed to integers, we can use YYYYMMDD as the key for date dimensions.

### 2.3.11. Role-Playing Dimensions

A single dimension can be referenced multiple times in a fact. For example a fact with multiple dates, in these cases it is reccomended to have seperate view for each date dimension.

### 2.3.12. Junk Dimensions

Business processes can have a number of miscellaneous, low cardinality flags and indicator. Rather than making seperate dimensions, they can be combined together as a single junk dimension. This dimension should not contain a cartesian product of all the values, but the values that occur in the data.

### 2.3.13. Snowflaked Dimensions

When a hierarchical dimension is normalized, it will result in multiple tables connected to the base dimension. This is known as a snoflake, it is not reccomended since it will be hard to understand and take longer to query. A flattened denormalized dimension contains the same information with faster query performance.

### 2.3.14. Outrigger Dimensions

On some cases a dimension may reference to another dimension which is called an outrigger dimension, this is allowed on some cases. But it should be use sparingly, and use a star schema if possible. And in most cases, the correlations should be able to be demoted into the fact table where both dimensions is represented as a foreign key.

## 2.4. Integration via Conformed Dimensions

### 2.4.1. Conformed Dimensions

Dimension tables comform when attributes in seperate tables have the same column name, contents, and meaning. Therefore information from seperate fact tavles can be combined in a single report by using the conformed dimension's attribute.

### 2.4.2. Shrunken Dimensions

Conformed dimension are a subset of row or column of a base dimension. Shrunken dimensions are required whe constructing aggregate fact tables. And for business processes that are captured at a higher level of grain. 

### 2.4.3. Drilling Across

Drilling accross simply mean making seperate queries againts two or more fact tables while the row header consist identical conformed attributes. 

### 2.4.4. Value Chain

A value chain identifies the natural flow of an organization's primary business processes. Operational source systems usually produce transactions or snapshots at each step of the value chain. 

### 2.4.5. Enterprise Data Warehouse Bus Architecture

EDW Bus Architecture is an incremental approach to building an Enterprise DW/BI system. The architecture decomposes DW/BI planning process into manageable pieces by focusing on business processes. 

### 2.4.6. Enterprise Data Warehouse Bus Matrix

![EDW Bus Matrix](images/01_EDW_bus_matrix.png)

The EDW Bus Matrix is a tool for designing an EDW Bus Architecture. The rows of the matrix are business processes and the columns are dimensions. The shaded/checked cells of the matrix indicate whether a dimension is associated with a given business processes. 

### 2.4.7. Detailed Implementation Bus Matrix

![Detailed EDW Bus Matrix](images/02_detailed_EDW_bus_matrix.png)

The detailed implementation bus matrix is a more granular version of the bus matrix where each business process row has been expanded to show specific fact tables. 

### 2.4.8. Opportunity/Stakeholder Matrix

![Stakeholder Matrix](images/03_stakeholder_matrix.png)

After the EDW bus matrix has been identified. We continue to draft a different matrix by replacing the dimension columns with business functions, and create a Opportunity/Stakeholder Matrix. 

### 2.4.9. Common Bus Matrix Mistakes

- **Departmental or Overly Encompassing Rows**
The matrix rows shouldn't correspond to the boxes on corporate organization representing functional groups. Some departments may be responsible to a single business process. 
- **Report-Centric or Too Narrowly Defined Rows**
The bus matrix shoudn't refer a single report or analytics, but it should refer to the business process, suporting numerous analysis. 
- **Overly Generalized Columns**
A person column on a bus matrix may refer a wide variety of people, internal, external, and cunstomers. Because there is zero overlap between these populations they should not be lumped intoa single, generic dimension. 
- **Seperate Columns for Each Level of a Hierarchy**
The columns of the bus matrix should refer to dimensions at their most granular level. Some business process may require an aggregated version, rather than creating seperate matrix columns, denote the grain level on the matrix 

## 2.5. Dealing with Slowly Changing Dimension Attributes

### 2.5.1. Type 0: Retain Original

SCD Type 1 retains the original dimension atttribute and that value is never changed. SCD Type 0 cann be used for attributes labeled "original", such as customer original credit score or a durable identifier. 

### 2.5.2. Type 1: Overwrite

SCD Type 1 rewrites the old attribute value with the new value. Type 1 attributes always reflect the most recent assignment, therefore it does not retain historical data. 

### 2.5.3. Type 2: Add New Row

SCD Type 2 adds a new row every time there is an updated attribute value. Therefore this requires generalizing the natural/durable key, by using a surrogate key as the primary key. Three new columns should be added when creating an SCD type 2: effective date, expiration date, and current row indicator. 

### 2.5.4. Type 3: Add New Attribute

SCD Type 3 adds a new attribute in the dimension to preserve the old attribute. Type 3 are usually called alternate reality. By using SCD Type 3, business user can group and filter fact data by either the current value or alternate reality. 

### 2.5.5. Type 4: Add Mini-Dimension

SCD Type 4 is used when a group of attributes in a dimension rapidly changes and is split off to a *mini-dimension*. This is called a *rapidly changing monster dimension* and is usually used in multimillion-row dimension tabels. 

### 2.5.6. Type 5: Add Mini-Dimension and Type 1 Outrigger

### 2.5.7. Type 6: Add Type 1 Attributes to Type 2 Dimension

### 2.5.8. Type 7: Dual Type 1 and Type 2 Dimensions

## 2.6. Dealing with Dimension Hierarchies

### 2.6.1. Fixed Depth Positional Hierarchies

### 2.6.2. Slightly Ragged/Variable Depth Hierarchies

### 2.6.3. Ragged/Variable Depth Hierarchies with Hierarchy Bridge Tables

## 2.7. Advance Fact Table Techniques

### 2.7.1. Fact Table Surrogate Keys

### 2.7.2. Centipede Fact Tables

### 2.7.3. Numeric Values as Attributes or Facts

### 2.7.4. Lag/Duration Facts

### 2.7.5. Header/Line Fact Tables

### 2.7.6. Allocated Facts

### 2.7.7. Profit and Loss Fact Tables Using Allocations

### 2.7.8. Multiple Currency Facts

### 2.7.9. Multiple Units of Measure Facts

### 2.7.10. Year to Date Facts

### 2.7.11. Multiplass SQL to Avoid Fact-to-Fact Table Joins

### 2.7.12. Timespan Tracking in Fact Tables

### 2.7.13. Late Arriving Facts

## 2.8. Advance Dimension Techniques

### 2.8.1. Dimension-to-Dimension Table Joins

### 2.8.2. Multivalued Dimensions and Bridge Tables

### 2.8.3. Time Varying Multivalued Bridge Tables

### 2.8.4. Behavior Tag Time Series

### 2.8.5. Behaviour Study Groups

### 2.8.6. Aggregated Facts as Dimension Attributes

### 2.8.7. Dynamic Value Bands

### 2.8.8. Text Comments Dimensions

### 2.8.9. Multiple Time Zones

### 2.8.10. Measure Type Dimensions

### 2.8.11. Step Dimensions

### 2.8.12. Hot Swappable Dimensions

### 2.8.13. Abstract Generic Dimensions

### 2.8.14. Audit Dimensions

### 2.8.15. Late Arriving Dimensions

## 2.9. Special Purpose Schemas

### 2.9.1. Supertype and Subtype Schemas for Heterogeneous Products

### 2.9.2. Real-Time Fact Tables

### 2.9.3. Error Event Schemas
