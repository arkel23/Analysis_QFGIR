"""Relative accuracy drop of every checkpoint, dataset, group and backbone-strategy pair, and its
association with basic dataset properties. Writes results_all/*.csv and results_all/numbers.csv."""
import pandas as pd
from scipy.stats import spearmanr

from codebase.registry import (BITS, DATA, DATASET_LABELS, DATASETS, GROUP_SIZES, HEADLINE, LEAF, LOW_BASELINE,
                               MODELS, OTHER, PAIRS, PROPERTIES, RESULTS, STRATEGIES, STRESS, group_of, tag)


def drops(frame):
    frame = frame.copy()
    frame['abs'] = frame.fp - frame.q
    frame['rel'] = 100 * frame['abs'] / frame.fp
    return frame


def load_grid():
    grid = pd.read_csv(DATA / 'hqq_grid.csv').rename(columns={
        'dataset_name': 'dataset', 'model_name': 'model', 'ckpt_kind': 'strategy', 'hqq_nbits': 'bits',
        'hqq_group_size': 'gs', 'hqq_top1': 'q', 'fp32_top1': 'fp'})
    assert len(grid) == len(DATASETS) * len(PAIRS) * len(BITS) * len(GROUP_SIZES)
    assert set(grid.dataset) == set(DATASETS) and set(grid.model) == set(MODELS)
    assert set(grid.strategy) == set(STRATEGIES)
    assert not grid.duplicated(['dataset', 'model', 'strategy', 'bits', 'gs']).any()
    assert (grid.groupby(['dataset', 'model', 'strategy']).fp.nunique() == 1).all()
    grid['group'] = grid.dataset.map(group_of)
    return drops(grid)


def mean_drop(frame, keys):
    return drops(frame.groupby(keys, sort=False)[['fp', 'q']].mean().reset_index())


def at(frame, bits, gs):
    return frame[(frame.bits == bits) & (frame.gs == gs)]


def properties(grid):
    stats = pd.read_csv(DATA / 'dataset_stats.csv').set_index('dataset_name').loc[DATASETS]
    assert ((stats.num_train / stats.classes ** 2 - stats.ric).abs() < 0.0006).all()
    table = pd.DataFrame(index=pd.Index(DATASETS, name='dataset'))
    table['group'] = [group_of(d) for d in DATASETS]
    table['fp'] = grid.drop_duplicates(['dataset', 'model', 'strategy']).groupby('dataset').fp.mean()
    table['num_train'] = stats.num_train
    table['classes'] = stats.classes
    table['ipc'] = stats.num_train / stats.classes
    table['ric'] = stats.num_train / stats.classes ** 2
    return table


def correlations(datasets, props):
    rows = []
    for (bits, gs), cell in datasets.groupby(['bits', 'gs']):
        rel = cell.set_index('dataset').rel
        for population, members in {'all': DATASETS, 'other': OTHER}.items():
            for prop in PROPERTIES:
                rho, p = spearmanr(props.loc[members, prop], rel.loc[members])
                rows.append({'bits': bits, 'gs': gs, 'population': population, 'property': prop,
                             'n': len(members), 'rho': rho, 'p': p})
    return pd.DataFrame(rows)


def overlap(grid):
    base = grid.drop_duplicates(['dataset', 'model', 'strategy'])
    low, high = base[base.group == 'other'].fp.min(), base[base.group == 'leaf'].fp.max()
    cell = at(grid, *HEADLINE)
    cell = cell[cell.fp.between(low, high)]
    return pd.DataFrame([{'group': g, 'low': low, 'high': high, 'n': len(c), 'median_rel': c.rel.median()}
                         for g, c in cell.groupby('group')])


def numbers(grid, datasets, groups, pairs, groups_kept, corr):
    out = []

    def put(key, value, dp=None):
        out.append({'key': key, 'value': value if dp is None else round(float(value), 6), 'dp': dp})

    put('nDatasets', len(DATASETS), 0)
    put('nLeaf', len(LEAF), 0)
    put('nOther', len(OTHER), 0)
    g = at(groups, *HEADLINE).set_index('group')
    put('fpLeaf', g.fp['leaf'], 1)
    put('fpOther', g.fp['other'], 1)
    put('relLeaf_w4g128', g.rel['leaf'], 1)
    put('relOther_w4g128', g.rel['other'], 1)
    c = at(corr, *HEADLINE).set_index(['population', 'property'])
    put('rho_fp_all', c.rho['all', 'fp'], 2)
    return pd.DataFrame(out)


def main():
    RESULTS.mkdir(exist_ok=True)
    grid = load_grid()
    grid.to_csv(RESULTS / 'checkpoints.csv', index=False)
    datasets = mean_drop(grid, ['dataset', 'group', 'bits', 'gs'])
    datasets.to_csv(RESULTS / 'datasets.csv', index=False)
    groups = mean_drop(datasets, ['group', 'bits', 'gs'])
    groups.to_csv(RESULTS / 'groups.csv', index=False)
    pairs = mean_drop(mean_drop(grid, ['model', 'strategy', 'dataset', 'group', 'bits', 'gs']),
                      ['model', 'strategy', 'group', 'bits', 'gs'])
    pairs.to_csv(RESULTS / 'pairs.csv', index=False)
    groups_kept = mean_drop(mean_drop(grid[grid.fp >= LOW_BASELINE], ['dataset', 'group', 'bits', 'gs']),
                            ['group', 'bits', 'gs'])
    groups_kept.to_csv(RESULTS / 'groups_no_low_baseline.csv', index=False)
    props = properties(grid)
    props.to_csv(RESULTS / 'properties.csv')
    corr = correlations(datasets, props)
    corr.to_csv(RESULTS / 'correlations.csv', index=False)
    over = overlap(grid)
    over.to_csv(RESULTS / 'overlap.csv', index=False)
    numbers(grid, datasets, groups, pairs, groups_kept, corr).to_csv(RESULTS / 'numbers.csv',
                                                                                 index=False)


if __name__ == '__main__':
    main()
