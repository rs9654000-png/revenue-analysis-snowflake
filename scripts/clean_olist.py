import pandas as pd
orders=pd.read_csv('data/raw/olist_orders_dataset.csv')
customers =pd.read_csv('data/raw/olist_customers_dataset.csv')
order_item=pd.read_csv('data/raw/olist_order_items_dataset.csv')
payments=pd.read_csv('data/raw/olist_order_payments_dataset.csv')
reviews=pd.read_csv('data/raw/olist_order_reviews_dataset.csv')
products=pd.read_csv('data/raw/olist_products_dataset.csv')
df=orders.merge(customers,on='customer_id',how='left')\
        .merge(order_item,on='order_id',how='left')\
        .merge(payments,on='order_id',how='left')\
        .merge(reviews,on='order_id',how='left')\
        .merge(products,on='product_id',how='left')
df['order_purchase_timestamp']=pd.to_datetime(df['order_purchase_timestamp'],errors ='coerce')
df['order_month']=df['order_purchase_timestamp'].dt.to_period('M')
df.groupby('order_month')['payment_value'].sum()
df['order_day']=df['order_purchase_timestamp'].dt.day
df['order_year']=df['order_purchase_timestamp'].dt.year
df['order_weekdays']=df['order_purchase_timestamp'].dt.day_name()
df.to_csv('data/cleaned/olist_cleaned.csv',index=False)
print("file saved successfully!")