### Path setting
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent
sys.path.append(str(ROOT))

### Configurations
import json
from collections import defaultdict
from sklearn.metrics import mean_absolute_error

from utils import load_damage_types, load_dmg_size_result

### Calculate MAE
def calculate_mae(data):
    ### All Results
    actual_values = [rec['actual_value'] for rec in data.values()]
    estimated_values = [rec['estimated_value'] for rec in data.values()]

    ### Only Regression
    # actual_values = [rec['actual_value'] for rec in data.values() if rec['estimation_category'] == '2']
    # estimated_values = [rec['estimated_value'] for rec in data.values() if rec['estimation_category'] == '2']

    mae = mean_absolute_error(actual_values, estimated_values)
    return mae

### Export MAE
def export_mae_as_json(result, FNAME):
    FDIR = ROOT / 'results' / 'tables'
    FPATH = FDIR / FNAME
    
    with open(FPATH, 'w') as f:
        json.dump(result, f, indent=4)

    print(f'Saved: {FPATH}')

if __name__ == '__main__':
    damage_types = load_damage_types()
    print(damage_types)

    mae_result = defaultdict(dict)
    for dmg_type in damage_types:
        FNAME_result = f'results_dmg_size_post_{dmg_type}_modified.csv'

        data = load_dmg_size_result(FNAME_result)
        mae_result[dmg_type] = calculate_mae(data)

    print(mae_result)

    FNAME_mae_results = 'mae_results_modified.json'
    export_mae_as_json(mae_result, FNAME_mae_results)