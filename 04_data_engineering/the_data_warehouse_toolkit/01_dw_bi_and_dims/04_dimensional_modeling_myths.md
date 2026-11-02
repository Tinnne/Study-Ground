# Chapter 1 - Section 4 - Dimensional Modeling Myths

## Myth 1: Dimensional Models are Only for Summary Data

The main data source should be the most detailed data to be able to support all of the user questions. Summary data should only be used to improve performance on common queries.

## Myth 2: Dimensional Models are Departmental Not Enterprise

Rather than seperating data based on organizational departments, dimensional models should be organized around business processes. When multiple departments wanted to analyze the same data, they can all take the data from the same source, not multiple databases which will cause inconsistency

## Myth 3: Dimensional Models are Not Scalable

Dimensional models are actually really scalable with billios of row as a normal occurence, and several of trillion row facts have been reported.

## Myth 4: Dimensional Models are Only for Predictable Usage

Dimensional models aren't supposed to be made around report requirements, it should be built around the event that it is recording. Keeping dimensional models on the most granular level ensures flexibility and adaptivity to change.

## Myth 5: Dimensional Models Can't Be Integrated

This is possible by using conformed dimensions. With the keys on each fact being consistent to the same dimension, the dimensional model can be reused accross multiple needs and integrated cross facts.
