# Citation audit, Analysis_QFGIR paper/sec/0..4

Local extracts used: FGVC13 PDF (`BackbonesAnalysis/drafts/main_v1_cvprw26.pdf`, = arXiv 2605.18700v1, the only version), HSI PDF, MultilingualQASR `paper/main.tex`. UFG (yu2021) read by OCR of the CVF PDF.

## 1. Claim check

| # | Sec | Fragment | Key | Verdict | Evidence (source) | Proposed rewording |
|---|---|---|---|---|---|---|
| 1 | Intro | "bird species, car models or plant cultivars" | wah2011cub | SUPPORTED | CUB-200-2011 bird species dataset (title) | |
| 2 | Intro | same | krause2013cars | SUPPORTED | Stanford Cars, 196 car models (title) | |
| 3 | Intro | same | yu2021benchmark | SUPPORTED | "identifying the plant cultivars (a sub-class of species) via leaf images" (CVF PDF p.2) | |
| 4 | Intro | "FGIR systems fine-tune large pretrained backbones" | rios2026largescale | SUPPORTED | "9 pretrained backbones ... Fine-Tuned (FT), where all backbone parameters are updated" (FGVC13 PDF) | |
| 5 | Intro | "PTQ stores these weights with fewer bits without retraining" | gholami2021survey | SUPPORTED | "In PTQ, all the weights and activations quantization parameters are determined without any re-training of the NN model." (arXiv 2103.13630) | |
| 6 | Intro | "degrade more on languages written in non-Latin scripts" | marchisio2024how | SUPPORTED | "languages are disparately affected by quantization, with non-Latin script languages impacted worst" (aclanthology 2024.findings-emnlp.935) | |
| 7 | Intro | "more for low-resource languages, and more for ... lower baseline scores" | marie2025uneven | SUPPORTED | "significant degradation occurs for low-resource and typologically diverse languages"; "the worse the baseline score of a language, the more it suffers" (arXiv 2508.20893) | |
| 8 | Intro | "low-resource languages are the most affected" | ferraz2024efficient | SUPPORTED | "only model-related bias are amplified by quantization, impacting more low-resource languages and smaller models" (arXiv 2405.00966) | |
| 9 | Intro | "drop relative to the baseline varies more between models than between languages" | rios_evaluating_2026 | SUPPORTED | "the penalty varies far more between models than between resource tiers" (MultilingualQASR main.tex l.70) | optional: "...than between resource tiers" |
| 10 | Intro | "drop of calibration-based PTQ differs between the classes of CIFAR-10 and ImageNet" | yuan2023benchmarking | SUPPORTED | "Class 6 of ImageNet experience a decrease of more than 6% ... Class 5 ... less than 1%"; "Class 8 of CIFAR-10 drops significantly" (arXiv 2303.13003) | |
| 11 | Intro | "relate unequal drops between classes and demographic groups to class imbalance" | liu2025unfairness | SUPPORTED (abstract only) | "two responsible factors ... class imbalance produces distinct values of the aforementioned factors among different attribute classes" (PMLR v267 liu25au) | |
| 12 | Intro | "improves accuracy on some benchmarks but not under covariate shift" | bouguerra2025less | PARTLY | "it can simultaneously improve accuracy, calibration, OOD detection, and robustness to noise, though not to covariate shift" (arXiv 2509.21173v4) | "quantization can improve accuracy and robustness to noise, but not robustness to covariate shift" |
| 13 | Intro | "changes discrimination and calibration differently across three medical imaging datasets" | ozdemir2026bridging | SUPPORTED | "the impact of quantization on discrimination and calibration varies across tasks and architectures"; datasets BrainMRI, ChestXray, SkinCancer (PMLR v333) | optional: "...varies across three medical imaging datasets and across architectures" |
| 14 | Intro | "Mars scenes drop less under PTQ than Earth observation scenes" | sarker2026hsi | SUPPORTED | "Mars datasets lose noticeably less accuracy than their Earth counterparts, and this pattern holds across all four architectures" (HSI PDF Sec. 4.5) | |
| 15 | Intro | "quantize the checkpoints of a prior FGIR study ... three backbones ... three strategies on 17 datasets" | rios2026largescale | PARTLY | "the Image Size and Training Setting analyses are evaluated on the 4 original datasets" (FGVC13 PDF); BEiT appears only as "BEiT B-16" in Fig. 2/3 legends, never named or cited in text | "the checkpoints released by a prior FGIR study~\cite{rios2026largescale}" (the release, "over 700 pretrained checkpoints", is stated) |
| 16 | Intro | "HQQ ... which supports 1 to 8 bits" | badri2023hqq | NOT SUPPORTED | Blog evaluates only 8, 4, 3, 2 bits; "1 to 8" and "1.58" absent (dropbox.github.io/hqq_blog). Repo: "nbits (int): supports 8, 4, 3, 2, 1 bits" (github.com/dropbox/hqq). 5, 6, 1.58 bits are in neither. | "HQQ~\cite{badri2023hqq}, which works at bit widths down to 1 bit" or "...which we run at 1 to 8 bits"; say where 1.58/5/6 come from (lab fork) |
| 17 | Intro | "HQQ also needs no calibration data" (same cite) | badri2023hqq | SUPPORTED | "Our approach, requiring no calibration data, significantly speeds up the quantization" (blog) | |
| 18 | Setup | "four soybean and one cotton leaf image datasets" | yu2021benchmark | SUPPORTED | SoyAgeing, SoyGene, SoyGlobal, SoyLocal "soybean"; "Cotton80 ... from one plant species, cotton" (CVF PDF Sec. 3.2) | |
| 19 | Setup | aircraft | maji2013fine | SUPPORTED | FGVC-Aircraft (title) | |
| 20 | Setup | cars | krause2013cars | SUPPORTED | (title) | |
| 21 | Setup | birds | wah2011cub | SUPPORTED | CUB (title) | |
| 22 | Setup | birds | vanhorn2015nabirds | SUPPORTED | NABirds (title) | |
| 23 | Setup | dogs | khosla2011dogs | SUPPORTED | Stanford Dogs (title) | |
| 24 | Setup | pets | parkhi2012pets | SUPPORTED | Oxford-IIIT Pets "Cats and Dogs" | |
| 25 | Setup | flowers | nilsback2008flowers | SUPPORTED | Flowers-102 | |
| 26 | Setup | food | bossard2014food | SUPPORTED | Food-101 (title) | |
| 27 | Setup | vegetables and fruit | hou2017vegfru | SUPPORTED | VegFru (title) | |
| 28 | Setup | natural species | vanhorn2018inat | SUPPORTED | iNat17 (table name) is this CVPR 2018 dataset | |
| 29 | Setup | anime characters | rios2021dafre | SUPPORTED | DAF:re (title); FGVC13 cites "DAFB [5, 23]" = Danbooru2021 + DAF:re | |
| 30 | Setup | anime characters | rios2026largescale | WRONG SOURCE | FGVC13 cites Moe as "Moe [1]", "[1] Tagged Anime Illustrations." (FGVC13 PDF refs) | cite the Kaggle "Tagged Anime Illustrations" (moeimouto-faces) entry for Moe |
| 31 | Setup | "refer to it for the training details" | rios2026largescale | SUPPORTED | Sec. 2 gives LR search over "0.3, 0.1, 0.03, 0.01, 0.003" (FGVC13 PDF) | |
| 32 | Setup | ViT-B/16 | dosovitskiy2021vit | SUPPORTED | ViT (title) | |
| 33 | Setup | Swin-B | liu2021swin | SUPPORTED | Swin (title) | |
| 34 | Setup | BEiTv2-B | peng2022beitv2 | SUPPORTED as model cite | BEiT v2 (title). But FGVC13 labels it "BEiT B-16" and cites no BEiT paper; the later IEEE Access draft (v11) cites BEiT v2 for it | |
| 35 | Setup | "It trains ... at 224 pixels with three strategies" | (rios2026largescale, from l.60) | PARTLY | FZ/FT/CAL at "Image Size 224 (IS224) ... across 9 Backbones and 4 Datasets" (FGVC13 Fig. 3) | same fix as row 15 |
| 36 | Setup | CAL "fine-tunes all weights and augments ... cropping and masking regions selected by attention maps" | rao2021cal | PARTLY | CAL itself: "use the weakly supervised data augmentation method as suggested by [19]" (= WS-DAN; arXiv 2108.08728 Sec. 4); code: "Our implementation is based on ... WS-DAN" (github raoyongming/CAL/fgvc). Abstract describes counterfactual attention, no augmentation. "cropping and masking" wording is FGVC13's: "CAL ... based on data-aware cropping and masking augmentations" | "CAL~\cite{rao2021cal} fine-tunes all weights, learns attention maps with counterfactual supervision, and, following WS-DAN, crops and masks the regions they select" (add WS-DAN, Hu et al. 2019, arXiv 1901.09891) |
| 37 | Setup | "report the relative accuracy drop ... as multilingual quantization studies do" | marchisio2024how | SUPPORTED | "we primarily report results as relative degradation compared to this FP16 baseline: %∆ = (score_quantized − score_FP16)/score_FP16 ∗ 100" | |
| 38 | Setup | same | rios_evaluating_2026 | SUPPORTED | "the relative penalty, the increase as a percentage of the baseline CER" (main.tex l.66) | |
| 39 | Results | "languages with lower baseline scores degrade more" | marie2025uneven | SUPPORTED | "the worse the baseline score of a language, the more it suffers from quantization" | Note: Marie's drop is in COMET points (absolute), the sentence compares it with a relative-drop correlation; acceptable as "agrees" |

## 2. Bib completeness

All 33 keys are cited; no uncited entries; no missing keys.

- bouguerra2025less: now published. `@inproceedings`, booktitle "Proceedings of the 43rd International Conference on Machine Learning (ICML)", PMLR 306, pages 9363--9391, year 2026; second author is "Montoya Vasquez, Daniel Alfonso" (bib has "Montoya, Daniel") (proceedings.mlr.press/v306/bouguerra26a.html).
- yuan2023benchmarking: arXiv only; also appeared at "2nd ICML Workshop on New Frontiers in Adversarial Machine Learning" 2023 (icml.cc/virtual/2023/26087). Optional note.
- marie2025uneven: arXiv only; no published version found.
- badri2023hqq: blog. If row 16 keeps "1 bit", cite the GitHub repo too (only it lists 1 bit).
- rao2021cal, yu2021benchmark, liu2021swin: pages are CVF open-access numbers (1025--1034, 10285--10295, 10012--10022); IEEE Xplore gives 1005--1014, 10265--10275, 9992--10002 (Crossref). Either is fine; keep consistent.
- rios2026largescale: no pages; arXiv only v1. Whether FGVC13 is archival in CVPRW not checked.
- sarker2026hsi: no pages/proceedings; not verified online.
- rios_evaluating_2026: non-archival workshop, has url/note; fine.
- peng2022beitv2, maji2013fine, rios2021dafre: arXiv only; no proceedings version known.
- khosla2011dogs, dosovitskiy2021vit, wah2011cub: no pages, normal for these venues.
- Missing entries if fixes applied: WS-DAN (row 36), Kaggle Tagged Anime Illustrations (row 30).
- Double-blind: rios2021dafre, rios2026largescale, rios_evaluating_2026, sarker2026hsi share authors; text cites them in third person.

## 3. Summary

1. HQQ "supports 1 to 8 bits" is not in the cited blog (8/4/3/2 only); the repo lists 8/4/3/2/1; 1.58, 5, 6 bits are in neither. Reword and/or cite the repo/fork.
2. CAL's crop/mask augmentation is WS-DAN's, which CAL adopts; add WS-DAN or reword. Moe needs its own source (FGVC13 cites "Tagged Anime Illustrations"), not rios2026largescale. FGVC13 shows FZ/FT/CAL only on 4 datasets and never names BEiTv2; cite it as the source of the released checkpoints.
3. Update bouguerra2025less to ICML 2026 (PMLR 306, 9363--9391, author name). Minor optional rewordings: rows 9, 12, 13.
