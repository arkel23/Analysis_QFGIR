# Author annotations on short v12 and their resolution in v1

Source: `reviews/short_v12_annotated.pdf` (99 Zotero annotations, pages 1–4), extracted with PyMuPDF in page
order. FreeText items are the author's comments; Highlight items mark the text a comment refers to. v1 is a
rewrite, so most items are resolved by removing the analysis they concern.

| # | Page | Annotation (verbatim; highlights in quotes) | Resolution in v1 |
|---|---|---|---|
| 1 | 1 | Title, abstract and introduction seem disjoint. In particular note how the intr starts with FGIR but the abstract with PTQ | Title, abstract and introduction all open on PTQ in FGIR and the language dependence in text and speech. |
| 2 | 1 | inconsistent usage of the "rention" term (retention only vs accuracy retention) | "Retention" removed; one metric, the relative accuracy drop, defined once in Setup. |
| 3 | 1 | "accuracy retention," | As 2. |
| 4 | 1 | "vulnerable-tail margin of the baseline logits correlates with this difficulty." | Margins removed. |
| 5 | 1 | what difficulty? What is this vulnerable tail margin of the baseline logits? | "Difficulty" and margins removed; the layout checker bans both words. |
| 6 | 1 | "track" | Analogy verbs banned by the layout checker. |
| 7 | 1 | LLM writing | As 6. |
| 8 | 1 | Less is more, what does the QAT comment tell us here since it is mentioned once and never expanded on. | QAT sentence cut. |
| 9 | 1 | "Quantization-aware training (QAT) adapts the parameters ... training data." | As 8. |
| 10 | 1 | "and data-free methods such as half-quadratic quantization (HQQ) need none [1]." | HQQ introduced once, with its reasons (bit widths, no calibration data). |
| 11 | 1 | very long sentences joined by an "and" ... Mention HQQ here but it also does not add to the discussion in this section | Short sentences (checker caps them at 40 words); HQQ appears where the design is described. |
| 12 | 1 | What comes later can also be seen as padding (the comment on calibration, mixed precision or synthetic calibration data). | Those sentences cut. |
| 13 | 1 | "and prediction changes have been linked to small output margins [6]." | Cut with the margins. |
| 14 | 1 | same issue ... "prediction changes ... small output margins comes out of nowhere ... Also no citations to the most relevant studies already studying quant robustness in other fields (NLP and ASR) | Introduction paragraph 1 cites Marchisio, Marie & Fujita, Ferraz and the multilingual ASR study. |
| 15 | 1 | "However, the UFG datasets also have much lower baseline accuracy." | Now the sentence that motivates RQ2. |
| 16 | 1 | this seems important (ufg datasets lower baseline), but Im not sure how this leads to the second question | As 15: RQ2 asks which properties, baseline accuracy first, are associated with the drop. |
| 17 | 1 | "whether the dataset ranking is stable, ... equal margin distributions." | Removed. |
| 18 | 1 | you have 3 research questions here. And why ask these 3 in particular is not obvious | Two RQs, each after the sentence that motivates it. |
| 19 | 1 | "We then measure how far quantization moves the logits ... features of each base-" | Logit perturbation and features removed. |
| 20 | 1 | if [19] and [14] already show this then why do we need to study this again? | Related work now states what each study measured and what it did not (classes, one domain, other modalities). |
| 21 | 1 | "each of the five UFGIR cultivar datasets (UFG) keeps at most 0.55 ... while each FGIR dataset (FG)" | UFG/FG removed. |
| 22 | 1 | this 5 UFGIR and rest as FGIR (FG) definition comes out of nowhere in here and kind of arbitrary | Groups named for what they are: the five leaf cultivar datasets and the other twelve; all are FGIR datasets. |
| 23 | 2 | why mention the version in parenthesis? | No version numbers in prose. |
| 24 | 2 | "conditions," | "Condition" removed; W4/G128 notation defined once. |
| 25 | 2 | "Kendall's W [7] (Sec. B) measures how well the four conditions agree;" | Kendall's W removed. |
| 26 | 2 | "The primary con- ditions" | Primary conditions removed. |
| 27 | 2 | "line and its quantized model (CKA)." | CKA removed. |
| 28 | 2 | a lot of these things are details ... The design choices are not intuitive and ideally you would have some previous study that inspires you | Design follows the multilingual quantization studies: relative drop per language becomes relative drop per dataset. |
| 29 | 2 | i dont this retention is defined yet | Metric defined in Setup before any number. |
| 30 | 2 | "Where retention lies between collapse and full retention," | Removed. |
| 31 | 2 | "At 3-bit weights the UFG datasets lose more ... the FG group is not." | Contributions rewritten, one claim each. |
| 32 | 2 | two separate statements | As 31. |
| 33 | 2 | quantization difficulty? retention? what are we talking about here? | One term: relative accuracy drop. |
| 34 | 2 | follows? same as track: non-standard english, an analogy | Analogy verbs banned. |
| 35 | 2 | "the difficulty" | Removed. |
| 36 | 2 | "and" | Sentences split. |
| 37 | 2 | "matching it" | Margin matching removed. |
| 38 | 2 | matching what? the diff? the logit margin? | As 37. |
| 39 | 2 | "We call these five datasets UFG because they belong to this benchmark, not because of a property we measured." | Cut. |
| 40 | 2 | "The 12 FG datasets cover birds, ... UFGIR bench- mark [28]." | Datasets paragraph lists each domain with its citation; no UFGIR label. |
| 41 | 2 | if what they have in common is just being leaves / cultivar datasets wouldnt it be easier to refer to them that way? | "Leaf cultivar datasets". |
| 42 | 2 | Missing a lot of context regarding the training of these backbones ... mention you use backbones from X study | Checkpoints attributed to the prior FGIR study, in the third person, for training details. |
| 43 | 2 | ... from the perspective of training costs then it should be FZ, FT, CAL | Order FZ, FT, CAL, stated as training-cost order. |
| 44 | 2 | When describing CAL I think it is important to mention it is a specialized FGIR training strategy involving data-aware data augmentation | CAL described as an FGIR strategy with attention-guided cropping and masking. |
| 45 | 2 | "Full fine-tuning (FT) updates the whole network, ... counterfactual at- tention learning" | As 43 and 44. |
| 46 | 2 | "A backbone and a strategy form one setting, and each dataset in one setting defines one context," | "Setting" and "context" removed. |
| 47 | 2 | introduction of more terms without purpose ... if you can avoid coining new terms it should be tried | No coined terms; checkpoint and "combination of backbone and strategy" only. |
| 48 | 2 | ... use a "Because of X we do Y", or "To X, we Y" ... we use HQQ due to its support of varied quantization bits | "Because the drop depends strongly on the number of bits, we use HQQ, which supports 1 to 8 bits." |
| 49 | 2 | "HQQ [1] quantizes the weights ... (HQQ 0.2.8.post1)." | As 23 and 48. |
| 50 | 2 | Otherwise at no point it is obvious why use HQQ ... | As 48. |
| 51 | 2 | Nothing comes to mind when saying retention and difficulty | As 2 and 5. |
| 52 | 2 | Let's say I skipped this section. What happens when I read the results and see conditions? | Results use only W4/G128, defined in Setup and readable on its own. |
| 53 | 2 | what is the objective with this? You're aiming to measure something, right? Or observe something? Start with that | Metric paragraph opens with its purpose: "To compare datasets whose accuracy before quantization differs, ..." |
| 54 | 2 | If they call it accuracy recovery why do we call it retention? | The field's relative drop is used, as in the multilingual studies. |
| 55 | 2 | "accuracy recovery in LLM quantization" | As 54. |
| 56 | 2 | what is the purpose behind this group retention? ... Earlier you mentioned group sizes. Is it that? | "Group" now means only quantization group size; datasets are "the leaf" and "the other" datasets. |
| 57 | 2 | What are these primary conditions? ... | Removed. |
| 58 | 2 | "retention over the 153 contexts of one condi- tion into main effects, two-way interactions and a remain- der." | Variance split removed. |
| 59 | 2 | so this one is a super loaded sentence ... | As 58. |
| 60 | 2 | "We prespecify q10 as the primary margin predictor, with the pass rule in Sec. B." | Removed. |
| 61 | 2 | sounds too important to go into an appendix | No appendix. |
| 62 | 2 | where does this come from? Why do we suddenly jump here? | Margin removed. |
| 63 | 2 | if you call it the 10th percentile why ive it a new name (vulnerable tail). ... | Removed. |
| 64 | 2 | what score? | Difficulty score removed. |
| 65 | 2 | held out error of a linear model of the score? ... | Removed. |
| 66 | 2 | what gap? you called it retention gap earlier but only gap know | "Gap" removed; the checker bans it. |
| 67 | 2 | a bunch of definitions omitted and only mentioned briefly at the end of a paragraph ... | Every quantity defined in Setup before use. |
| 68 | 3 | no per dataset results showing quantization impacted by dataset, only per "groups" | Fig. 1 and Tab. 1 are per dataset. |
| 69 | 3 | This paragraph is kind of long and discussing a bunch of things ... | One topic per paragraph. |
| 70 | 3 | what band? | Transition band removed. |
| 71 | 3 | "positive in 36 of the 36 combinations ... (Fig. 2, right)." | Removed. |
| 72 | 3 | "transition band," | As 70. |
| 73 | 3 | "A bootstrap over datasets places its 95% interval above zero ..." | Bootstrap removed. |
| 74 | 3 | what does this mean? | As 73. |
| 75 | 3 | what four primary conditions? ... why do we need both kendall's w and spearmann correlation? ... | One statistic, Spearman ρ, defined in Setup. |
| 76 | 3 | "difficulty score" | Removed. |
| 77 | 3 | this difficulty score pops up for the 1st time here in the results ... | No new terms in Results. |
| 78 | 3 | ... These numbers ... should had been in a headline table and the text should be alluding to the table ... | Numbers live in Tab. 1 and 2; prose quotes two or three and interprets. |
| 79 | 3 | "among the FG datasets alone the backbone explains more than the dataset," | Removed with the variance split. |
| 80 | 3 | "the dataset therefore affects robustness more than the backbone or the training strategy." | Removed; Tab. 2 shows the backbone and strategy change the size of the drop. |
| 81 | 3 | contradictory? | As 79 and 80. |
| 82 | 3 | "Since prediction changes after quantization concentrate on images with small output margins [6], ..." | Removed. |
| 83 | 3 | ... I find it hard to see why prediction changes ... Also many uses of margins in this paper | As 82. |
| 84 | 3 | what prespecified margin signal? | Removed. |
| 85 | 3 | what is this symboL? rho? spearmann correlation? | ρ defined in Setup as the Spearman rank correlation. |
| 86 | 3 | "median ρ of −0.82 and p < 0.05 in all 9 ... already in baseline accuracy." | Replaced by one correlation per property over datasets (Tab. 1). |
| 87 | 3 | bunch of numbers, no disambiguation of what does this mean ... | As 78. |
| 88 | 3 | "contexts" | Removed. |
| 89 | 3 | "(Fig. 4 in the appendix)." | No appendix. |
| 90 | 3 | "Of the 70 pairs of datasets within one setting ... orders only 7 of these 12 pairs." | Removed. |
| 91 | 3 | many numbers, minimal explanation | As 78. |
| 92 | 4 | "Each dataset is tied to its own checkpoint and inference seed, so these differences are associations, not effects of the data." | Stated in Setup beside the metric, in plain words: each dataset has its own checkpoints and the leaf datasets combine leaf images with low accuracy, so the paper reports associations. |
| 93 | 4 | what does this mean? | As 92. |
| 94 | 4 | "The UFG datasets lose more partly because more of their im- ages sit close to a flip." | Removed. |
| 95 | 4 | very LLM-y: lose, sit, flip. Too many analogies | Banned by the layout checker. |
| 96 | 4 | similar issue throughout this page. Many numbers, minimal interpretation ... | As 78. |
| 97 | 4 | kind of random, out of nowhere. ... CKA (which has never been defined iirc) | CKA removed. |
| 98 | 4 | "track" | As 6. |
| 99 | 4 | LLM-y, analogy, mannered prose | As 6. |

## Simulated reader findings on v12

| Finding | Resolution in v1 |
|---|---|
| Closing "associations, not effects" contradicted contribution 1 | Confound stated in Setup; claims worded as associations throughout. |
| Margin weakness missing from abstract and conclusion | Margins removed. |
| Unit-of-analysis terms used before definition; "group" with two meanings | Only "checkpoint", "combination of backbone and strategy" and quantization "group"; datasets are "leaf" and "other". |
| CKA unexplained | Removed. |
| Backbone tied the dataset at W3/G128 | Variance split removed; Tab. 2 shows the backbone and strategy change the size of the drop. |
| Two gap definitions | One aggregation: means of accuracies, then the ratio. |
| Caveats after claims | Confound before results; the leaf-domain bound sits in the paragraph that reports the association. |
| Quantization setup under-specified | Group size and 1.58 bits described in words; weight-only scope stated. |
| No practical message | Leaf datasets need 5 bits or groups of 8 (Results 3.1, Tab. 1 and 2). |
| Near-chance baselines | Absolute drop reported beside the relative one; the low-baseline row in Tab. 2. |
