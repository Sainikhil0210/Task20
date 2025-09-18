import pandas as pd
from extract import extract_json_data


df = extract_json_data()

def transform_data(df):

    df = df.rename(columns ={'customer_id': 'Customer_ID',
                             'name' : 'Customer_Name',
                             'email': 'Email',
                             'address.city' : 'City',
                             })
    return (df)


df = transform_data(df)
print(df.head())