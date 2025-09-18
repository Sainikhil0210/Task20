from extract import extract_json_data
from transform import transform_data
from load import sql_engine,load_to_sql

def main():

    df = extract_json_data()
    df = transform_data(df)

    engine = sql_engine()

    load_to_sql(engine , df,'customer_profiles' )
    print('loaded_successfully')
    

if __name__ == '__main__':
    main()