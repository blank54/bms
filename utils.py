### Path setting
from pathlib import Path
import sys

ROOT = Path(__file__).parent
sys.path.append(str(ROOT))

### Configuration
import pandas as pd

def load_damage_types():
    FDIR = ROOT / 'data'
    FNAME = 'damage_types.txt'
    FPATH = FDIR / FNAME

    with open(FPATH, 'r', encoding='utf-8') as f:
        damage_types = [line.strip() for line in f if line.strip()]

    return damage_types

def load_dmg_size_result(FNAME):
    FDIR = ROOT / 'results' / 'tables'
    FPATH = FDIR / FNAME

    df = pd.read_csv(
        FPATH,
        dtype={
            'bridge_no': str,
            'estimation_category': str,
        }
    )

    return df.set_index('bridge_no').to_dict(orient='index')
