How Does the Dataset Affect Post-Training Quantization in Fine-Grained Image Recognition?
Download PDF
Bo-Kai Huang, Edwin Arkel Rios, Min-Chun Hu, Bo-Cheng Lai 
24 Nov 2026 (modified: 07 Dec 2026)
Submitted to Data4VFM
Data4VFM, Area Chairs, Reviewers, Authors
Revisions
BibTeX
CC BY 4.0
Keywords: Post-training quantization, fine-grained image classification, weight-only quantization, model compression, vision transformers
TL;DR: One quantized frozen backbone loses far more accuracy on some fine-grained datasets than on others. Datasets with low accuracy before quantization drop most, because more of their correct images have a small margin.
Abstract:
Fine-grained image recognition (FGIR) distinguishes visually similar subcategories, such as bird species or plant cultivars. A pretrained backbone for FGIR is either fine-tuned for each dataset or employed frozen with only a classifier per dataset, so that one backbone serves many datasets. Post-training quantization (PTQ) makes a backbone cheaper to store and run. In text and speech, the drop from quantization differs between languages for the same model. In vision, the drop has been compared across datasets with a separate fine-tuned model for each, so it is unclear whether it differs when the quantized backbone is the same. We quantize the weights of three frozen backbones and evaluate them on 17 FGIR datasets. At 4 bits, the 5 leaf cultivar datasets drop 10.4–63.9% of their accuracy on average, depending on the backbone, against 1.1–13.0% for the other datasets. The accuracy before quantization orders this drop, because datasets with low accuracy have more correct images with a small margin between their two highest class scores. The bit width of a shared backbone should therefore be chosen on the datasets it serves.

Submission Number: 58
Discussion
Filter by reply type...
Filter by author...
Search keywords...

Sort: Newest First
4 / 4 replies shown
Add:
Paper Decision
Decisionby Program Chairs05 Dec 2026, 13:12 (modified: 07 Dec 2026, 00:54)Program Chairs, Area Chairs, Reviewers, AuthorsRevisions
Decision: Reject
Meta Review of Submission58 by Area Chair npCE
Meta Reviewby Area Chair npCE05 Dec 2026, 12:55 (modified: 07 Dec 2026, 00:53)Area Chairs, Authors, Reviewers, Program ChairsRevisions
Metareview:
Idea of fixing bacbone being quantized followed by evaluating on ,multiple datasets is interesting. Section 3.2 explaining the reason for the drop is also interesting. Agree with reviewer comments on missing related work, limited explanation for drop, narrow setup and relative vs absolute drop. This is a good start, but it will need more work before it can be shared with the community. Thoroughly studying the space and analyzing the findings will help share more insights to the community, which will help progress research.

Recommendation: Reject
Confidence: 5: The area chair is absolutely certain
Good question and clean experiment, but the evidence for the main claim is thin
Official Reviewby Reviewer YDLo02 Dec 2026, 23:33 (modified: 07 Dec 2026, 00:52)Program Chairs, Area Chairs, Reviewers, AuthorsRevisions
Review:
The paper studies what happens when one image model is compressed (its weights stored with fewer bits) and then used on 17 different fine-grained datasets. It finds that accuracy falls much more on five plant-leaf datasets than on the others. The paper's explanation is that these datasets were already hard for the model before compression, so its correct predictions on them were less confident and easier to break.

Strengths

Sharing one frozen backbone across datasets is a clean way to isolate the effect of the data.
The paper is clear and open about its limits (Sec. 4).
The takeaway is practical: a bit width picked on common benchmarks can be too low for harder datasets.
Weaknesses

The finding depends on the relative-drop metric. In absolute points the gap between the two groups is much smaller (Table 2). Relative drop also divides by starting accuracy, so its link with starting accuracy is partly built in. Suggested fix: report absolute drops per dataset alongside the relative ones.
No error bars. Each result is a single run, and several leaf datasets are very small (Table 1). The five leaf datasets also come from one benchmark, so they act like one domain. Suggested fix: add confidence intervals and another low-accuracy domain.
The explanation is partial. The margin analysis uses a different bit width than the main results, and the paper notes it does not fully explain the gap (Sec. 3.2). Suggested fix: soften the causal wording or run the analysis at the same setting.
Narrow setup. The results use one quantization method and three backbones of one size. Suggested fix: add a second method.
Rating: 3: Borderline
Confidence: 2: The reviewer is willing to defend the evaluation, but it is quite likely that the reviewer did not understand central parts of the paper
Post-Training Quantization study
Official Reviewby Reviewer EPrD02 Dec 2026, 06:47 (modified: 07 Dec 2026, 00:52)Program Chairs, Area Chairs, Reviewers, AuthorsRevisions
Review:
Summary. The manuscript studies whether the accuracy drop from post-training quantization depends on the dataset when a single frozen backbone is shared across many fine-grained recognition datasets. Quantizing three backbones and evaluating them on 17 datasets, the authors find that the drop varies widely between datasets, with leaf cultivar datasets being the most affected. They show that the accuracy before quantization orders the drop and explain this through the margin between the two highest class scores, concluding that the bit width of a shared backbone should be chosen on the datasets it serves.

Strengths
Interesting and well-motivated question. The paper transfers a question studied in multilingual text and speech quantization to vision, and identifies a gap in prior work: earlier vision studies compared datasets with a separate fine-tuned model for each, so a difference in the drop could also come from the model. Asking the question in the frozen, shared-backbone setting (Section 1) is timely given how vision foundation models are deployed.
Sound experimental setup. Using a frozen backbone keeps the quantized weights identical across datasets, so differences in the drop can be attributed to the data and its classifier. The choice of a calibration-free method (HQQ) avoids favoring any dataset through calibration images (Section 2). Reporting both relative and absolute drops addresses the concern that a large relative drop could simply come from a low starting accuracy (Table 2). The fine-tuned results (Appendix A) show the leaf datasets still drop more when each dataset has its own backbone.
Clear findings with practical implications. The leaf datasets need one or two more bits to match the drop of the other datasets (Table 2), so a bit width chosen on common FGIR benchmarks underestimates the drop on harder datasets. This is a concrete, actionable message for practitioners.
Weaknesses
Missing related work section. Prior work is discussed only briefly in the introduction (l. 032–046). A dedicated section would better position the contribution with respect to PTQ methods for vision transformers, studies of uneven or unfair effects of quantization across classes and groups, and frozen-backbone evaluation of foundation models.
Limited explanation of why the drop happens. The margin analysis explains part of the effect, but the authors acknowledge that it does not explain the whole difference. At equal margin, leaf images are turned wrong more often than other images, and within the leaf datasets the accuracy before quantization does not order the drop (l. 184–189). The margin analysis is also run only at W3/G128 (l. 169–170), where BEiTv2-B turns most correct images wrong at every margin. Further experiments are needed to understand what, beyond the dataset itself, drives the drop. Examples include measuring how much the quantized backbone perturbs each dataset's features, which the authors list as future work (l. 209–212). Another option is to characterize datasets with an intrinsic complexity measure of their representations, such as a maximum-entropy or coding-rate measure, rather than only accuracy and dataset size.
Suggestions for Main Conference Readiness
Beyond the extensions already outlined in Section 4, the authors could consider the following directions to strengthen the work for a main conference venue:

Different quantization strategies: Evaluate calibration-based PTQ methods (e.g., GPTQ, AWQ) and activation quantization, and test whether the choice of calibration data changes which datasets are most affected.
Modern self-supervised backbones and larger models: Extend the study to recent SSL foundation models such as DINOv2 and DINOv3, and to larger model sizes, which are the backbones most often shared frozen in practice.
Broader bit-width analysis: Report the full grid of bit widths and group sizes, and explore mixed-precision settings that assign more bits to the layers most responsible for the drop on low-accuracy datasets.
Considering the interesting question, sound experimental setup, and clear practical message, I recommend accepting this manuscript.

Rating: 5: Accept
Confidence: 3: The reviewer is fairly confident that the evaluation is correct
