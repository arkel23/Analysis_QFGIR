# Rerun protocol (draft)

This is a guideline for redoing the paper's quantization and margin experiments in one consistent, reproducible
setup. Nothing in it is implemented yet. It is to be implemented when HQQ and the `tonyhsu0110/TGDA` and
`lilil0724/TGDA` forks are merged into `arkel23/TGDA`. Every fact below cites the code it was read from: TGDA
`arkel23` at `4767b73` (`projects/TGDA`), the `lilil0724` clone at `33264be`, and the HQQ fork `arkel23/hqq` at
`76f827b` (`projects/hqq`).

## 1 How TGDA and HQQ work — read before any experiment

### TGDA quantization path

- **Entry point.** `python -m tgda.model_utils.quant_utils.eval_quant`. The model is evaluated in FP, then quantized
  in place and evaluated again.
- **arkel23** (`eval_quant.py`):
  - `_quantize_and_eval_hqq` (l.236) builds `BaseQuantizeConfig` from the flags and calls `apply_hqq_quantization`
    without `exclude_names`.
  - Exclusion therefore falls back to `get_exclude_names` (`hqq_wrapper.py:204`), which matches `dfsm.1`, `head.head`
    or `head`.
  - CAL's classifiers `cam_head` and `fc` (`modules_others/cal.py:244,253`) do not match, so they are quantized.
- **lilil0724** (`eval_quant.py`):
  - passes `exclude_names=parse_hqq_exclude(args.hqq_exclude)` (l.273), matched by whole dotted path segments;
  - `validate_args` (l.135) requires `--hqq_compute_dtype float32` when AMP is off.
- **Flags** (arkel23 `build_args.py`):
  - `--hqq_quant_zero` and `--hqq_quant_scale` are `store_false` (l.351, 353). They default to True, and passing a
    flag turns it off.
  - `--test_multiple` defaults to 4 (l.457), which adds four extra test passes.
- **Outputs.** Per-image predictions go to `ind_preds.csv` (`--ind_preds_results`, `build_args.py:89`). The FP pass
  and the quantized pass write the same file, so the quantized pass overwrites the FP one.
- **Settings already in use differ.**
  - The HQQ grid (serial 10016 script) ran at batch 32 with test resize 300.
  - The per-image exports (serial 20004) ran at batch 64 with a center crop.

### HQQ (fork `76f827b`, version 0.2.8.post1)

- **Layers.** Only `nn.Linear` layers are replaced, by `HQQLinear`. Convolutions stay in floating point.
- **Scale and zero point.** Each group of `g` consecutive weights in a row shares one scale and one zero point
  (`Quantizer.quantize`, `quantize.py` ~l.120–160).
- **The scale and zero quantization flags are ignored.** `HQQLinear.initialize()` (l.491–499) prints "Quantizing
  zeros/scales is deprecated. This setting will be ignored." and sets `scale_quant_params` and `zero_quant_params` to
  `None` before quantizing.
- **The stored dtype of the scale and zero point depends on the device.**
  - The default optimizer is `optimize_weights_proximal_legacy` (`optimize.py:209`, aliased at l.261). It casts the
    weights, scale and zero point to `float16` on CUDA and `float32` on CPU (l.231–234), and returns them in that
    dtype (l.251–252).
  - So a GPU run stores both in FP16, which costs `b + 32/g` bits per weight, and a CPU run stores them in FP32
    (`b + 64/g`).
  - This must be measured, not assumed (§2).
- **Packing** (`bit_to_packing`, `quantize.py:40`): 8, 6 and 5 bits are packed as 8-bit words (no 5- or 6-bit
  packing), 4 bits as 4-bit, 3 bits as 3-bit in 32-bit words, and 2 and 1.58 bits as 2-bit. So the bits stored in
  memory differ from the nominal bit width at 5, 6 and 1.58 bits.
- **The pin.** The lilil0724 code needs the fork (`requirements.txt:20`, `hqq @ git+…/arkel23/hqq.git@76f827b`).
  Upstream pip `hqq==0.2.8.post1` lacks `act_bits` and breaks it.

### quanto (for convolutional backbones)

This follows the QHSIC session's setup (`projects/QHSIC`, main `571cec0`, `qhsic/quant_utils/quantize_quanto.py`).

- **Package and call.** `optimum-quanto==0.2.7`, weights only:
  `quantize(model, weights=qint{2,4,8}, activations=None, exclude=[exact names]); freeze(model)`.
- **Layers.** Linear and Conv2d are quantized. LayerNorm weights and other convolution types stay float.
- **Bit widths.** 2, 4 and 8 only.
- **Groups.** Not settable. Rows are split into groups of 128, stepping down to 32; when none fits, there is one
  scale per output channel. At 4 bits, weights cost 4.75–5.21 bits each.
- **Pitfalls.**
  - `exclude` is matched with fnmatch against full module names, so a substring silently excludes nothing; assert
    the excluded list.
  - The 2- and 4-bit unpacking needs `ninja`, or the model runs on CPU.
- **Comparability with HQQ.** On the same Linear layers the two match within seed noise at 2 bits (QHSIC serials
  60020/60021). Conv2d quantization adds loss, so convolutional backbones form a separate quantizer arm.

## 2 Pre-flight checks before any grid run

A run stops if any check differs from this protocol. All results are written into the run manifest.

1. **One Linear layer per backbone.** Quantize it and record:
   - the packing of `W_q`;
   - the dtype of `meta['scale']` and `meta['zero']`;
   - the measured bits per weight, including the scale and zero point.
2. **One checkpoint per backbone.** Evaluate it in FP and at one setting. The FP accuracy must match the accuracy
   stored in the checkpoint.
3. **Exclusions.** Assert that the excluded module names are exactly the classifier heads, including CAL's `cam_head`
   and `fc`.

## 3 One canonical code base

- One `arkel23/TGDA` commit with the fork changes merged, and HQQ pinned to `arkel23/hqq@76f827b`, or a newer pin named
  in the manifest.
- The HQQ scale and zero flags are removed, or default to off, so the code states what HQQ does.
- The exclude list is passed explicitly.
- `test_multiple=0` for quantized evaluation.
- One test transform and one batch size for every run.
- Paths are arguments, with no hardcoded `/work/...` paths.

## 4 `--save_logits`

- **Writer.** Port the lilil0724 writer (`tools/feature_analysis`, `ArtifactWriter`, schema 2) into `eval_quant`,
  instead of a new format. The quant_analysis readers already accept it.
- **Per checkpoint and condition**, in separate `fp/` and `<condition>/` directories:
  - `samples.json` (sample ids, targets);
  - `logits.npy`;
  - `predictions.csv` (prediction, correct, confidence, margin);
  - `manifest.json`: TGDA commit, HQQ commit, checkpoint, config and data sha256, seed, batch, compute dtype, the
    measured scale and zero dtype, exclude list, and the §2 results.
- **Disk.**
  - Full logits for all 153 frozen, fine-tuned and CAL checkpoints of the three ViT-family backbones take about
    15.8 GB per condition at float16. iNat17 and DAFB are 91% of that.
  - Save full logits for FP and the headline settings.
  - For every other setting, save predictions plus the top-2 classes and the logit spread (about 90 MB per
    condition).

## 5 The grid

- **ViT family** (ViT-B/16, Swin-B, BEiTv2-B), quantized with HQQ:
  - 17 datasets × FZ, FT and CAL × bits {2, 3, 4, 5, 6, 8} × group sizes {8, 32, 128, 512};
  - bits 1 and 1.58 are dropped, since every dataset collapses there.
- **Convolutional backbones** of the Backbones study, quantized with quanto at 2, 4 and 8 bits: ConvNeXt-B (in22k),
  ResNet-101, ResNetV2-101, BiT-M R101x3, VAN-B3 and VGG19-BN.
- **The bridge between quantizers.** The ViT family also runs through quanto with Linear layers only, at 2, 4 and 8
  bits.
- **Checkpoints.** The published FGIR-Backbones release on the Hugging Face Hub (`ERISLab/FGIR-Backbones`, cached in
  `/mnt/hdd10tb/edwin/hf/hub/models--ERISLab--FGIR-Backbones`), indexed by the `fgir_zoo` repo's
  `backbones/manifest.csv`: 9 backbones × 17 datasets for FZ, FT and CAL at 224 px. The pre-flight checks confirm
  each needed checkpoint is on the Hub; the copy in `/mnt/hdd10tb/edwin/deprecated/backbones_zoo_20260922/` is
  scratch.
- **Serials.** One serial per backbone family and quantizer, recorded in `docs/SERIALS.md`.
- **Where to run.** On server-3090 after its GPU driver mismatch is fixed, or on nano4 under the `sbatch_jobs/` rules.

## 6 Acceptance

- FP accuracies match the stored checkpoint accuracies.
- Rerun quantized accuracies match the paper's grid within a stated tolerance, or each difference is explained.
- The margin and turned-wrong tables are computed from the saved logits at the headline setting. They replace the
  W3-only `data/margin_damage.csv`.
