# Author annotations on v2 and their resolution in v3

Source: `reviews/main_v2_annotated.pdf` (the author's upload; 20 annotations, pages 1–4), extracted
with PyMuPDF in page order. FreeText items are comments; Highlight items mark the text a comment refers to. The
author also asked in conversation for the leaf/other midrule of Tab. 1 to be explained, for FT and CAL to move to
an appendix, and for the paper to focus on frozen backbones.

| # | Page | Annotation (verbatim; highlights in quotes) | Resolution in v3 |
|---|---|---|---|
| 1 | 1 | fine-tune -> employ | Intro: "FGIR systems employ large pretrained backbones"; abstract: "A common way to employ a vision foundation model". |
| 2 | 1 | "fine-tune" | As 1. |
| 3 | 1 | "Abstract Fine-grained image recognition (FGIR) distinguishes vi-sually similar subcategories, … Post-train…" | Abstract rewritten around a frozen backbone shared by many datasets; still opens on FGIR. |
| 4 | 1 | this level of detail wrt the citations of PTQ … Or only knowing that in these domains the PTQ cost in terms of accuracy is not all the same; low-resource languages are more affected? | One sentence for text and speech ("…low-resource languages are the most affected") with the four citations; one sentence for vision. Bouguerra et al. dropped. |
| 5 | 1 | "medical imaging datasets and backbones [18]. However, to the best of our knowledge, no study has compared many FGIR datasets quantized with the same backbones and the same quantizer. Since…" | Removed. |
| 6 | 1 | this feels like a weak motivation: no study has compared many FGIR datasets | Replaced by the frozen-backbone gap (v4): "Since these studies evaluate one quantized model on every language, the difference in the drop comes from the data. … When the drop is compared across datasets, each dataset often has its own fine-tuned model [23], so a difference in the drop can also come from the model. A frozen backbone removes most of the difference between the models. Its quantized weights are the same for every dataset, and only a small classifier differs." |
| 7 | 2 | "no dataset is favored by the choice of a calibration set. Since the drop depends strongly on the number of bits, we run it at bit widths from 1 to 8. Figure 1 shows the result at 4 bits, u…" | Intro no longer describes the quantizer; HQQ and the bit widths are in Setup. |
| 8 | 2 | unnatural | As 7. |
| 9 | 2 | "than every other dataset. However, the leaf datasets also start from the lowest accuracy before quantization, 32.5%" | Now leads to RQ2: "Since the quantized weights do not change, the difference must come from the data and from the classifier trained on it." |
| 10 | 2 | "Models. Rather than training new models, we quantize checkpoints from a prior FGIR study [23], to which we refer for the training details. The checkpoints cover three…" | Rewritten in plain sentences: "We quantize checkpoints from a prior FGIR study and refer to it for the training details. The study used three pretrained backbones…" |
| 11 | 2 | "tention learning (CAL) [21] also fine-tunes all weights, but it is designed for FGIR and augments the training images by cropping and masking the regions that attention maps select [8]." | Moved to Appendix A and split into two sentences. |
| 12 | 2 | unnatural | As 10. |
| 13 | 2 | unnatural | As 11. |
| 14 | 2 | "s gives" ("Each backbone and strategy thus gives one checkpoint per dataset.") | Removed. |
| 15 | 2 | " one scale and one zero poin" | "…share one scale and one zero point, both stored in FP16." The console logs of every serial show FP16 storage (HQQ 0.2.8.post1 ignores the flags that would quantize them), so FP16 is printed, not the 32-bit the annotation suggests. |
| 16 | 2 | floating-point / 32-bit floating point scale and zero point | As 15. |
| 17 | 2 | increasing the effective bits per weight | "Smaller groups approximate the weights more closely, but they increase the effective bits per weight from b to b + 32/g." |
| 18 | 3 | One analysis that I think is particularly interesting is the frozen checkpoints. … What does that mean in terms of the analysis done previously and analysis that we could do in the future? | FZ is now the main study, reported per backbone (Fig. 1, Tab. 1, Tab. 2). Setup states the verified backbone identity. Sec. 3.2 explains the drop through the margin (Fig. 3). Future work: margins at 4 bits, and separating the backbone's feature perturbation from the classifier's margin. |
| 19 | 4 | Is this abundance of p-values needed? … It looks crowded and the p and rho look very similar and just make it confusing. | p-values removed; bold marks p < 0.05. The correlations are columns of Tab. 2, one row per backbone. |
| 20 | 4 | this last sentence is not clear and why is it bolded is even less clear. What I would be asking is why is the accuracy before quantization the explanation for the drop? Think back about what I asked about earlier regardizing the FZ checkpoints | The old sentence is removed. Sec. 3.2 answers the question; its bold sentence: "The same quantized backbone costs more accuracy on datasets with low accuracy before quantization, because more of their correct images are close to the decision between two classes." |
| — | 3 | (conversation) Tab. 1's midrule between leaf and other datasets comes out of nowhere | Labeled group rows, "Leaf cultivar datasets" and "Other datasets", each block ending in its mean row. |
