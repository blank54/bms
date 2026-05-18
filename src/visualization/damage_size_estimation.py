### Path setting
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(ROOT))

### Configuration
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

### Customized
from utils import load_damage_types, load_dmg_size_result


### Prepare Axis
def data_to_axis(data):

    x_zero = [rec['actual_value'] for brdg_no, rec in data.items() if rec['estimation_category'] == '0']
    x_q3 = [rec['actual_value'] for brdg_no, rec in data.items() if rec['estimation_category'] == '1']
    x_reg = [rec['actual_value'] for brdg_no, rec in data.items() if rec['estimation_category'] == '2']
    y_zero = [rec['estimated_value'] for brdg_no, rec in data.items() if rec['estimation_category'] == '0']
    y_q3 = [rec['estimated_value'] for brdg_no, rec in data.items() if rec['estimation_category'] == '1']
    y_reg = [rec['estimated_value'] for brdg_no, rec in data.items() if rec['estimation_category'] == '2']
    return x_zero, x_q3, x_reg, y_zero, y_q3, y_reg

### Scatter Plot
def make_scatter_plot(data, log_scale=False, legend=False, output_filename=None):
    x_zero, x_q3, x_reg, y_zero, y_q3, y_reg = data_to_axis(data)

    ### Avoid log(0)
    if log_scale:
        x_zero = [e + 1 for e in x_zero]
        x_q3 = [e + 1 for e in x_q3]
        x_reg = [e + 1 for e in x_reg]

        y_zero = [e + 1 for e in y_zero]
        y_q3 = [e + 1 for e in y_q3]
        y_reg = [e + 1 for e in y_reg]

    plt.figure(figsize=(16, 9))

    ### Scatter plots
    plt.scatter(
        x_zero,
        y_zero,
        s=100,
        alpha=0.7,
        label='Damage = 0'
    )

    plt.scatter(
        x_q3,
        y_q3,
        s=100,
        alpha=0.7,
        label='Over Q3'
    )

    plt.scatter(
        x_reg,
        y_reg,
        s=100,
        alpha=0.7,
        label='Regression'
    )

    ### Log scale
    if log_scale:
        plt.xscale('log')
        plt.yscale('log')

    all_x = x_zero + x_q3 + x_reg
    all_y = y_zero + y_q3 + y_reg

    xmin = min(all_x) * 0.9
    xmax = max(all_x) * 1.1

    ymin = min(all_y) * 0.9
    ymax = max(all_y) * 1.1

    min_val = min(min(all_x), min(all_y))
    max_val = max(max(all_x), max(all_y))

    plt.plot(
        [min_val, max_val],
        [min_val, max_val],
        color='lightgray',
        linestyle='--',
        linewidth=2,
        zorder=0,
        label='y = x'
    )

    plt.xlim(xmin, xmax)
    plt.ylim(ymin, ymax)

    ### Font size modification
    fontsize = fontsize_main, fontsize_tick, fontsize_legend
    plt.xlabel('Actual Cost', fontsize=fontsize_main)
    plt.ylabel('Estimated Cost', fontsize=fontsize_main)

    plt.xticks(fontsize=fontsize_tick)
    plt.yticks(fontsize=fontsize_tick)

    plt.tick_params(axis='both', which='minor', labelsize=fontsize_tick)

    if legend:
        plt.legend(loc='center right', fontsize=fontsize_legend)

    ### Save figure
    if output_filename:
        FDIR = ROOT / 'results' / 'figures' / 'damage_size_estimation'
        FDIR.mkdir(parents=True, exist_ok=True)

        FPATH = FDIR / output_filename

        plt.savefig(FPATH, bbox_inches='tight', dpi=600)
        plt.tight_layout()

    plt.close()


### Main
if __name__ == '__main__':
    fontsize_main = 28
    fontsize_tick = 24
    fontsize_legend = 18
    fontsize = [fontsize_main, fontsize_tick, fontsize_legend]
    
    legend = False
    log_scale = True

    dmg_sizes = load_damage_types()

    for dmg_size in dmg_sizes:
        FNAME_result = f'results_dmg_size_post_{dmg_size}_modified.csv'
        FNAME_figure = (f'figure_damage_size_estimation_{dmg_size}.png')

        data = load_dmg_size_result(FNAME_result)
        make_scatter_plot(data=data, log_scale=log_scale, legend=legend, output_filename=FNAME_figure)

        print(f'Figure saved: {FNAME_figure}')