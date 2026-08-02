# Online Casino Games with Great Expectations Framework

The data set is from [Kaggle | Online Casino Games Dataset — 1.2M Records](https://www.kaggle.com/datasets/igormerlinicomposer/online-casino-games-dataset-1-2m-records/data)

## Overview
This project explores the fundamentals of data quality validation using the Great Expectations framework. 

It's a learning exercise to understand how data validation can be integrated into modern data platforms. It's not production-ready, but building the foundational knowledge.


## What did I learn
* Setting up Great Expectations context and configuring data sources.
* Writing expectation suites (null checks, set value and etc).
* Running checkpoints and generating Data Docs for visibility.
* How Great Expectation framework fits into the data pipeline.

 & How can I integrate for production-level
The framework can be put into as a DAG in orchestration tool like Airflow when source data is loading into data warehouse.

## How can I integrate for production-level
The framework can be integrated into a production pipeline as a DAG task in orchestration tools like Apache Airflow, running data quality checks when source data is loaded into the data warehouse (e.g. after ingestion, before downstream transformations).