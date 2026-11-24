"""Datasets, groups, backbones, strategies and quantization configurations, in print order."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
RESULTS = ROOT / 'results_all'
PAPER = ROOT / 'paper'

LEAF = ['soyageing', 'soygene', 'soyglobal', 'soylocal', 'cotton']
OTHER = ['aircraft', 'cars', 'cub', 'dafb', 'dogs', 'flowers', 'food', 'inat17', 'moe', 'nabirds', 'pets', 'vegfru']
DATASETS = LEAF + OTHER
GROUPS = {'leaf': LEAF, 'other': OTHER}
GROUP_LABELS = {'leaf': 'Leaf', 'other': 'Other'}
DATASET_LABELS = {
    'aircraft': 'Aircraft', 'cars': 'Cars', 'cub': 'CUB', 'dafb': 'DAFB', 'dogs': 'Dogs', 'flowers': 'Flowers',
    'food': 'Food', 'inat17': 'iNat17', 'moe': 'Moe', 'nabirds': 'NABirds', 'pets': 'Pets', 'vegfru': 'VegFru',
    'soyageing': 'SoyAgeing', 'soygene': 'SoyGene', 'soyglobal': 'SoyGlobal', 'soylocal': 'SoyLocal',
    'cotton': 'Cotton',
}

MODELS = {
    'vit_b16': 'ViT-B/16',
    'swin_base_patch4_window7_224_in22k': 'Swin-B',
    'beitv2_base_patch16_224_in22k': 'BEiTv2-B',
}
STRATEGIES = {'fz': 'FZ', 'ft': 'FT', 'cal': 'CAL'}
MAIN = 'fz'
FINE_TUNED = ['ft', 'cal']
PAIRS = [(m, s) for m in MODELS for s in STRATEGIES]

BITS = [1.0, 1.58, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0]
GROUP_SIZES = [8, 32, 128, 512]
PLOT_BITS = [3.0, 4.0, 5.0, 6.0, 8.0]
HEADLINE = (4.0, 128)
STRESS = (3.0, 128)
PROPERTIES = ['fp', 'num_train', 'classes', 'ipc', 'ric']
MARGIN_BINS = [0.0, 0.25, 0.5, 1.0, 2.0]
SMALL_MARGIN = 0.5
EXPORT_MODELS = {'vit_b16': 'vit_b16', 'swin_base_patch4_window7_224_in22k': 'swin_base_patch4_window7_224_in22k',
                 'beitv2_base_patch16_224': 'beitv2_base_patch16_224_in22k'}


def group_of(dataset):
    return 'leaf' if dataset in LEAF else 'other'


def tag(bits, group_size):
    return f'w{bits:g}g{group_size}'.replace('.', 'p')
