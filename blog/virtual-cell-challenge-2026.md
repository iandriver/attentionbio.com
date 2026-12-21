---
layout: post
title: "Virtual Cell Challenge 2026: leaderboard gains and the cell-line gap"
summary: What the 2026 Virtual Cell Challenge leaderboard rewarded, why the top models missed most cell-line differences, and an experiment-budget test for next year.
description: What the 2026 Virtual Cell Challenge learned about predicting knockdowns across cell lines, and how next year could test which experiments a model would run.
deck: The leaderboard improved at recognizing knockdowns. The best entries still struggled to predict how the same knockdown would affect different cell lines.
date: 2026-12-09
read_time: about 10 minutes
image: /blog/virtual-cell-challenge-2026/figures/full1_context_transfer.png
permalink: /blog/virtual-cell-challenge-2026.html
---

Of the 300 knockdowns in the 2026 Virtual Cell Challenge test set, 299 had public measurements in another cell line. K562 alone covered 277. All three winners used those kinds of measurements to estimate responses in a new line. Arc found a limit to that approach on its validation set. On significantly responding genes, the top ten predictions had cosine similarities of 0.38–0.52 to the measured responses. Using the response measured in a different line reached 0.55, the same similarity the measured responses have to each other across lines. [\[1\]](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)

## Teams gained on expression error while gene overlap barely moved

We followed 59 of the September 3 top 100 teams across 20 snapshots on the same validation panel. The median expression-error score (MSE, scaled so higher scores mean lower errors) rose from 0 to 0.158 by October 16. The score for matching a response to the right knockdown (PDS) rose from 0.645 to 0.733. Scores for recovering which individual genes changed stayed near zero.

<figure><a href="virtual-cell-challenge-2026/figures/field_changes.png"><img src="virtual-cell-challenge-2026/figures/field_changes.png" alt="The orange expression-error score leaves zero in September and reaches 0.157 by September 30. The blue knockdown-matching score rises more gradually." loading="lazy"></a><figcaption>Figure 1. The orange line shows MSE for the same 59 teams. The median was 0 on September 12, reached 0.157 by September 30, and ended at 0.158. The heat map shows median changes among teams that switched entries over each interval.</figcaption></figure>
From September 12 to 17, 83 of 460 teams that updated gained more than 0.01 in both PDS and MSE. From October 2 to 9, 176 of 615 did. Scores stayed the same when entry IDs stayed the same. We lack dated method descriptions for most entries.

## The early scorer could reward the same gene totals

MSE pools cells and compares normalized RNA levels after the knockdown. It counts errors across the measured genes, leaving out the gene that was knocked down. Squaring the errors gives large misses more weight. Suppose a downstream gene goes from 100 to 80. A prediction of 40 gets the direction right and predicts a drop three times too large. Moving the prediction to 80 fixes its size.

We saw a version of this in our own submissions. We reduced the size of the predicted changes without refitting the model. The MSE score rose from 0 to 0.114. PDS moved from 0.721 to 0.726, and all four scores based on differential expression fell. The competition sets any MSE score below zero to zero, so a model can improve for a while without its score moving, then appear to jump. See the methods below.

The earlier evaluator could also give a better score for the same expression prediction. Take four simulated cells with 10 reads each for a gene. Give two of them 20 reads and the other two zero. The total is still 40, but the cells look more variable. The evaluator used that extra variation to subtract more estimated sampling error, even though the submitted total was already fixed.

Arc reproduced the loophole on an earlier validation build. Redistributing the same gene totals in a submission that copied the untreated cells raised its internal scaled MSE score from 0 to 0.903. The later formula limits that deduction to the sampling error estimated from real cells and adds a second limit based on how much the predicted profiles vary across knockdowns. The snapshots in Figure 1 use the later scoring references. The snapshots alone cannot tell us whether teams improved their predictions, changed their scale, or changed how they generated cells. [\[7\]](https://github.com/ArcInstitute/cell-eval2/blob/main/docs/vcc2026_metrics/vcc2026-metrics.md)[\[8\]](https://github.com/ArcInstitute/cell-eval2/blob/main/CHANGELOG.md)

## Models could recognize a knockdown and still call hundreds of extra genes

CellularAI combined measured effects by weighting sources for uncertainty and similarity to the destination line. It then estimated a correction from the destination's untreated cells. When generating synthetic cells, the released code adjusts counts toward target Wilcoxon statistics and caps the median number of significant genes. Those steps directly affect how the evaluator calls differential expression. [\[2\]](https://raw.githubusercontent.com/Illumina/CellularAI/main/docs/method.md)

Suppose one knockdown lowers three genes and another raises the same three. Predicting just one decrease can be enough to pick the right knockdown, while missing two of the three genes that changed. PDS rewards the match. The overlap score grades the gene list. Illumina's final PDS was 0.8313, while the best final overlap score for any team was 0.07. Both use a scale where zero is the average-response baseline and one is the split-half reference. The 0.07 measures how little the best entry improved on that baseline for gene overlap. It gives no direct count of genes recovered. [\[1\]](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)

A recognizable response can come with a gene list that is far too long. On the separate validation screens, Illumina's predictions called about 500 genes significant per knockdown, compared with medians of 22–44 in the measurements. Suppose a model called 300 genes and included all 30 that met the significance threshold in the experiment. Only 30 of the 300 genes in the combined list would overlap, even though the model found every measured hit. That's 10% raw overlap in this example, before leaderboard scaling. [\[1\]](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)

A gene can make the predicted list because the model gives it too large a shift or because the simulated cells make a shift easier to detect. Arc's reported scores leave those explanations open for Illumina.

We tested the two explanations on our saved F1 model using 64 knockdowns in public Jurkat and RPE1 screens. We gave each gene its measured average expression and kept the pattern of variation across the model's cells. More than half the extra calls survived: 10,970 of 20,140 (54.5%) in Jurkat and 9,315 of 16,517 (56.4%) in RPE1. An extra call means the model's cells passed the significance test for that gene and knockdown, while the measured cells did not.

In the reverse swap, we kept the model's averages and used the measured cell distributions. Only 16% of the extra calls survived in Jurkat and 19% in RPE1. For our model, the distributions across synthetic cells contributed more to the extra calls than the predicted averages did. Illumina's submitted cells were unavailable for this test. [Per-target results](virtual-cell-challenge-2026/data/full1_call_drivers.json).

Arc also redrew synthetic cells from the same pooled expression prediction and saw the overall score move by as much as 0.004. Third and fourth place were 0.002 apart. The published results leave open how much cell generation contributed to the winning margin. [\[1\]](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)

## The top models missed most of what made each cell line respond differently

Across Arc's validation lines, the top ten entries' predicted responses had cosine similarities of 0.77–0.89 for the same knockdown. The measured responses had a similarity of 0.55. [\[1\]](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)

<figure><a href="virtual-cell-challenge-2026/figures/context_gap.png"><img src="virtual-cell-challenge-2026/figures/context_gap.png" alt="Arc's validation measurements show less agreement across lines than the top models predict." loading="lazy"></a><figcaption>Figure 2. Ranges across Arc's validation entries or comparisons. Arc estimated its replicate reference from independent samples of cells within a line. <a href="https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up">[1]</a></figcaption></figure>
## A better perturbation score would give cell-line differences their own grade

Suppose a downstream gene starts at 100 in both lines. After the same knockdown, it falls to 50 in line A and stays at 100 in line B. A model predicts 75 in both.

| Quantity                         | Measured              | Predicted           |
|----------------------------------|-----------------------|---------------------|
| Change in line A                 | −50%                  | −25%                |
| Change in line B                 | 0%                    | −25%                |
| Average change                   | −25%                  | −25%                |
| Difference in change (A minus B) | −50 percentage points | 0 percentage points |

The model gets the average right. On the difference between lines, it misses by 50 percentage points and scores zero, the baseline for predicting no difference. A prediction of −50 points scores one on that contrast. The scorer also grades the two lines individually, so getting the difference right gives no guarantee that either effect size is right.

We ran the scorer on two saved model variants using public Jurkat and RPE1 screens. Across 378 targets and 6,443 genes, the variants reduced shared-response RMSE from 0.180 with raw K562 transfer to 0.169 and 0.171. Predicting zero gave 0.139. On the part of the line difference that varied by knockdown, both variants increased squared error by about 10% over copying K562 into both lines. Both reduced that error on the same four targets. Both variants were partly trained on these screens. We couldn't run the same test on the winners because their predictions aren't public.

<figure><a href="virtual-cell-challenge-2026/figures/full1_context_transfer.png"><img src="virtual-cell-challenge-2026/figures/full1_context_transfer.png" alt="Both saved models reduce shared-response error relative to K562 and increase context-specific error. Both improve on 4 of 378 targets." loading="lazy"></a><figcaption>Figure 3. Saved predictions compared with transferring the same K562 effect into both lines. Intervals come from resampling targets within the two screens.</figcaption></figure>
Mejia and colleagues show how ordinary squared error can favor mean predictions when effects are sparse. Palla points out that the reference changes what a score means. Connell asks whether the prediction helps choose an experiment. Turbine gives a concrete case: finding knockdowns whose effects are larger in one context than another. For that test, one experimental repeat can identify candidate responses and another can check whether they reproduce. [\[3\]](https://blog.turbine.ai/p/virtual-cell-challenge-2026-the-hard)[\[4\]](https://proceedings.mlr.press/v306/mejia26a.html)[\[5\]](https://giovannipalla.substack.com/p/virtual-cell-perturbation-metrics)[\[6\]](https://behindbioml.substack.com/p/the-state-of-research-on-virtual)

## Next year’s winner should know which experiments to run

Give each team a budget of 12 measurements in a new cellular background. Test how well the team predicts which knockdowns act differently across two states, such as resting and activated cells. Hani Goodarzi calls for *causal data worlds*: datasets with shared controls and overlapping perturbations across contexts and readouts. The competition could test whether a model uses that overlap to choose measurements that improve its predictions. [\[9\]](https://www.nature.com/articles/s41592-026-03356-8)

Run the same 200 knockdowns in two states across four prequalified backgrounds from one lineage. Measure both states in each of three independent runs. At 150 retained cells per knockdown per run, the design comes to 720,000 perturbed cells before controls, the same count as the curated 2026 scoring panels. Independent runs have their own costs. A pilot can establish how many cells and runs are needed to detect a meaningful difference between states. [\[1\]](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)

Reserve part of the 200-knockdown panel for measurement requests and keep the rest hidden for scoring. Evaluate each model under three separate conditions: untreated cells only, the same 12 measured knockdowns for everyone, and 12 measured knockdowns the model chooses itself. Each request reveals the response in both states from an experiment the organizers have already run. Score all three conditions on the same hidden knockdowns.

For the final ranking, measure error in the difference between states and report each model’s gain over copying a measured response from another background. Compare the model’s choices with a fixed panel that covers diverse responses and with random choices. The useful outcome is how much prediction error 12 well-chosen experiments can remove.

## How we tracked the leaderboard and tested the new score

Our amplitude comparison uses validation entries v8.10 (I1IxTJ7U4SlCtjTmS2l7) and v8.14 (BiqgBH7dFZz7XQ85wnZW). The response multiplier changed from 2.0 to 0.8 with the same count-allocation template and seed. The early-evaluator demonstration is Arc's controlled `from_baseline` test on the older r2 validation bundles. Figure 1 uses the later r4 references. The competition's expression error uses log-normalized pooled counts, omits the targeted gene, and subtracts estimated sampling error before scaling. [\[7\]](https://github.com/ArcInstitute/cell-eval2/blob/main/docs/vcc2026_metrics/vcc2026-metrics.md)[\[8\]](https://github.com/ArcInstitute/cell-eval2/blob/main/CHANGELOG.md)

In the leaderboard archive, the fixed cohort includes the early leaders with complete follow-up. The 0.01 threshold describes a score change, without a significance test. See the [interval counts](virtual-cell-challenge-2026/data/intervals.csv), [cohort medians](virtual-cell-challenge-2026/data/cohort.csv), [source hashes](virtual-cell-challenge-2026/data/analysis.json) and [analysis code](virtual-cell-challenge-2026/reproduce/field_retrospective.py).

The worked example uses percentages. The retrospective analysis uses differences in log1p of mean per-cell counts per million against each line's controls. For the target-specific score, we subtract each gene's mean contrast across targets before comparing predictions and measurements. Skill is one minus the ratio of the model’s mean squared error to the mean squared error of predicting zero. See the [scores and input files](virtual-cell-challenge-2026/data/full1_context_transfer.json) and [per-target errors](virtual-cell-challenge-2026/data/full1_context_transfer_targets.csv).

For the distribution swap, we compared 128 treated cells per group with the same 384 measured controls in each line. We rescaled each gene's normalized counts to swap its mean while preserving its zeros and relative spread. We reran the rank test with the same correction for multiple testing in all four comparisons. These screens overlap with the model's training data. The test captures the effect of the cell distribution, including how often a gene registers zero reads.

## Sources

1.  [Arc Institute, 2026 winners and analysis](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up).
2.  [CellularAI, released numerical method](https://raw.githubusercontent.com/Illumina/CellularAI/main/docs/method.md).
3.  [Turbine, The hard part begins now](https://blog.turbine.ai/p/virtual-cell-challenge-2026-the-hard) and [selective-responder protocol](https://blog.turbine.ai/p/how-to-screen-for-good-biology-in).
4.  [Mejia et al., Needles in the Haystack (ICML 2026)](https://proceedings.mlr.press/v306/mejia26a.html).
5.  [Giovanni Palla, Virtual Cell Perturbation Metrics Reloaded (2025)](https://giovannipalla.substack.com/p/virtual-cell-perturbation-metrics).
6.  [Will Connell, The state of research on virtual cell modeling (2025)](https://behindbioml.substack.com/p/the-state-of-research-on-virtual).
7.  [Arc and NVIDIA, expression-error definition](https://github.com/ArcInstitute/cell-eval2/blob/main/docs/vcc2026_metrics/vcc2026-metrics.md).
8.  [cell-eval2 changelog, validation reproduction and correction cap (#348)](https://github.com/ArcInstitute/cell-eval2/blob/main/CHANGELOG.md).
9.  [Hani Goodarzi, Virtual cells need causal data worlds to explore (Nature Methods, 2026)](https://www.nature.com/articles/s41592-026-03356-8).
