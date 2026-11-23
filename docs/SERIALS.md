# Serials

| Source | Content | Used by |
|---|---|---|
| W&B `nycu_pcs/TiT`, serials 10000–10016 | HQQ grid for 16 datasets: FP16 baselines and quantized runs of the FT and FZ checkpoints; CAL cells from 10016 only | `data/hqq_grid.csv` |
| W&B `nycu_pcs/TiT`, serial 10017 | HQQ grid for DAF:re, all three strategies | `data/hqq_grid.csv` |
| W&B `nycu_pcs/Backbones`, stage 2 | the seeded training runs of the Backbones study that produced the checkpoints | `data/wandb_stage2_seeded_runs.csv`, provenance check |

The grid was selected and exported in `quant_analysis` (its `docs/SERIALS.md` gives the selection rule and the
export run, `20261121_legacy_hqq_s10000_10017_dafb`). This repo froze that export; it trains and evaluates nothing.
