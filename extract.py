import pandas as pd 
import json

def extract_json_data():
    with open(r'C:\Users\hampa\Downloads\TEST 2\TEST\.vscode\Json Hussain\customer_profiles.json' ) as f :
        data = json.load(f)

    df = pd.json_normalize(data,sep='.')
    return df


