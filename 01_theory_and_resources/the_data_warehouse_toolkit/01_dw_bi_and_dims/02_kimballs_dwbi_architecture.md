# Chapter 1 - Section 2 - Kimball's DW/BI Architecture

There are four seperate and distinct components to consider in the DW/BI environment:

- Operational Source Systems
- ETL System
- Data Presentation Area
- Business Intelligence Applications

## Operational Source Systems (OLTP System)

Operational Source Systems are Operational Systems that record the events of business transactions. These systems are external, seperated from the data warehouse.

Source systems maintain little historical data, a good data warehouse relieve the source systems from the responsibility of representing the past.

## ETL System (OLAP System)

ETL(Extract, Transform, and Load) systems consists of work area, instantiated data structure, and a set of processes. Its everything between Operational Source Systems and the DW/BI Presentation Area.

### Extraction

Extraction means reading and understanding the source data and copying the data into the ETL system for further manipulation.

### Transform

After the data is extracted into ETL system, transformations as done. Such as data cleansing, combining data, and deduplicating data. ETL system adds value to the data within this process.

### Load

The final step, the data is loaded into the presentation area dimensional models. This section is responsible on dimension table processing, assigning surrogate keys, code lookups, splitting, combining columns, and flatting normalized table.

## Presentation Area to Support Business Intelligence

The Presentation Area is where data is organized, stored, and made available for users.

Several strong opinions from the writers:

- Data inside Presenttion area must use dimensional schemas, whether either relational star schemas or OLAP cubes.
- It must contain detailed, atomic data.
  - Atomic data is placed to serve the ad hoc requests of users
  - Even performace purposed aggregation is done, the underlying data must be stored in a dimensional form.
  - The most precise data must be available so the user can ask the most precise questions

The presentation data should be structured artound an enterprise's business process. Which means it is able to cross the boundaries of departments and functions. Therefore an organization should have a single sales fact table, not multiple tables, each for sales, marketing, logistic, etc.

All dimensional schemas should be made with conformed dimension. Comformed dimensions are dimensions that is use for multiple facts. Therefore, it is possible to do cross-fact operations between multiple facts.

## Business Intelligence Applications

Business Intelligence (BI) Applications refers to tools that is used by the users to use the presentation area for analytic decision making.
