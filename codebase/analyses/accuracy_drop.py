"""Relative accuracy drop of every checkpoint and of the leaf and other datasets per backbone and strategy, its
association with basic dataset properties, and the damage rate by baseline margin at W3/G128.
Writes results_all/*.csv and results_all/numbers.csv."""
import pandas as pd
from scipy.stats import spearmanr

from codebase.registry import (BITS, DATA, DATASETS, EXPORT_MODELS, FINE_TUNED, GROUP_SIZES, HEADLINE, LEAF, MAIN,
                               MARGIN_BINS, MODELS, OTHER, PAIRS, PROPERTIES, RESULTS, SMALL_MARGIN, STRATEGIES,
                               STRESS, group_of)

POPULATIONS = {'all': DATASETS, 'other': OTHER, 'leaf': LEAF}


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


def at(frame, bits, gs):
    return frame[(frame.bits == bits) & (frame.gs == gs)]


def groups(grid):
    """Leaf and other datasets per backbone and strategy: mean accuracies over datasets, then the drop."""
    keys = ['strategy', 'model', 'group', 'bits', 'gs']
    return drops(grid.groupby(keys, sort=False)[['fp', 'q']].mean().reset_index())


def properties():
    stats = pd.read_csv(DATA / 'dataset_stats.csv').set_index('dataset_name').loc[DATASETS]
    assert ((stats.num_train / stats.classes ** 2 - stats.ric).abs() < 0.0006).all()
    table = pd.DataFrame(index=pd.Index(DATASETS, name='dataset'))
    table['group'] = [group_of(d) for d in DATASETS]
    table['num_train'] = stats.num_train
    table['classes'] = stats.classes
    table['ipc'] = stats.num_train / stats.classes
    table['ric'] = stats.num_train / stats.classes ** 2
    return table


def correlations(grid, props):
    rows = []
    for (strategy, model, bits, gs), cell in grid.groupby(['strategy', 'model', 'bits', 'gs']):
        cell = cell.set_index('dataset').join(props.drop(columns='group'))
        for population, members in POPULATIONS.items():
            for prop in PROPERTIES:
                rho, p = spearmanr(cell.loc[members, prop], cell.loc[members, 'rel'])
                rows.append({'strategy': strategy, 'model': model, 'bits': bits, 'gs': gs, 'population': population,
                             'property': prop, 'n': len(members), 'rho': rho, 'p': p})
    return pd.DataFrame(rows)


def load_margins():
    damage = pd.read_csv(DATA / 'margin_damage.csv').rename(columns={'mode': 'strategy'})
    damage['model'] = damage.model.map(EXPORT_MODELS)
    assert damage.model.notna().all() and sorted(damage.margin_low.unique()) == MARGIN_BINS
    assert len(damage.groupby(['dataset', 'model', 'strategy'])) == len(DATASETS) * len(PAIRS)
    damage['group'] = damage.dataset.map(group_of)
    return damage


def margin_rates(damage):
    """Share of baseline-correct images that W3/G128 turns wrong, per margin range."""
    rates = damage.groupby(['strategy', 'model', 'group', 'margin_low'])[['n_correct', 'n_damaged']].sum()
    pooled = damage.groupby(['strategy', 'model', 'margin_low'])[['n_correct', 'n_damaged']].sum()
    pooled['group'] = 'all'
    rates = pd.concat([rates.reset_index(), pooled.reset_index()])
    rates['rate'] = 100 * rates.n_damaged / rates.n_correct
    return rates


def small_share(damage, grid):
    """Per checkpoint: share of baseline-correct images with a margin below SMALL_MARGIN."""
    total = damage.groupby(['dataset', 'model', 'strategy']).n_correct.sum()
    small = damage[damage.margin_high <= SMALL_MARGIN].groupby(['dataset', 'model', 'strategy']).n_correct.sum()
    share = (100 * small / total).rename('share').reset_index()
    fp = grid.drop_duplicates(['dataset', 'model', 'strategy'])[['dataset', 'model', 'strategy', 'fp', 'group']]
    return share.merge(fp, on=['dataset', 'model', 'strategy'], validate='one_to_one')


def bits_needed(grps, model):
    """Fewest bits at group size 128 with which the leaf drop is at most the other datasets' drop at W4/G128."""
    g = grps[(grps.strategy == MAIN) & (grps.model == model) & (grps.gs == HEADLINE[1])]
    target = g[(g.group == 'other') & (g.bits == HEADLINE[0])].rel.iloc[0]
    leaf = g[g.group == 'leaf'].set_index('bits').rel
    return min(b for b in BITS if b >= HEADLINE[0] and leaf[b] <= target)


def numbers(grid, grps, corr, rates, shares):
    out = []

    def put(key, value, dp=None):
        out.append({'key': key, 'value': value if dp is None else round(float(value), 6), 'dp': dp})

    put('nDatasets', len(DATASETS), 0)
    put('nLeaf', len(LEAF), 0)
    put('nOther', len(OTHER), 0)

    main = grid[grid.strategy == MAIN].drop_duplicates(['dataset', 'model'])
    put('fpLeaf', main[main.group == 'leaf'].fp.mean(), 1)
    put('fpOther', main[main.group == 'other'].fp.mean(), 1)

    g = at(grps[grps.strategy == MAIN], *HEADLINE)
    for group in ['leaf', 'other']:
        rel = g[g.group == group].rel
        put(f'rel{group.title()}Min', rel.min(), 1)
        put(f'rel{group.title()}Max', rel.max(), 1)

    c = at(corr[(corr.strategy == MAIN) & (corr.property == 'fp')], *HEADLINE)
    for population, key in [('all', 'rhoFz'), ('other', 'rhoFzOther')]:
        rho = c[c.population == population].rho
        put(f'{key}Min', rho.min(), 2)
        put(f'{key}Max', rho.max(), 2)

    needed = [bits_needed(grps, model) for model in MODELS]
    put('bitsLeafMin', min(needed), 0)
    put('bitsLeafMax', max(needed), 0)

    r = rates[(rates.strategy == MAIN) & (rates.group == 'all') & (rates.model != 'beitv2_base_patch16_224_in22k')]
    put('dmgSmallMin', r[r.margin_low == MARGIN_BINS[0]].rate.min(), 1)
    put('dmgSmallMax', r[r.margin_low == MARGIN_BINS[0]].rate.max(), 1)
    put('dmgLargeMax', r[r.margin_low == MARGIN_BINS[-1]].rate.max(), 1)

    s = shares[shares.strategy == MAIN]
    rho = [spearmanr(part.fp, part.share)[0] for _, part in s.groupby('model')]
    put('rhoShareMin', min(rho), 2)
    put('rhoShareMax', max(rho), 2)

    put('nFineTunedPairs', len(FINE_TUNED) * len(MODELS), 0)
    c = at(corr[corr.strategy.isin(FINE_TUNED) & (corr.property == 'fp') & (corr.population == 'all')], *HEADLINE)
    put('rhoFtMin', c.rho.min(), 2)
    put('rhoFtMax', c.rho.max(), 2)
    return pd.DataFrame(out)


def main():
    RESULTS.mkdir(exist_ok=True)
    grid = load_grid()
    grid.to_csv(RESULTS / 'checkpoints.csv', index=False)
    grps = groups(grid)
    grps.to_csv(RESULTS / 'groups.csv', index=False)
    props = properties()
    props.to_csv(RESULTS / 'properties.csv')
    corr = correlations(grid, props)
    corr.to_csv(RESULTS / 'correlations.csv', index=False)
    damage = load_margins()
    rates = margin_rates(damage)
    rates.to_csv(RESULTS / 'margin_rates.csv', index=False)
    shares = small_share(damage, grid)
    shares.to_csv(RESULTS / 'small_margin_share.csv', index=False)
    numbers(grid, grps, corr, rates, shares).to_csv(RESULTS / 'numbers.csv', index=False)


if __name__ == '__main__':
    main()
