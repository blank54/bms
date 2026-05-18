### Path setting
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(ROOT))

### Configuration
import json
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator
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

### Plot Axis Setting
def set_log_axis_limit(ax, all_x, all_y):
    # margin ratio
    margin_lower = 0.9
    margin_upper = 1.1

    # Axis range
    x_min = min(all_x)
    x_max = max(all_x)

    y_min = min(all_y)
    y_max = max(all_y)

    x_exp_min = math.floor(math.log10(x_min))
    y_exp_min = math.floor(math.log10(y_min))

    axis_x_min = 10 ** x_exp_min * margin_lower
    axis_x_max = x_max * margin_upper

    axis_y_min = 10 ** y_exp_min * margin_lower
    axis_y_max = y_max * margin_upper

    # axis limit
    ax.set_xlim(axis_x_min, axis_x_max)
    ax.set_ylim(axis_y_min, axis_y_max)

    # major tick
    ax.xaxis.set_major_locator(LogLocator(base=10))
    ax.yaxis.set_major_locator(LogLocator(base=10))

    # minor tick
    ax.xaxis.set_minor_locator(LogLocator(base=10, subs=(2, 5)))
    ax.yaxis.set_minor_locator(LogLocator(base=10, subs=(2, 5)))

    # major tick
    ax.xaxis.set_major_locator(LogLocator(base=10))
    ax.yaxis.set_major_locator(LogLocator(base=10))

    # minor tick
    ax.xaxis.set_minor_locator(LogLocator(base=10, subs=(2, 5)))
    ax.yaxis.set_minor_locator(LogLocator(base=10, subs=(2, 5)))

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

    ax = plt.gca()
    set_log_axis_limit(ax, all_x, all_y)

    x_min, x_max = ax.get_xlim()
    y_min, y_max = ax.get_ylim()

    diag_min = max(x_min, y_min)
    diag_max = min(x_max, y_max)

    plt.plot(
        [diag_min, diag_max],
        [diag_min, diag_max],
        color='lightgray',
        linestyle='--',
        linewidth=2,
        zorder=0,
        label='y = x'
    )

    ### Font size modification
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