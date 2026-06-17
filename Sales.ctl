LOAD DATA
INFILE 'sales_dataset.csv'
INTO TABLE sales
FIELDS TERMINATED BY ','
(
 sale_id,
 product_id,
 customer_id,
 quantity,
 total_amount,
 sale_date DATE "DD-MON-YYYY",
 region
)