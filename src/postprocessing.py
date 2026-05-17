### Path setting
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent
sys.path.append(str(ROOT))

### Configurations
import pandas as pd
from collections import defaultdict


### Load Data
df = pd.read_excel(
    ROOT / "results" / "tables" / "damage_size_estimation_results.xlsx",
    sheet_name=1
)

### DataFrame to Dictionary
def df_to_dict(df, dmg_type):
    data = defaultdict(dict)

    for idx, rec in df.iterrows():
        if rec['Damage Type'] != dmg_type:
            continue

        bridge_no = str(int(rec['Bridge No.'])).zfill(6)
        
        data[bridge_no] = {
            'bridge_age': int(rec['Bridge Age']),
            'estimation_category': str(int(rec['Estimated Category'])),
            'actual_value': float(rec['Actual Value']),
            'estimated_value': float(rec['Estimated Value'])
        }

    return data

### Export CSV
def export_data_as_csv(data, dmg_type):
    FDIR = ROOT / 'results' / 'tables'
    FNAME = 'results_dmg_size_post_{}.csv'.format(dmg_type)
    FPATH = FDIR / FNAME

    df_output = pd.DataFrame.from_dict(data, orient='index')
    df_output.index.name = 'bridge_no'
    df_output.to_csv(FPATH)

    print('# of records: {}'.format(len(df_output)))
    print('FPAHT:: {}'.format(FPATH))

dmg_types = list(set(df['Damage Type']))
for dmg_type in dmg_types:
    data = df_to_dict(df, dmg_type)
    export_data_as_csv(data, dmg_type)