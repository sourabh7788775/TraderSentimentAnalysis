# Notebook Content Extraction

## Cell 0 (Markdown)
/Volumes/dbutils_catalog/default/data_engineer
--------------------

## Cell 1 (Markdown)
/Volumes/dbutils_catalog/default/data_engineer/fear_greed_index.csv

/Volumes/dbutils_catalog/default/data_engineer/historical_data.csv
--------------------

## Cell 2 (Outputs - Text)
<pyspark.sql.connect.session.SparkSession at 0xff818985ad80>

--------------------

## Cell 3 (Outputs - Text)

--------------------

## Cell 4 (Markdown)
#number of rows/columns
--------------------

## Cell 5 (Outputs - Text)
Fear Greed Rows: 2644
Fear Greed Columns: 4


--------------------

## Cell 6 (Outputs - Text)
Historical Rows: 211224
Historical Columns: 16


--------------------

## Cell 7 (Outputs - Text)
Historical Rows: 211224
Historical Columns: 16


--------------------

## Cell 8 (Markdown)
#missing values / duplicates

--------------------

## Cell 9 (Outputs - Text)
+---------+-----+--------------+----+
|timestamp|value|classification|date|
+---------+-----+--------------+----+
|        0|    0|             0|   0|
+---------+-----+--------------+----+



--------------------

## Cell 10 (Outputs - Text)
+-------+----+---------------+-----------+--------+----+-------------+--------------+---------+----------+----------------+--------+-------+---+--------+---------+
|Account|Coin|Execution Price|Size Tokens|Size USD|Side|Timestamp IST|Start Position|Direction|Closed PnL|Transaction Hash|Order ID|Crossed|Fee|Trade ID|Timestamp|
+-------+----+---------------+-----------+--------+----+-------------+--------------+---------+----------+----------------+--------+-------+---+--------+---------+
|      0

--------------------

## Cell 11 (Outputs - Text)
Fear Greed duplicates: 0
Historical duplicates: 0


--------------------

## Cell 12 (Markdown)
####Convert timestamps and align the datasets by date (daily level is fine).
--------------------

## Cell 13 (Code Comments)
# Convert timestamp columns to date (daily granularity)
# Align datasets by date
--------------------

## Cell 13 (Outputs - Text)

--------------------

## Cell 14 (Code Comments)
# Daily PnL per account
# Win rate per account
# Average trade size per account
# Number of trades per day
# Long/Short ratio per account
--------------------

## Cell 14 (Outputs - Text)

--------------------

## Cell 15 (Markdown)
#part B
--------------------

## Cell 16 (Code Comments)
# Join historical with fear_greed to get market sentiment per day
# Calculate daily metrics grouped by sentiment
--------------------

## Cell 16 (Outputs - Text)
Databricks visualization. Run in Databricks to view.

--------------------

## Cell 17 (Code Comments)
# Join historical with fear_greed to get market sentiment per day
# Trade frequency per sentiment
# Long/Short bias per sentiment
# Average position size per sentiment
# Display results
--------------------

## Cell 17 (Outputs - Text)

--------------------

## Cell 18 (Markdown)
high leverage vs low leverage traders
frequent vs infrequent traders
consistent winners vs inconsistent traders

--------------------

## Cell 19 (Code Comments)
# Define thresholds
# Frequent vs Infrequent Traders
# Consistent Winners vs Inconsistent Traders
--------------------

## Cell 19 (Outputs - Text)
Databricks visualization. Run in Databricks to view.
Databricks visualization. Run in Databricks to view.
Databricks visualization. Run in Databricks to view.
Databricks visualization. Run in Databricks to view.
Databricks visualization. Run in Databricks to view.
Databricks visualization. Run in Databricks to view.
Databricks visualization. Run in Databricks to view.

--------------------

## Cell 20 (Markdown)
#part C
--------------------

## Cell 21 (Markdown)
Based on the analysis of trader performance and behavior across Fear and Greed days, the following actionable rules are proposed:

Reduce leverage on Fear days for high leverage traders:
High leverage traders tend to experience large PnL swings during Fear days. Reducing leverage can help limit drawdowns and control risk exposure.

Increase trade frequency slightly on Greed days for frequent traders:
Frequent traders show stable cumulative profits even during volatile periods. Increasing trade frequency or position size on Greed days can help them capitalize on higher market opportunities.

Maintain strategy consistency for consistent winners across all sentiment days:
Traders who are consistent winners perform steadily in both Fear and Greed periods. They should continue following their existing strategies without making large adjustments.
--------------------

