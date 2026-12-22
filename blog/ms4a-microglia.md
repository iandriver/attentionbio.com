---
layout: post
title: "A bigger GWAS changed the answer at MS4A, and it points to splicing"
summary: "In microglia the MS4A expression signal and the Alzheimer's signal looked like different variants. In a 2026 analysis with a larger GWAS and other microglial datasets they line up, and the closest match is splicing."
description: "Colocalization at the MS4A Alzheimer's locus in microglia, and how the answer changed when a larger 2026 GWAS replaced the 2022 one."
deck: Two colocalizations at the same locus gave opposite answers. Both the Alzheimer's study and the microglial datasets differ between them, so neither change alone is the explanation.
date: 2026-12-22
read_time: about 9 minutes
image: /blog/ms4a-microglia/figures/ms4a_coloc.png
draft: true
permalink: /blog/ms4a-microglia.html
---

Human genetics is one of the better guides to which drug targets will work, and for Alzheimer's disease it keeps pointing at microglia, the brain's resident immune cells. The MS4A genes are one of those pointers, and a company is already developing an antibody against them. Which cell the MS4A risk variant acts in, and by which route, decides what that drug has to do.

## MS4A genes hold back TREM2, a microglial receptor that protects against Alzheimer's

TREM2 is a receptor on the surface of microglia. It switches on their activation, survival and engulfment of debris, the work that keeps amyloid plaques and dying cells in check. [[1]](https://doi.org/10.1126/scitranslmed.aau2291) In 2013, two groups found that a rare change in TREM2, R47H, roughly triples the risk of Alzheimer's (odds ratio 2.9). [[2]](https://doi.org/10.1056/NEJMoa1211103)[[3]](https://doi.org/10.1056/NEJMoa1211851) Since then, raising TREM2 activity has been a drug strategy in its own right.

The MS4A genes sit in a cluster on chromosome 11 and make proteins that span the cell membrane. Common variants in the cluster change Alzheimer's risk, but for years nobody knew how. In 2019, Deming and colleagues found that the same variant, rs1582763, also sets the level of soluble TREM2 in spinal fluid. Its protective allele raises soluble TREM2, lowers Alzheimer's risk and delays the age of onset. [[1]](https://doi.org/10.1126/scitranslmed.aau2291) Rosner and colleagues have since shown that MS4A4A and MS4A6A act as brakes on TREM2. Removing MS4A4A or degrading it with antibodies raised TREM2 in human cells, monkeys and mice. [[4]](https://doi.org/10.1016/j.neuron.2025.11.022) Lowering MS4A could therefore be a way to raise TREM2 activity in microglia.

<figure><a href="ms4a-microglia/figures/ms4a_mechanism.svg"><img src="ms4a-microglia/figures/ms4a_mechanism.svg" alt="Flow diagram from the protective allele through lower MS4A activity and freed TREM2 to lower Alzheimer's risk" loading="lazy"></a><figcaption>Figure 1. The route from the MS4A risk variant to Alzheimer's risk, as the genetics and the cell biology describe it. The note under the second step is the subject of this post. <a href="https://doi.org/10.1126/scitranslmed.aau2291">[1]</a><a href="https://doi.org/10.1016/j.neuron.2025.11.022">[4]</a></figcaption></figure>

That leaves one question to answer before anyone designs the drug: in microglia, does rs1582763 change how much MS4A the cell makes, or which version of the RNA it makes? A drug that lowers total MS4A and a drug that shifts the isoform balance are different molecules. Four datasets answered, and the answer depended on which Alzheimer's study they were compared against.

## In blood monocytes, the Alzheimer's variant raises MS4A6A expression

BLUEPRINT, a European project, measured gene activity in immune cells from about 200 blood donors. In its monocytes, the MS4A6A expression signal and the Alzheimer's signal share a variant with probability 0.987, and the risk allele raises MS4A6A. [[5]](https://doi.org/10.1016/j.cell.2016.10.026) The expression signal there is an eQTL (expression quantitative trait locus), a variant that changes how much of a gene a cell makes, here at p = 8.3 × 10⁻¹⁴. Colocalization is the test that asks whether two signals come from the same variant. Monocytes are related to microglia, but a drug for a brain disease has to act in the brain cell.

## MiGA's 45 to 63 donors per region could detect only effects above 0.5 SD

The Microglia Genomic Atlas (MiGA) is the main public collection of microglia isolated from human brain at autopsy, 255 samples from 100 people. [[6]](https://doi.org/10.1038/s41588-021-00976-y) Across its four brain regions, the best colocalization at MS4A was 0.20. Neither MS4A4A nor MS4A6A passed as an eQTL gene in any region (best q value 0.67 to 0.84).

A null eQTL means either no effect or too little power to see one, and the smallest effect the study could detect tells you which.

<figure><a href="ms4a-microglia/figures/ms4a_power.png"><img src="ms4a-microglia/figures/ms4a_power.png" alt="Smallest detectable effect versus number of donors" loading="lazy"></a><figcaption>Figure 2. The smallest allele effect an eQTL study can detect with 80% power, for a variant at allele frequency 0.36, as at the MS4A lead variant. Effects are in standard deviations of expression per copy of the allele. MiGA has 45 to 63 donors per region (gray); SingleBrain has 983 (dashed line). The purple band spans the MS4A effects MiGA measured.</figcaption></figure>

Each MiGA region has 45 to 63 donors, and the regions share donors, so the four regions are not independent replicates. At 55 donors, the smallest effect detectable at p < 0.05 is 0.56 standard deviations per allele. MiGA measured MS4A effects of 0.075 to 0.277, two to seven times smaller. Detecting a 0.075 effect at p < 0.05 would take about 3,000 donors.

So the MiGA null says nothing either way. In all four regions the protective allele lowered MS4A expression, but only one estimate reached nominal significance (p = 0.028), as expected for a small real effect measured in too few donors.

## SingleBrain's 983 donors found the eQTL, and said it was a different variant

SingleBrain pooled four cohorts that had sequenced RNA one brain-cell nucleus at a time, alongside each donor's genotype: 5.8 million nuclei from 983 people. Microglia make up a small fraction of brain cells, so only a pool this large yields enough of them to analyze on their own. [[7]](https://doi.org/10.1038/s41588-026-02541-x) At 983 donors the smallest detectable effect falls to 0.13, inside the range MiGA measured (Figure 2).

The eQTL was there: MS4A6A at p = 5.1 × 10⁻¹¹, MS4A4A at p = 1.5 × 10⁻²⁸. The power calculation had been right and MiGA simply could not see it.

But colocalization against the 2022 Alzheimer's GWAS, then the largest available, came back distinct, not shared: [[10]](https://doi.org/10.1038/s41588-022-01024-z) a probability of 0.999 or higher that the two signals come from two different variants, for both genes. A conditional analysis found one independent signal per trait, and the two lead variants are weakly linked (r² = 0.28), so this was not an artifact of one signal masking another. An uninformative null had become a well-powered mismatch.

## Against the 2026 GWAS the same locus colocalizes, and splicing leads

Then the Alzheimer's side of the comparison changed. Uffelmann and colleagues published a GWAS with 109,479 cases, roughly five times the effective sample size of the 2022 study, and 127 loci against 75. [[8]](https://doi.org/10.1038/s41586-026-11206-y) Their own colocalization panel runs the same test against brain QTL datasets, counting a gene as high confidence at a probability of 0.8 or more.

At MS4A, the microglial signals in their panel colocalize. These are not the SingleBrain eQTLs: the panel draws on other microglial datasets, and on splicing as well as expression.

<figure><a href="ms4a-microglia/figures/ms4a_coloc.png"><img src="ms4a-microglia/figures/ms4a_coloc.png" alt="Bar chart of colocalization probabilities. The monocyte eQTL scores 0.987 against the 2022 GWAS and the two microglial eQTLs below 0.001, while against the 2026 GWAS five microglial signals score 0.83 to 0.97, the top three of them splicing." loading="lazy"></a><figcaption>Figure 3. The probability that a microglial QTL and the Alzheimer's signal share one variant. The top three rows are my own colocalizations against the 2022 GWAS; the rest are read from the 2026 paper's Supplementary Data 9, which uses the 0.8 threshold shown. The two blocks differ on both sides, the Alzheimer's study and the microglial datasets, so they are not a controlled comparison. The two bars marked "< 0.001" are the SingleBrain eQTLs that scored 0.999 for two <em>different</em> variants.</figcaption></figure>

The three strongest matches are splicing QTLs: a variant that changes which version of the MS4A6A RNA gets made rather than how much of it. Splicing is how a cell cuts and joins an RNA into one of several versions of the same gene, and a change in splicing need not change the total. Two splice events in microglia from de Paiva Lopes and colleagues score 0.965 and 0.903, and an alternative 5′ end in the long-read isoMiGA atlas scores 0.835. [[9]](https://doi.org/10.1038/s41588-025-02099-0) Expression QTLs colocalize too, at 0.884 and 0.832 in two other microglial datasets, and their direction is positive: more MS4A6A goes with more risk. Read forward, that predicts that lowering MS4A6A would be protective. It is a prediction from genetics, not a demonstration that the drug works that way.

"Expression in microglia does not explain the risk" was therefore a property of one comparison, not of the locus.

## A colocalization is a claim about two studies, not about a locus

Both results are correct as computed. Colocalization asks whether two association signals are best explained by one shared variant, and it needs the signals on both sides to be resolved well enough to tell variants apart. SingleBrain fixed the power problem on the QTL side. The 2022 GWAS was still the limit on the disease side, and at this locus that was enough to return a confident "different variants".

Two things differ between the comparisons, though, and the honest version says so: the Alzheimer's study is larger, and the microglial datasets are not the same ones. Running the SingleBrain eQTLs against the 2026 GWAS would isolate the effect of the GWAS. Nobody has published that, so how much of the reversal the larger GWAS accounts for is open.

The trap is that this does not look like a null. A null announces itself as uninformative. "Probability 0.999 that these are different variants" reads as an answer, and I took it as one until the GWAS grew.

The practical rule I now follow: when either study in a colocalization is replaced by a larger one, rerun the colocalization rather than carrying the old verdict forward. The same applies to the direction of the effect, which is read off the same fits.

## Which way to push MS4A is still unsettled

The genetics now says lowering MS4A6A is protective. The cell biology does not agree with itself, and the drug depends on which side is right.

Rosner and colleagues report that knocking down or degrading MS4A4A raises TREM2. [[4]](https://doi.org/10.1016/j.neuron.2025.11.022) Deming and colleagues reported the opposite for the same gene: silencing MS4A4A reduced soluble TREM2 and overexpressing it raised soluble TREM2, with MS4A4A and TREM2 sitting together on lipid rafts. [[1]](https://doi.org/10.1126/scitranslmed.aau2291) Those are the same manipulation in similar cells with opposite results, and the human genetics does not settle it: the genetics fixes the direction soluble TREM2 should move, not the direction MS4A should be pushed to get there.

Most of the Rosner authors are at Alector, which holds antibody patents on both genes and whose stated approach is an antibody that degrades MS4A4A, so the result supports the asset the company has. Deming is an academic consortium. Neither fact tells you which paper is right, and both belong next to the results.

One measurement is unavailable: there is no public study of a genetic effect on MS4A6A protein, and the gene is absent from the proteomics panel the plasma work used. Testing whether the risk allele changes the protein, and which isoform, needs a bench experiment.

## Three things I would carry to the next locus

Compute the smallest detectable effect before reading a null QTL. At p < 0.05 and 80% power it is (1.96 + 0.84) / √(n × 2f(1 − f)), where n is the number of donors and f the allele frequency. If the effects you care about fall below that value, the null carries no information.

Count donors, not samples. MiGA's 255 samples come from 100 people across several brain regions.

Re-run a colocalization when either side gets bigger, changing one side at a time. A confident "different variants" is as dependent on power as a null is, and it does not announce itself. Where both the disease study and the QTL panel change at once, the result is a new answer, not an explanation of the old one.

## Sources

1. [Deming et al., The MS4A gene cluster is a key modulator of soluble TREM2 and Alzheimer's disease risk, Science Translational Medicine 2019](https://doi.org/10.1126/scitranslmed.aau2291)
2. [Jonsson et al., Variant of TREM2 associated with the risk of Alzheimer's disease, New England Journal of Medicine 2013](https://doi.org/10.1056/NEJMoa1211103)
3. [Guerreiro et al., TREM2 variants in Alzheimer's disease, New England Journal of Medicine 2013](https://doi.org/10.1056/NEJMoa1211851)
4. [Rosner et al., MS4A4A and MS4A6A cooperate to negatively regulate TREM2 and microglia states, Neuron 2026](https://doi.org/10.1016/j.neuron.2025.11.022)
5. [Chen et al., Genetic drivers of epigenetic and transcriptional variation in human immune cells (BLUEPRINT), Cell 2016](https://doi.org/10.1016/j.cell.2016.10.026)
6. [Lopes et al., Genetic analysis of the human microglial transcriptome (MiGA), Nature Genetics 2022](https://doi.org/10.1038/s41588-021-00976-y)
7. [Jang et al., A meta-analysis of single-nucleus expression quantitative trait loci linking genetic risk to brain disorders (SingleBrain), Nature Genetics 58:737-747, 2026](https://doi.org/10.1038/s41588-026-02541-x)
8. [Uffelmann et al., Alzheimer's disease genetics converges on microglial and neuronal dysregulation, Nature 2026](https://doi.org/10.1038/s41586-026-11206-y)
9. [Humphrey et al., Long-read RNA sequencing atlas of human microglia isoforms elucidates disease-associated genetic regulation of splicing (isoMiGA), Nature Genetics 57:604-615, 2025](https://doi.org/10.1038/s41588-025-02099-0)
10. [Bellenguez et al., New insights into the genetic etiology of Alzheimer's disease and related dementias, Nature Genetics 54:412-436, 2022](https://doi.org/10.1038/s41588-022-01024-z)
