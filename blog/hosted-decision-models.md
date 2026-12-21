---
layout: post
title: "Testing hosted decision models on biology questions"
summary: We put 2,404 biology questions to fifteen hosted decision models and two larger chat models. Here is where they agree with the labels, where they fail together, and the checks that made their answers more reliable.
description: Fifteen hosted decision models and two larger chat models on 2,404 labeled biology questions, and the checks that made them more reliable.
deck: The best decision models matched a larger chat model on short closed questions at a small fraction of the cost. They also shared the same blind spots, and a program was more useful than a second model at covering them.
date: 2026-12-20
read_time: about 8 minutes
permalink: /blog/hosted-decision-models.html
---

A decision model answers a typed question, yes or no or one option from a list, and returns a probability for every answer instead of generated text. Several providers now host these models for a fraction of a cent per question. We wanted to know which biology questions they can already answer before anyone trains one for biology, and whether they are reliable enough to check an agent's work.

## The questions

We built 2,404 questions in seven families. Every label came from a source other than a model.

| family | the decision | source of the label | questions |
|---|---|---|---|
| evidence | Does this text support, contradict or not address this claim? | SciFact, PubMedQA, HealthVer annotators | 502 |
| context | Was this study done in humans, mice, rats or knockout mice? | MeSH terms assigned by NLM indexers | 320 |
| prior | What does perturbing this gene or drug target do? | essential-gene screens, ChEMBL, TRRUST | 440 |
| validity | Is this analysis valid for this design? | computed from generated sample sheets | 260 |
| numeric | Is this stated mean, median or fold change right? | computed | 162 |
| same | Are these two names one gene? Which paper bears on this claim? | NCBI Gene synonyms, SciFact | 360 |
| holdup | Was this trial stopped early? Was this paper later retracted? | ClinicalTrials.gov, PubMed | 360 |

Three probes sit inside these families. Some numeric questions state a wrong number that a person would plausibly reach, such as the sum in place of the mean. In a quarter of the routing questions the right paper is missing, so the right answer is "none of these". Every multiple-choice question was asked a second time with the options reversed.

## Fifteen models, one run each

We asked each model every question once with nothing tuned between runs. A full pass cost between nothing (a free tier) and about $0.11 per model.

| model | correct | calibration error | wrong answers given 0.8 or more |
|---|---|---|---|
| always the most common label | 45% | - | - |
| Gemini Decision 2 | 82.6% | 0.05 | 183 of 418 |
| Liquid d1.3-ultra | 80.3% | 0.02 | - |
| Liquid d1-ultra | 79.7% | 0.03 | 115 of 488 |
| Gemini Decision 1 | 79% | 0.05 | 143 of 497 |
| Baseten Mammoth-1 | 79% | 0.06 | 201 of 510 |
| Baseten Bison-1 | 78.2% | 0.05 | - |
| Perplexity pplx-decider v1.3 | 78% | 0.10 | 277 of 532 |
| Typesafe Jev 1.16 | 77.3% | 0.11 | - |
| Nace Drex Max v2 | 76.5% | 0.08 | - |
| OpenAI GPT-6 Luna Decisions | 73.9% | 0.14 | - |
| NVIDIA Nemotron 3.5 Decision 8B | 73.1% | 0.15 | - |

The table shows the leading models and a spread of the rest. Calibration error measures how far stated confidence sits from the observed hit rate, where 0 is perfect.

Gemini Decision 2 led by 2.9 points over d1-ultra (95% interval 1.5 to 4.3). It was ahead on context, prior, validity, gene names and holdup, level on arithmetic and behind on evidence by about five points. It was also more often confident when wrong: 44% of its wrong answers came with confidence of 0.8 or more, against 24% for d1-ultra. The newer d1.3-ultra scored the same as d1-ultra and had the lowest calibration error of any model we tested.

An outside ranking did not predict this order. The "decision index" shown in OpenRouter's listing ranked Drex Max v2 above both d1-ultra and Mammoth-1, and here it scored below both.

## Where every model struggled

Four families were well served: context, prior knowledge of a perturbation, design validity on templates, and one-step arithmetic (up to 99% correct). Three were not.

- **Evidence written in another style.** Every large model scored about 90% on SciFact. On HealthVer, which pairs lay health claims with sentences from papers, scores ranged from 49% to 67%. When the right PubMedQA answer was "the findings do not settle it", the large models found it in 2 to 8 of 40 cases.
- **Gene names.** No model in the first round was right on more than 64% of questions asking whether two names refer to one gene, where a coin gets 50%. Gemini Decision 2 reached 73%. A synonym table answers this question exactly.
- **Outcomes that cannot be read from the text.** No model predicted early termination or retraction much above 60% from a registration or an abstract. Most answered "no" to more than nine in ten of these questions and were more confident than they were right.
- **Design structure that needs working out.** When a comparison could be estimated only through a third condition shared by both batches, the three most accurate models found it at most once in 20. They looked for a batch holding both conditions and stopped there.

Their mistakes were mostly the same mistake. On the 275 questions the four large first-round models all got wrong, they gave the same wrong answer on 262. Averaging models, or routing each family to its best model, did not beat the single best model on held-out questions, even though at least one model was right on 90% of all questions.

## Smaller than a chat model, and as accurate on these questions

We asked Claude Sonnet 5.5 a random fifth of the questions (491) at its lowest reasoning setting. It scored the same as d1-ultra (78.0% against 78.6%) at 143 times the cost per question. Gemini Decision 2 was 3.9 points above Sonnet on the same questions (95% interval 0.6 to 7.1). Higher reasoning did not raise Sonnet's score on 100 questions, and Claude Opus 5.5 at high reasoning matched d1-ultra on 91 questions.

The practical split is to let the decision model answer when it is confident and send the rest on. With Gemini Decision 2 answering first at a threshold of 0.9, it kept 64% of questions and was right on 92% of those. Sending only the remainder to Sonnet gave 80.9% correct for 52% less spend than sending everything to Sonnet, which gave 78.0%.

These are short closed questions, the format a decision model is built for. None of this bears on work that requires writing, tools or several steps.

## What made the answers more reliable

We tried three ways to do better than the best single model.

**A small trained model lost.** A 150M-parameter biomedical encoder trained on 15,243 questions from the same sources scored 65% on the questions it was asked, against 76% to 79% for the hosted models. It learned each source's habits rather than how to read a claim against evidence. With one source held out of training, it scored about what a constant answer scores.

**A per-source offset helped.** Fitting one number per answer and one temperature for each kind of question, from about 50 to 160 labeled examples, raised every hosted model by 3 to 4 points and brought calibration error down to 0.01 to 0.02. The gains came where models shared a default, such as HealthVer, where scores rose by 7 to 21 points.

**Checks did the most.** A check is a small program that answers what a computation or a table can answer: whether a comparison is estimable from a sample sheet, whether a stated number is right, whether two names are one gene, or the direction of an effect through a chain of signed links. When it cannot read the input, it says nothing and the model decides. Checks plus offsets raised the four leading models from 78% to 80% overall to 85% to 86%. On a separate set of design and aggregation questions written and labeled by another builder, checks took the design questions from 52% to 85% correct to 100% for all three models tested.

Real inputs are prose, so a chat model has to turn a claim into something a check can run. We had a small chat model write the arithmetic behind a claimed number as an expression, which a program then evaluates. That step brings in its own failure. The extractor sometimes copied the candidate's wrong method, and the program then confirmed the wrong number. Two safeguards caught it in our runs: the decision model's objection still counted after the program agreed, and the computation was asked a second time without showing the candidate answer.

## Inside an agent's loop

We then placed the gate where it would be used, checking answers an agent proposed while analyzing made-up data in a sealed container. Each task with a trap was also started from a wrong draft written in advance, so the gate always had a known error to meet.

Across 11 tasks and 33 starts with two agents, the gate sent back every wrong draft except one kind, described below, and never sent back a right proposal. Without a gate, every wrong draft became the final answer. The check also changed the advice sent back. "A recomputation gives 4; the candidate states 2.0" let the agent repair its answer in one call, where a generic objection sometimes took two.

One kind of error has nothing to compute. A draft that called a design "not estimable, because no batch holds both conditions" passed d1-ultra with 0.98 support; the model supported whichever answer was stated. Gemini Decision 2 sent that draft back. Behind the program's checks, it passed no wrong claim and sent back no right one in any of our control sets.

A gated proposal cost about $0.0001 to $0.0004 and under three seconds. The agent's own work on a task cost about $0.007.

## Limits

- One run of each model. Hosted models are not deterministic, and a single source carries about 6 to 8 points of uncertainty either way.
- The models may have seen SciFact, PubMedQA, HealthVer, ChEMBL and TRRUST during training.
- The validity and numeric questions are generated from templates, and the checks' strong results on those were partly true by construction. The other builder's set is the test that was not.
- The agent tasks were small, made up, and written by the same people who wrote the checks. They show the gate working on known errors, not how often an agent errs in real work.
- We chose the comparison between Gemini Decision 2 and Sonnet after Gemini Decision 2 came out best, so part of its margin reflects that choice.

The working rule we take from this: use a large hosted decision model, calibrate it per kind of question from about a hundred labeled examples, and hand anything that can be looked up or computed to a table or a program.
