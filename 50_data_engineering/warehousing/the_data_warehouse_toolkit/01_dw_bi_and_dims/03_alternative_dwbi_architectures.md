# Chapter 1 - Section 3 - Alternative DW/BI Architectures

## Independent Data Mart Architecture

Analytic data is deployed on a departmental basis without concern to sharing and integrating information accross the enterprise. Each department is working on isolation, which when another department is interested on the same metrics, it must obtain the resource and build departmental solution which goes through the same as the other. This departmental solution would usually contain similar data, but slightly different. Therefore when the metrics are compared cross department, none of the numbers match.

This type of approach is discorages, it may seem easier to be made at firs. However in the long run the redundant process and storage are really inefficient.

## Hub-and-Spoke Corporate Information Factory - Inmon Architecture

Hub-and-Spoke Corporate Information Factory (CIF) structure the data with Enterprise Data Warehouse (EDW) and Datamarts. Atomic data are loaded into the EDW and structured using the normalize form. Afterwards the data are split into datamarts that usually are summarized and departmental.

## Hybrid Hub-and-Spoke and Kimball Architecture

This is a mariage of Kimball and Inmon CIF architectures. This uses a similar EDW structure as the Inmon CIF, but uses Kimball's Presentation Area approach. Where the data is dimensional, atomic, process-centric, and conforms to the EDW.

This architecture is usually used when the company has invested a lot on Inmon CIF, and wants to switch into dimensional modeling. The company is able to take advantage of Kimball's dimensional modeling without rewriting the underlying EDW.
