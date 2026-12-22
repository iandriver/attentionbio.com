---
layout: post
title: "Porting STAR to Rust with agents, and the question it leaves open"
summary: "We rewrote the STAR aligner in Rust with coding agents, because STAR itself was the test. Eight case studies in a new field report agree: the work is in the checking."
description: Notes on rustar-aligner, a Rust port of the STAR RNA-seq aligner built with AI coding agents, and on the multi-institution field report it appears in.
deck: The port worked because STAR was there to check it against. The harder question is what happens on the problems where nothing is.
date: 2026-12-22
read_time: about 6 minutes
image: /blog/rustar-star-rust/figures/rustar_bench.png
draft: true
permalink: /blog/rustar-star-rust.html
---

I wanted to run a lot of single-cell data on my laptop. That is how we ended up building [rustar-aligner](https://github.com/iandriver/rustar-aligner), a Rust port of [STAR](https://github.com/alexdobin/STAR), Alexander Dobin's RNA-seq aligner, with coding agents doing most of the typing. It is one of eight case studies in a [field report on agentic AI in scientific computing](https://doi.org/10.64898/2026.07.29.741496) written by twenty-one of us across academia, industry and the single-cell tool community.

The reason we picked this project is the same reason it worked. STAR already existed, so every line the agents wrote had an exact answer to be checked against.

## The reference is the whole trick

A port has a property that almost no research code has: you can run both versions on the same reads and diff the output. We used that as the specification. rustar-aligner takes STAR's genome index format and its `--camelCase` flags, and its default SAM output is byte-identical to STAR's. For single-cell runs, the `Solo.out/Gene/raw` count matrix is byte-identical to STARsolo's.

Where it isn't identical, we had to say why. On 10,000 yeast reads, 96.5% of single-end alignments matched STAR's position exactly. Tracing the rest showed that 299 of the 313 disagreements were genuine ties, where both tools find the same set of alignments and pick a different equal-scoring copy. Excluding those, 99.815% match. Paired-end is 99.883%, with no differences in mapping quality, proper-pair flags or NH tags.

Those ties are not a rounding error we waved away. STAR seeds one random generator per thread and walks it through the reads, so its choice among equal-scoring loci depends on how reads were split across threads. rustar aligns one read at a time in parallel, so we derive the seed from the read name instead. The same read gets the same answer whatever `--runThreadN` you pass. That is a deliberate divergence, and it lives with the others in [DIVERGENCE.md](https://github.com/iandriver/rustar-aligner/blob/main/DIVERGENCE.md): every place the two tools differ, with the reason. Anything not in that file is a bug.

## Index size, not aligner speed, is the lever

<figure><a href="rustar-star-rust/figures/rustar_bench.png"><img src="rustar-star-rust/figures/rustar_bench.png" alt="Bar charts of wall time and peak memory for STARsolo, rustar-aligner with and without a sparse index, and CellRanger on the same mouse dataset." loading="lazy"></a><figcaption>Figure 1. Single-cell quantification of a 5k mouse PBMC 10x dataset, all four runs on the same EC2 instance with 10 threads, inputs on local NVMe, page cache dropped between repeats, no BAM output. STARsolo is still faster in wall time. The sparse suffix array costs about 2% of that time and saves 31% of peak memory.</figcaption></figure>

STARsolo is faster here, at 87 seconds against our 121. A segment-tree rewrite of gene assignment has since cut ours to about 105 seconds, and I expect that gap to keep closing, but speed is not where this became useful.

Memory is. On a full human sample, the dense 32 GB index does not stay resident in 48 GB of RAM, so the run spends its time faulting pages rather than aligning: 9.5 hours and 558 million page faults for one production run. Switching to a sparse suffix array halves the index to 16 GB, which fits. On a 500,000-read subset of that sample, the sparse index ran in 54 seconds against 165 to 460 for the dense one, with 16 times fewer page faults and the same sensitivity, 77.6% against 77.0% uniquely mapped. That is roughly 3x when the dense index is resident and up to 8x when it is paging, and none of it comes from a faster aligner. It comes from the index fitting in the machine you have.

## The last mile is the work

The field report's eight case studies reach the same conclusion from different directions: the bottleneck is verification, not writing code. Humans were the final judge of completion in seven of eight. Agents' own reports of being done were not evidence of being done. The failures that got through looked fine and were subtly wrong: changed numerical defaults, memory and streaming problems, cases silently skipped. In one case study the validation harness itself was wrong, and a false alarm caused by downsampling led the agent to break correct GPU code. Edge cases showed up on real data, not on synthetic data.

That matches what the port cost us. Getting past 90% agreement with STAR meant tracing individual reads through both implementations. The repository now carries 578 tests, and the specification work, deciding what "correct" means for each flag, was the part that needed a person.

One thing this bought that I did not expect: reading STAR closely enough to match it turned up a wiring bug. `--soloUMIfiltering MultiGeneUMI_All` computes the documented result, zeroing every gene for a UMI seen in more than one, and then checks a different flag before using it, so the counts it computed are discarded and the run reports unfiltered counts. rustar does the documented thing instead, which is recorded as a divergence. You do not find that by reading the docs. You find it when something has to agree with it exactly.

## Where this leaves me

The best uses of agents in scientific computing right now are versions of one job: update this package, reuse this code for something else, make this faster. That sounds modest and isn't. The number of excellent packages written by graduate students and then left unmaintained is enormous, and being able to bring them back or make them usable again is a real gain for open science.

The negatives are just as clear. Who writes code when nearly no one writes code, and who reviews it? Maybe what we now call code becomes something like assembly, and we trust the compiler, which is now an agent, to handle it. As someone who likes writing, and who thinks a deep understanding of a problem only comes from tackling it, I am uneasy about that.

I am also having a good time. Most scientists like having ideas and testing them, and doing that faster is genuinely fun. For now I am using these tools on the problems I find useful, which is roughly what the field report concludes: the human work moves from writing the code to specifying the problem, designing the check and reading the result.

The open question is the one this project dodged. We had an exact reference to test against. Most research code does not.

The port was contributed to the [scverse](https://scverse.org) consortium with nf-core pipeline integration, so it does not depend on me to stay alive.
