import pandas as pd 
import configparser
from sqlalchemy import create_engine
from urllib.parse import quote_plus


def sql_engine():
    config = configparser.ConfigParser()
    config.read(r'c:\Users\hampa\Downloads\TEST 2\TEST\config.config')

    UID = quote_plus(config['ssms']['UID'])
    PWD = quote_plus(config['ssms']['PWD'])
    DRIVER = quote_plus(config['ssms']['DRIVER'])
    SERVER = config['ssms']['SERVER']
    DATABASE = config['ssms']['DATABASE']

    connection_string = f'mssql+pyodbc://{UID}:{PWD}@{SERVER}/{DATABASE}?driver={DRIVER}'
    return create_engine(connection_string)

engine = sql_engine()

def load_to_sql(engine,df,tablename):
    df.to_sql(name=tablename, con=engine, if_exists='replace', index=False)