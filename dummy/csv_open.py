import os
import pandas as pd

current_dir = os.path.dirname(os.path.abspath(__file__))
data_set = pd.read_csv(os.path.join(current_dir, 'dummy.csv'))

def read_csv(dummy_id: int):
    file_path = os.path.join(current_dir, 'dummy.csv')
    for row in data_set.to_dict('records'):
        if int(row['dummy_id']) == dummy_id:
            return {"data": row, "dummy_id": dummy_id}
    return {"error": "Data not found"} 
