### Path setting
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(ROOT))

### Configuration
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def load_total_cost(FNAME):
    FDIR = ROOT / 'results' / 'tables'
    FPATH = FDIR / FNAME

    df = pd.read_excel(FPATH)
    return df

def make_scatter_plot(df, log_scale=False, legend=False, fontsize=None, output_filename=None):
    x = df['actual'].tolist()
    y_practice = df['practice'].tolist()
    y_direct = df['direct'].tolist()
    y_proposed = df['proposed'].tolist()

    if log_scale:
        x = [e + 1 for e in x]
        y_practice = [e + 1 for e in y_practice]
        y_direct = [e + 1 for e in y_direct]
        y_proposed = [e + 1 for e in y_proposed]

    plt.figure(figsize=(16, 9))

    plt.scatter(
        x,
        y_practice,
        s=100,
        alpha=0.7,
        label='Practical Approach',
        color='tab:blue'
    )

    plt.scatter(
        x,
        y_direct,
        s=100,
        alpha=0.7,
        label='Direct Estimation',
        color='tab:orange'
    )

    plt.scatter(
        x,
        y_proposed,
        s=100,
        alpha=0.7,
        label='Proposed Method',
        color='tab:green'
    )

    min_val = min(
        min(x),
        min(y_practice),
        min(y_direct),
        min(y_proposed)
    )

    max_val = max(
        max(x),
        max(y_practice),
        max(y_direct),
        max(y_proposed)
    )

    plt.plot(
        [min_val, max_val],
        [min_val, max_val],
        color='lightgray',
        linestyle='--',
        linewidth=2,
        zorder=0,
        label='y = x'
    )

    x_min, x_max = min(x), max(x)
    y_values = y_practice + y_direct + y_proposed
    y_min, y_max = min(y_values), max(y_values)

    if log_scale:
        plt.xscale('log')
        plt.yscale('log')

        plt.xlim(x_min * 0.9, x_max * 1.1)
        plt.ylim(y_min * 0.9, y_max * 1.1)
    else:
        x_margin = (x_max - x_min) * 0.05
        y_margin = (y_max - y_min) * 0.05

        plt.xlim(x_min - x_margin, x_max + x_margin)
        plt.ylim(y_min - y_margin, y_max + y_margin)

    ### Font size modification
    fontsize = fontsize_main, fontsize_tick, fontsize_legend
    plt.xlabel('Actual Cost', fontsize=fontsize_main)
    plt.ylabel('Estimated Cost', fontsize=fontsize_main)

    plt.tick_params(axis='both', labelsize=fontsize_tick)

    if legend:
        plt.legend(loc='center right', fontsize=fontsize_legend)

    if output_filename:
        FDIR = ROOT / 'results' / 'figures' / 'total_cost_estimation'
        FDIR.mkdir(parents=True, exist_ok=True)
        FPATH = FDIR / output_filename
        plt.savefig(FPATH, bbox_inches='tight')

    plt.close()


def make_boxplot_actual_zero(df, fontsize=None, output_filename=None):
    zero_df = df[df['actual'] == 0]
    if zero_df.empty:
        print('No records with actual == 0; skipping boxplot.')
        return

    y_practice = zero_df['practice'].dropna().tolist()
    y_direct = zero_df['direct'].dropna().tolist()
    y_proposed = zero_df['proposed'].dropna().tolist()

    data = [y_practice, y_direct, y_proposed]
    labels = ['Practical Approach', 'Direct Estimation', 'Proposed Method']
    colors = ['tab:blue', 'tab:orange', 'tab:green']

    plt.figure(figsize=(16, 9))
    bp = plt.boxplot(data, tick_labels=labels, patch_artist=True)

    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)

    plt.ylabel('Estimated Cost (Actual Cost = 0)', fontsize=fontsize_main)
    plt.tick_params(axis='both', labelsize=fontsize_tick)

    # Add legend for boxplot
    handles = [Patch(facecolor=c, label=l, alpha=0.7) for c, l in zip(colors, labels)]
    plt.legend(handles=handles, loc='upper right', fontsize=fontsize_legend)

    if output_filename:
        FDIR = ROOT / 'results' / 'figures' / 'total_cost_estimation'
        FDIR.mkdir(parents=True, exist_ok=True)
        FPATH = FDIR / output_filename
        plt.savefig(FPATH, bbox_inches='tight')

    plt.close()


if __name__ == '__main__':
    FNAME = 'total_cost_estimation_results.xlsx'
    df = load_total_cost(FNAME)

    fontsize_main = 28
    fontsize_tick = 24
    fontsize_legend = 18
    fontsize = [fontsize_main, fontsize_tick, fontsize_legend]

    log_scale = True
    legend = True
    FNAME_fig = 'figure_total_cost_estimation.png'

    make_scatter_plot(df, log_scale=log_scale, legend=legend, fontsize=fontsize, output_filename=FNAME_fig)
    print(f'Figure saved: {FNAME_fig}')

    FNAME_box = 'figure_total_cost_boxplot_actual0.png'
    make_boxplot_actual_zero(df, fontsize=fontsize, output_filename=FNAME_box)
    print(f'Boxplot saved: {FNAME_box}')
