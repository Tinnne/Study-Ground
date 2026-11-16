# Chapter 1 - Section 1 - Dimensional Modeling Introduction

Dimensional modeling addresses two requirements:

- Deliver data thats understandable to the user.
- Deliver fast query performance.

For OLAP systems, Dimensional Models are prefered rather than normalized 3NF structures. Normalized 3NF structures are immensely useful in operational processing, since an update only touches the database in one place. However it is to complicated for users to understand, navigate, and remember the models. Most DBMS are also unable to efficiently query a normalized model. Therefore in DW/BI area, dimensional modeling adresses the problem of complex schemas in the presentation area.

> A Dimensional model contains the same information as a normalied model, but packages the data to be able

## Star Schema Vs OLAP Cubes

Dimensional models implemented in RDBMS are called _star schemas_, implemented in multidimensional database are called _OLAP Cubes_. Both leverages dimensional concepts.

OLAP cube, store and indexed data using techniques designed for dimensional data, which results in superior query performance from the precalculation, indexing and optimizations. The downside is the load performance.

However with modern tabular systems, star schemas could be on par, since OLAP cube are stored on slow storage, where modern system compressed the data into fast memory.

## Fact Tables for Measurements

The _Fact table_ in a dimensional model stores the performance measurements resulting from events.

We should strive to store a single dimensional model since it is the largest set of data, which shoudn't be replicated in multiple places. Having a centralized repository of data, ensires consistensy throughout the organization.

Each row in a fact table correspond to a measurement event. The level of detail is reffered as the `grain`. Each row of a fact table must be at the same grain. This ensures that measurements aren't double-counted.

The most useful facts are numeric and additive since bi tools usually return millions of rows at a time, and the most usefull thing to do is to ad them up. However not all data are additive(sales amount, transaction count), there are also semi-additive(account balances) which cannot be summed across the time dimension, and non-additive (unit prices) which cannot be summed at all.

Sometimes there may be textual facts, but those shole be put into dimensions when possible, to be able to correlate effectively and consume less space. Unless the text is unique for every row, it belongs in the dimension table.

Fact table grain fall into three categories:

- Transaction Grain
- Periodic Snapshots
- Accumulating Snapshots

## Dimension Tables for Descriptive Context

Dimension tables contain the textual cntext associated with the measured event. Dimension tables usually have minimal rows, but can be wide with multiple columns. Each Dimension is defied by a single primary key (PK).

In order to make DW/BI understandable, the use of codes or cryptic abreviations should be minimized, replaced with verbose textual attributes.

> The power of the DW/BI envronment is proportional to the quality and depth of the dimension attributes.

Sometimes its unclear whether a numeric element is a fact or dimension attribute. One way to decide is:

- Participates in calculations -> Fact
- Discrete valued description -> Dim

Dimension tables often represents hierarchical relationships (product into brands into categories). For each row in the product dimension, we should store the associated brand and category in the spirit of ease of use and query performance. Star schemas do not normalize these data into a seperate table (called snowflaking).

> Fun fact: Ralph Kimball did not invent the terms fact and dimension. It actually originated from a joint research project conducted by General Mills and Darthmouth Univrsity in the 1960s.

## Fact and Dimensions Joined in a Star Schema

![star schema](images/01_star_schema.png)

Star Schema is known for its simplicity and symmetry, which improves understandability and navigatibility. The simplicity also improves performance.

The most granular or atomic data has the most dimensionality. Atomic data should be the foundation for every fact table design, to be able to withstand business user's unexpected queries. with dimensional models, new dimensions can be added according to the needs, and new facts can be added to the fact table (within the same grain).
