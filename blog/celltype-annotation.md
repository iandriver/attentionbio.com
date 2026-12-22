---
layout: post
title: "Choosing a cell-type annotator: accuracy ties, cost doesn't"
summary: Eleven annotation methods run on a laptop. On broad labels the best five land within 1.6 points on accuracy and twenty-fold apart on run time. At 151 brain clusters the order changes.
description: Eleven single-cell annotation methods compared on the same splits and timed on a laptop, with the accuracy, the job times and advice on which to choose.
deck: On broad labels, the five best methods land within 1.6 points of each other and take from 2 to 46 seconds. Fine labels change the order.
date: 2026-12-22
read_time: about 5 minutes
image: /blog/celltype-annotation/figures/accuracy_vs_time.png
permalink: /blog/celltype-annotation.html
---

I ran eleven reference-based annotation methods on the same splits of human single-cell data, on a laptop, and timed every job. One of them, actinn-jax, is mine. Across five splits the top five methods landed within 1.6 points of accuracy of each other. Their median job times ranged from 2.2 seconds to 46. Label resolution, the quality of the reference and the compute a job allows separated them more than average accuracy did.

<figure><a href="celltype-annotation/figures/accuracy_vs_time.png"><img src="celltype-annotation/figures/accuracy_vs_time.png" alt="Two scatter plots of accuracy against job time for eleven methods. On five splits with broad labels, five methods sit between 0.823 and 0.839 accuracy while their times run from 2 to 46 seconds. On 151 brain clusters SingleR leads at 0.845 and actinn-jax falls to 0.741." loading="lazy"></a><figcaption>Figure 1. Each point is one method. Left: mean accuracy over five splits (blood cells, lung, liver within and across studies, blood and gut). Right: one split of the Allen brain taxonomy at 151 clusters. Filled circles mark the same five methods in both panels, the leaders on the left. Time is the median for fitting plus predicting on an Apple Silicon laptop, on a log scale.</figcaption></figure>

## Accuracy barely separates the leaders

A tuned linear pipeline averaged 0.839, scANVI 0.836, scArches and actinn-jax 0.831, and CellTypist 0.823. Some of these methods start from random weights. On the small blood split, scArches moved by 2.4 points between repeat runs on identical cells, which is more than the whole gap between first and fifth. I wouldn't choose a method on those differences.

Cost separates them. The median complete job took 2.2 seconds for the linear pipeline, 9 for actinn-jax, 33 for CellTypist, 39 for scArches and 46 for scANVI. ProtoCloud took 88 seconds and finished below the leaders at 0.790. Many labs have only a laptop with no CUDA GPU, and there a factor of twenty decides what you can run every day.

I left a sixth split, lung across two atlases, out of the average. The two atlases name their cells differently: one says "macrophage" where the other says "lung macrophage". Exact matching marks that wrong, so every method scored between 0.33 and 0.37 for reasons that have little to do with annotation. Scored by the Cell Ontology, which gives credit for a call in the right lineage, the same split runs from 0.67 to 0.79.

## Fine taxonomies change the order

On the Allen brain taxonomy at 151 clusters, SingleR led at 0.845, up from eighth on the broad splits. My own method fell to 0.741, tenth of eleven. Training it eight times longer raised it by less than a point.

SingleR compares each cell with the expression profile of each reference type. Cluster labels are themselves made by grouping cells with similar expression, which may favor a method that works that way. I haven't isolated the cause.

scArches can do better than its point in the figure. In the eleven-method panel it used its built-in classifier and reached 0.828. In a separate comparison it labeled each cell from its nearest reference neighbors and reached 0.860, against 0.816 for the linear pipeline and 0.741 for actinn-jax on the same cells. That run took 563 seconds, against 6.3 and 20.4. It used a different sample of cells from the SingleR run, so 0.860 and 0.845 aren't a head-to-head result.

## Fit once, predict cheaply

Most benchmarks add up fitting and prediction. For a lab that labels new samples against the same reference every week, the fitting happens once. A saved actinn-jax reference labeled 524,699 cells in 31 seconds on the same laptop. scANVI and scArches, as I ran them, adapt the model to each new query, so they pay a training cost for every sample.

## The reference mattered more than the choice among leaders

Building a focused liver reference raised agreement with the Cell Ontology from 0.580 to 0.858 on a liver study kept out of the reference. Because that measure credits the right lineage, 0.858 doesn't mean the exact subtype was right that often. For scale, the top five methods sit within 0.6 points of each other on that same measure, averaged over the four broad-label splits that have ontology IDs.

Two other ideas helped less than I expected. Combining annotators by agreement flagged the cells most likely to be right, but the consensus labels were no better than the best single annotator's. And the share of cells a method calls "unknown" says nothing on its own about whether its other labels are right.

## Checked against an outside benchmark

To guard against grading my own work, I ran actinn-jax through Open Problems' label-projection workflow, on their datasets, splits and metrics, and scored it against their published v2.0.0 leaderboard. It placed third of seventeen on accuracy and first among the methods that completed all six datasets. When I later ran a subset of methods side by side on one machine, their simple neural network, `mlp`, came out slightly ahead, 0.843 to 0.836, at about twice the run time.

## Which one I'd choose

Decide the label resolution first. For broad classes, use a fast classifier with a saved reference and spend the effort on the reference itself. For fine taxonomies, start with SingleR, which took about a minute here, and try scArches with neighbor-based labels if you can spare ten. In either case, report fitting and prediction separately, and judge an "unknown" rate only alongside accuracy on the cells that did get labels.

The code, configurations and result tables are public: [actinn-jax](https://github.com/iandriver/actinn-jax) and [actinn-jax-benchmark](https://github.com/iandriver/actinn-jax-benchmark).

**Limits.** SVM, kNN and CellTypist ran with default settings and the linear pipeline follows a published recipe, so the methods did not get equal tuning. The fine-label result comes from one brain split. Repeats reused the same cells, so they don't show how scores would vary across donors or studies. Times are for Apple Silicon CPU and MPS (Apple's GPU backend). Methods built for CUDA GPUs would run faster on the hardware their authors assume.
