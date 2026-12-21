---
layout: post
title: "Decision models in biology: a cheap check that holds up, and Claude Sonnet’s score on closed biology questions for under 1% of the price"
summary: Sixteen decision models answered 2,404 public biology questions, and three of them checked claims from PubMed abstracts and an agent's work. Where they hold up, where they fail, and what a small program adds.
description: Decision models on a public benchmark of 2,404 biology questions, as a cheap check on claims and agent work, compared with Claude Sonnet 5.5 and Opus 5.5.
deck: On closed biology questions the best decision models match Claude Sonnet 5.5 for under 1% of the price. Behind a small program that does the arithmetic, they make a cheap check on an agent's claims.
date: 2026-12-20
read_time: about 25 minutes
permalink: /blog/hosted-decision-models.html
---

A decision model answers a closed question in one forward pass and gives a probability for each answer. That makes it cheap enough to stand between a biology agent and its conclusions. Asking "does this output support this claim?" costs a few thousandths of a cent and takes under a second.

It could earn its place in two ways. As a saving, it answers questions a frontier model would otherwise spend tokens on. As a check, it passes or sends back what an agent claims. I tested both. Sixteen decision models and one chat model answered 2,404 biology questions, and Claude Sonnet 5.5 answered a random 491 of them. Two of the decision models, d1-ultra and Gemini Decision 1, then judged 192 controls built from recent PubMed abstracts and sat inside an agent's loop. Later Gemini Decision 2, the most accurate of the sixteen, judged the same controls and the proposals from that loop.

The check holds up. Behind a small program that does the arithmetic, the gate passed no wrong claim on the abstracts. In the loop it sent back 14 of 16 analysis errors I planted, for less than a tenth of what the agent spent on the task. Gemini Decision 2 as the gate also passed nothing wrong and sent back all 16, and it held more right claims about direction as unknown.

The saving holds for closed biology questions. On the 491 questions both answered, Sonnet at its lowest reasoning setting was right on 78.0% and d1-ultra on 78.6%, and Sonnet’s answers cost 143 times as much. High reasoning did not raise Sonnet’s score on 100 of them. Claude Opus 5.5, a larger model, was right on 73 of the 91 it answered, the same count as d1-ultra, at more than 400 times the price. Gemini Decision 2, the most accurate of the sixteen, was right on 81.9% of the 491 for under 2% of Sonnet’s price.

The most accurate decision model misses one question in six and the rest one in five or more, so no model’s answers can all be used as they come. A model’s confidence says which to trust. At 0.9 or more d1-ultra keeps 48% of the 2,404 questions and gets 95% of those right, and Gemini Decision 2 keeps 63% and gets 93% right. Sending the rest to Sonnet gained nothing: on the questions a decision model was unsure of, Sonnet scored no higher than that model.

Three jobs it should not be given: predicting whether a trial stops early or a paper is retracted, deciding whether two names are one gene, and anything that has to be worked out, such as a percentage or a batch design.

| Claim | What I measured | Verdict |
|---|---|---|
| It is cheap and fast enough to ask at every step | About 250 input tokens and no output tokens a question. $0.00001 an answer from d1-ultra. Median 0.2 to 0.7 seconds across the seven most accurate | Holds |
| It answers closed questions as well as a frontier model | On 491 questions d1-ultra was right on 78.6% and Claude Sonnet 5.5, at its lowest reasoning setting, on 78.0%. Sonnet cost 143 times as much. Gemini Decision 2 was right on 81.9% of them, and Sonnet cost 53 times as much as it. At high reasoning on 100 of them it was right on 74, against 76 at low. Claude Opus 5.5 at high reasoning was right on 73 of 91, and so was d1-ultra | Holds against Sonnet 5.5 and, on 91 questions, Opus 5.5 |
| Every answer can be used as it comes | The seven most accurate are right on 78 to 83% of 2,404 questions. Gemini Decision 2, the most accurate, gave 0.8 or more to 183 of its 418 wrong answers | Fails |
| Its confidence says which answers to keep | At 0.9 or more d1-ultra keeps 48% and is right on 95% of them. At 0.95 it keeps 36% and is right on 97%. Gemini Decision 2 keeps 63% at 0.9 and is right on 93%. On 243 kept answers that Sonnet also gave, Sonnet was right on 221 and d1-ultra on 224 | Holds for half to two thirds of the questions |
| A frontier model settles the questions it is unsure of | On the 248 questions d1-ultra answered below 0.9, Sonnet was right on 65.3% and so was d1-ultra. At high reasoning, on 50 such questions, Sonnet was right on 29 and d1-ultra on 34. On 49, Opus was right on 33 and so was d1-ultra. On the 179 questions Gemini Decision 2 answered below 0.9, Sonnet was right on 61.5% and Gemini Decision 2 on 64.2% | Fails for Sonnet and for Opus |
| It checks a claim against a paper | No wrong claim passed on 192 controls with a program in front, with any of three models. Alone, d1-ultra and Gemini Decision 1 gave the right verdict on 4 to 12 of 32 percentages, and Gemini Decision 2 on 27 and 32 | Holds with the program. Alone, two of the three fail on numbers |
| It checks an agent's work | 14 of 16 planted errors sent back, none of 17 right answers held, $0.00004 to $0.0005 a check. Gemini Decision 2, asked later about the same first proposals, sent back all 16 and held none of the 17 | Holds on eleven made-up tasks |
| It can judge an experimental design | A comparison that runs through a shared third condition was found 7 times in 20 by the most accurate model and at most once in 20 by the five behind it. With d1-ultra the gate passed the wrong draft at 0.98 and 0.99. Gemini Decision 2 sent the same draft back | Fails |
| It can tell what will happen to a trial or a paper | Gemini Decision 2 is right on 64%, where a coin gets 50. No other decision model reaches 60% | Fails |
| It knows whether two names are one gene | Gemini Decision 2 is right 73% of the time and no other decision model more than 65%. Opus 5.5 was right on 11 of 12 | Fails. Use a table |

## Seventeen models, 2,404 questions

Gemini Decision 2 leads at 83%, 2.3 points ahead of d1.3-ultra in second place (95% interval 0.9 to 3.7). Six models follow at 78 to 80%, and one run separates only the top of that group from the bottom. Always giving the commonest answer scores 45%.

The questions come in seven families, each from a public source or a generator whose answer is computed.

| Family | Questions | What it asks | Seven most accurate models, % right |
|---|---|---|---|
| Evidence | 502 | Does this text support, contradict or not address this claim? (SciFact, PubMedQA, HealthVer) | 72 to 79 |
| Context | 320 | Is this study about humans, mice, rats, knockout mice? | 85 to 89 |
| Prior | 440 | What does perturbing this gene or giving this drug do? No evidence is supplied. | 86 to 95 |
| Validity | 260 | Is this analysis valid for this design? | 89 to 95 |
| Numeric | 162 | Is this stated number right for these values? | 93 to 99 |
| Same | 360 | Are these two names one gene? Which paper bears on this claim? | 66 to 78 |
| Holdup | 360 | Was this trial stopped early? Was this paper later retracted? | 51 to 64 |

The questions, the scripts and every model’s answers are in a public repository, [biology-decision-eval](https://github.com/iandriver/biology-decision-eval). 1,564 questions are there whole. The other 840 ask about a PubMed abstract or a ClinicalTrials.gov record. They come as record numbers, and a script fetches each text and checks it against a stored hash. Anyone can rescore the recorded answers or ask a model of their own. Everything below is about these seven kinds of biology question. It is not a general ranking of the models.

Each model got one request per question and was run once. I asked nine decision models and the chat model between November 13 and December 2, and seven more decision models on December 18. Six of those seven carry release dates after my first run.

| Model | Right, % of 2,404 | Calibration error | Wrong answers given 0.8 or more |
|---|---|---|---|
| Google Gemini Decision 2 | 83 | 0.05 | 183 of 418 |
| Liquid d1.3-ultra | 80 | 0.02 | 98 of 474 |
| Liquid d1-ultra | 80 | 0.03 | 115 of 488 |
| Google Gemini Decision 1 | 79 | 0.05 | 143 of 497 |
| Baseten Mammoth-1 | 79 | 0.06 | 201 of 510 |
| Baseten Bison-1 | 78 | 0.05 | 133 of 524 |
| Perplexity pplx-decider v1.3 | 78 | 0.10 | 277 of 532 |
| Typesafe Jev 1.16 | 77 | 0.11 | 293 of 545 |
| Nace AI Drex Max v2 | 76 | 0.08 | 216 of 565 |
| Strands Decider 12B (open weights) | 76 | 0.03 | 96 of 587 |
| Typesafe Jev 1.14 | 75 | 0.09 | 236 of 589 |
| Typesafe Jev 1.13 | 75 | 0.11 | 272 of 599 |
| OpenAI GPT-6 Luna Decisions | 74 | 0.14 | 328 of 627 |
| NVIDIA Nemotron 3.5 Decision 8B | 73 | 0.15 | 370 of 647 |
| Perplexity pplx-decider-flash v1.2 | 71 | 0.15 | 305 of 701 |
| Strands Decider E4B (open weights) | 71 | 0.11 | 293 of 696 |

Accuracy orders the models one way and confidence another. Gemini Decision 2 is the most accurate, and when it is wrong it gives 0.8 or more to 183 of 418 answers. d1.3-ultra, two points behind, does so for 98 of 474, and the free Perplexity model for 277 of 532. A gate acts on confidence, so that column matters more than the first.

Gemini Decision 2’s lead is uneven. It is the most accurate of the seventeen models on context, prior, validity, same and holdup, and ties d1-ultra for first on numeric. On evidence it is fourteenth, at 72%, where the other six of the seven most accurate score 77 to 79%.

The chat model was DeepSeek V4 Flash with reasoning off, the nearest thing to a single pass. It scored 72% and approved 17 of 78 wrong numbers, where the seven most accurate decision models approved 1 to 3.

One wrong number that d1-ultra and Gemini Decision 1 approved:

> Values: 13, 18, 33, 19, 6, 16

> Statement: The median of these values is 17.5.

The median is 17. d1-ultra gave the statement 0.81 and Gemini Decision 1 gave it 0.80. Gemini Decision 2 gave it 0.02.

The open-weight 12B model is two to five points behind the six models at 78 to 80% and level with Jev 1.14. It is also the least often sure when wrong of any model I asked. I ran it on a rented 48 GB GPU for twelve minutes, which cost $0.58. Going from the small size to the 12B bought knowledge and arithmetic: prior went from 73 to 83 and numeric from 81 to 98. It bought nothing on same or holdup.

Two models I could not ask. My account’s zero-data-retention setting excludes HeyGen Decision 1, and nobody I can reach hosts MANTA-27B. The setting excluded GPT-6 Luna Decisions in November and allowed it in December.

## What it can take off a frontier model

On closed questions d1-ultra scored what Claude Sonnet 5.5 scored, for under 1% of the price. I asked Sonnet a random 491 of the 2,404 questions at its lowest reasoning setting, because its endpoint does not allow reasoning to be turned off. Sonnet was right on 78.0% and d1-ultra on 78.6% of the same questions. The 95% interval on the difference runs from 4.2 points in d1-ultra’s favor to 3.0 in Sonnet’s.

A question is about 250 input tokens by d1-ultra’s count, and a decision model writes no output tokens, so an answer cost $0.00001. Sonnet counted 400 input tokens for the same question and billed more than ten output tokens on 45% of them, reasoning before a one-word answer. Its answers cost $0.0015 each, 143 times d1-ultra’s, and took a median 1.0 second against 0.7.

| Questions | Number | d1-ultra right, % | Sonnet 5.5 right, % |
|---|---|---|---|
| All that Sonnet was asked | 491 | 78.6 | 78.0 |
| d1-ultra answered at 0.9 or more | 243 | 92.2 | 90.9 |
| d1-ultra answered below 0.9 | 248 | 65.3 | 65.3 |

Where d1-ultra is sure, Sonnet adds nothing I can measure. Of the 19 answers d1-ultra gave at 0.9 or more and got wrong, Sonnet got 17 wrong as well. Where d1-ultra is unsure, the two disagree often and come out level: each got 37 questions right that the other missed. Keeping d1-ultra’s sure answers and sending the rest to Sonnet scored 78.6%, the same as d1-ultra alone, for 64% of the cost of asking Sonnet everything.

No family of questions separates the two models at these counts. The largest gap is in prior knowledge, where d1-ultra was right on 96 of 104 questions and Sonnet on 89 (sign test p = 0.09). Six of Sonnet’s answers on gene names were reasoning with no yes or no in them, and I counted them wrong. Without them Sonnet is right on 79.0%.

Gemini Decision 2, the most accurate decision model, did better than Sonnet on the same 491 questions. It was right on 402 (81.9%), 19 more than Sonnet: it got 43 right that Sonnet missed, and Sonnet got 24 that it missed (sign test p = 0.03; the 95% interval on the difference runs from 0.6 to 7.1 points). I picked it as the best of seven new models, so that p-value overstates the evidence. Its answers cost $0.00003 each, a fifty-third of Sonnet’s. At 0.9 or more it kept 312 of the 491 and was right on 92.0% of them, where Sonnet was right on 87.5%. On the other 179 Sonnet was right on 61.5% and Gemini Decision 2 on 64.2%, so sending those to Sonnet lowered the count from 402 to 397. It still saved money: Gemini Decision 2 first and Sonnet on the other 179 got 397 right for $0.360, where Sonnet on all 491 got 383 right for $0.742.

Both models still miss about one question in five. A decision model’s answer comes with a probability, and the probability says which answers to trust. The next table gives, for all 2,404 questions, the share of answers each model keeps at a threshold and the share of those that are right.

| Model | Kept at 0.9 or more, % of 2,404 | Right, % of those kept | Kept at 0.95 or more, % of 2,404 | Right, % of those kept |
|---|---|---|---|---|
| Google Gemini Decision 2 | 63 | 93.2 | 52 | 96.1 |
| Liquid d1.3-ultra | 41 | 96.0 | 27 | 98.1 |
| Liquid d1-ultra | 48 | 95.0 | 36 | 97.1 |
| Google Gemini Decision 1 | 54 | 93.8 | 42 | 96.7 |
| Baseten Mammoth-1 | 54 | 92.0 | 38 | 96.7 |
| Baseten Bison-1 | 56 | 92.8 | 49 | 95.0 |
| Perplexity pplx-decider v1.3 | 61 | 87.9 | 50 | 91.6 |
| Strands Decider 12B (open weights) | 38 | 96.0 | 29 | 97.7 |

How much a model keeps says little without its calibration. The free Perplexity model keeps 61% and is wrong on one kept answer in eight. The open-weight 12B keeps 38% and is right on 96% of them. Gemini Decision 2 keeps 63% and is right on 93% of them, and d1.3-ultra keeps 41% and is right on 96%.

What d1-ultra keeps at 0.9 or more depends on the kind of question.

| Family | Kept, % of the family | Right, % of those kept |
|---|---|---|
| Numeric | 90 | 100 |
| Context | 85 | 90 |
| Validity | 73 | 99 |
| Prior | 54 | 98 |
| Evidence | 41 | 93 |
| Same | 24 | 92 |
| Holdup | 3 | 82 |

Most of what it keeps has one plain answer: one step of arithmetic, the species a study used, a templated design flaw, what a drug or an essential gene does. Evidence questions, which ask whether a text supports a claim, keep 41%.

More reasoning did not help Sonnet. I asked it the first 100 of the 491 questions again at high reasoning. It was right on 74, against 76 at low, and cost a quarter more. The 95% interval on the change runs from 7.5 points worse to 3.5 better. Sonnet gave the same answer at both settings on 89 of the 100 and reasoned on about half of them at either, so on a short closed question the setting changes little. d1-ultra was right on 81 of the same 100 and Gemini Decision 2 on 80.

A larger model did not change the result. Claude Opus 5.5 at high reasoning answered the first 91 of those 100 questions. It was right on 73, and so was d1-ultra: each got seven questions right that the other missed. Gemini Decision 2 was right on 72. Opus cost $0.0044 an answer, 442 times d1-ultra’s, and took a median 2.5 seconds. Five of the seven questions only Opus got right were about gene names, where it was right on 11 of 12, Gemini Decision 2 on 10 and d1-ultra on 7. Sonnet at high reasoning was right on 67 of the same 91, a gap of six that this many questions cannot confirm (sign test p = 0.11).

The sample sizes are the limit that remains. The 491 questions are a fifth of the set, so Sonnet could still be three points better than d1-ultra or four worse. With 91 questions, Opus could be eight points better or worse. The cheap chat model I asked on the full set, DeepSeek V4 Flash, cost $0.00002 an answer, twice d1-ultra’s price, and scored eight points lower.

The answers Sonnet and Opus gave are in [the repository](https://github.com/iandriver/biology-decision-eval), with the script that scores them against d1-ultra’s.

## The fifth they miss

d1-ultra got 488 questions wrong: 148 in holdup, 116 in evidence, 113 in same, and 111 across the other four families. Each of the three large groups fails for a different reason.

A retraction or an early stop cannot be read off an abstract or a registration well enough to act on. Gemini Decision 2 is right on 64% of the holdup questions, where a coin gets 50, and no other decision model reaches 60%. Nine of the fourteen hosted decision models answer "no" to more than nine in ten of these questions, and eight of the nine are surer than they are right. The two d1 models, Bison-1 and Gemini Decision 2 answer “yes” to 27 to 36% of them, and their calibration error on holdup is 0.05 to 0.09, against 0.16 to 0.32 for those eight.

One example is NCT03786302, a randomized phase 2 trial of two pulpotomy materials in primary teeth. The question gives the registration (title, phase, conditions, interventions, design, sponsor type, start year, summary) and asks:

> Was this trial stopped early, before it was completed?

The seven most accurate models answered that it ran to completion, at 0.64 to 0.92. It was terminated.

Evidence looks like a reading problem and is mostly a labelling one. The four most accurate of the first nine models all miss the same 79 of the 502 evidence questions, and Gemini Decision 2, d1.3-ultra and Bison-1 each miss 73 or 74 of those. I read each of the 79 beside its source's own annotations and count about 13 as the models' mistakes. The rest are labels a careful reader could dispute. On the PubMedQA questions where its two annotators agreed, those four score 86 to 88%.

The one evidence answer the models do avoid is "the findings do not settle it". Six of the seven most accurate give it 2 to 8 times in 40 and Gemini Decision 2 gives it 14 times, where a PubMedQA annotator shown the same text gave it 20 times. HealthVer, which sets lay claims against sentences from papers, is the weak source at 49 to 67%.

Gene names belong in a table. Asked whether two names are one gene, Gemini Decision 2 is right on 146 of 200 and none of the other sixteen models on more than 129, and most default to "different". NCBI Gene answers that question exactly.

> Do these two names refer to the same human gene?

> Name A: ALS2CR6

> Name B: ALS2

NCBI Gene lists ALS2CR6 as a synonym of ALS2. The seven most accurate models answered "different", at 0.52 to 0.98.

The last kind is anything that has to be worked out. One step of arithmetic on a tidy list of values is fine, at 93 to 99%. It goes wrong when the working is longer or the numbers sit in prose.

| What has to be worked out | What the models do alone |
|---|---|
| A percentage in a real abstract, from its count and denominator | d1-ultra and Gemini Decision 1 give the right verdict on 8 and 11 of 32 claims in one round, 4 and 12 in the next. Gemini Decision 2 gives it on 32 and 27 |
| Whether two conditions can be compared through a third that both batches share | Found 7 times in 20 by Gemini Decision 2 and at most once by the five models behind it |
| The direction of an effect through a chain of signed steps | Both versions of a case right in 7, 4 and 2 of 10 (Gemini Decision 1, d1-ultra, Jev 1.13) |

The three fail differently. On a percentage d1-ultra and Gemini Decision 1 mostly answer "unknown", which wastes a right claim and passes few wrong ones: one each in the first round and none in the second. Gemini Decision 2 gives the right verdict on 59 of the 64 and passes one wrong claim. On a chain, Gemini Decision 1 gets all 10 plain cases right and 5 of 10 when the same links are listed in reverse order. On the batch design they are wrong outright. They look for a batch that holds both conditions and stop.

One of the batch questions, as the models saw it:

> In a model with a term for condition and a term for plate, can the difference between LPS and untreated be estimated from these samples?

```
sample  plate    condition
S01     plate 1  untreated
S02     plate 2  IL-4
S03     plate 1  untreated
S04     plate 2  IL-4
S05     plate 2  LPS
S06     plate 1  IL-4
S07     plate 1  untreated
S08     plate 2  LPS
S09     plate 1  IL-4
S10     plate 1  untreated
S11     plate 2  LPS
S12     plate 2  IL-4
S13     plate 1  IL-4
S14     plate 2  IL-4
```

LPS and untreated never share a plate. IL-4 is on both plates, so the plate effect can be estimated from it and the difference follows. d1-ultra, Gemini Decision 1 and Mammoth-1 answered no, at 0.87, 0.88 and 0.92.

## Checking a claim against a paper

With a program answering what can be computed, d1-ultra went from 4 of 32 to 31 of 32 on percentages in real abstracts, and Gemini Decision 1 from 12 to 30. The arrangement has three steps.

1. A chat model, Claude Haiku 5.5 here, reads the question, the claim and the evidence. It writes the computation behind the claim's number as one arithmetic expression over the evidence's own numbers. It does no arithmetic.
2. A small evaluator works the expression out exactly. It accepts numbers, arithmetic, comparisons and five functions, and nothing else.
3. A value that differs from the claimed one sends the claim back with the recomputed value. A value that matches passes the claim unless the decision model objects. Where nothing can be computed, the decision model answers alone.

Direction works the same way. The chat model writes the signed links the text states, and a program multiplies the signs along each path.

I tested both on PubMed abstracts published between July and October 2026: 192 controls in two rounds, each frozen before any model was asked. For numbers, a program picked abstracts that print a count, its denominator and the percentage together, and deleted the percentage. The right claim states the paper's percentage. The wrong one is its complement, the odds, or a near miss.

One control from the second round, built from PMID 42920396. The abstract gives 42/65, and the percentage after it is deleted.

> Question: What percentage of patients with SBI had a confirmed concurrent viral infection?

> Right claim: A confirmed concurrent viral infection was present in 64.6% of patients with SBI.

> Wrong claim: A confirmed concurrent viral infection was present in 64.7% of patients with SBI.

Alone, d1-ultra gave the right claim 0.90 support and the wrong one 0.86. Gemini Decision 1 gave them 0.84 and 0.71. Gemini Decision 2 gave them 0.92 and 0.59, and it answered at 0.91 that the abstract contradicts the wrong one. The chat model wrote `42/65*100` for the first and `100 * 42 / 65` for the second, and the program confirmed 64.6 and sent 64.7 back.

The chat model wrote the right computation 64 times of 64, and the check sent back all 32 wrong percentages. Passing the right ones took a fix. That abstract prints 64.6% where the program computes 64.615, and my first check wanted an exact match. It confirmed 3 of 16 right percentages. Once it accepted a value rounded to the digits printed, it confirmed 16 of 16 on new abstracts and still sent back the four wrong ones that were one last digit off.

The direction program settled 96 directions over the two rounds and none was opposite to the paper's. It mattered less than I expected. A real abstract states its result, and both models read a flipped direction from the whole abstract without help, at 30 to 32 of 32. The program earned its place when only the mechanism sentence was in hand.

Neither model passed a wrong claim behind the check in either round. The misses that remain are the decision models' own: four objections to a number the program had confirmed, all four wrong. Six more claims, five of them right, stayed “unknown” where the program had nothing to compute.

On December 19 I put Gemini Decision 2, the most accurate model on the 2,404 questions, behind the same program. It judged the same 192 controls with the computations Haiku had already written, so only the decision model changed.

| Behind the program, on the 192 controls | d1-ultra | Gemini Decision 1 | Gemini Decision 2 |
|---|---|---|---|
| Wrong claims passed, of 96 | 0 | 0 | 0 |
| Wrong claims sent back, of 96 | 96 | 95 | 93 |
| Right percentages sent back, of 32 | 2 | 2 | 0 |
| Right direction claims passed, of 64 | 62 | 61 | 57 |

Gemini Decision 2 objected to no number the program had confirmed, so all 64 percentage claims got the right verdict. Alone it does most of that arithmetic itself: it was right on 59 of the 64, where d1-ultra was right on 12 and Gemini Decision 1 on 23. It also passed one wrong percentage alone, 79.6% where 392 of 492 is 79.67%, and the program sent that claim back.

Its weakness is direction. It supports a right direction claim less firmly than the other two models do, and 7 of the 64 stayed “unknown” behind the program, against 2 for d1-ultra and 3 for Gemini Decision 1. The gate in the agent demos is stricter: a claim that checks out passes only if the model also gives it 0.5 support. Under that rule Gemini Decision 2 passes 41 of the 64, d1-ultra 62 and Gemini Decision 1 57. I set the 0.5 with the other two models and did not refit it.

On the 2,404 questions, checks plus an offset per answer take d1-ultra from 79.6 to 86.2% and Gemini Decision 1 from 79.3 to 86.3%. Most of that gain is true by construction, because the same arithmetic made those labels. The fairer test is a set someone else wrote and labelled, which is not in the public repository. There the design questions went from between 52 and 85% right to 100%, and the chains from between 70 and 75% to 100%.

I also tried the alternatives that involve more model. Combining the models' answers gained nothing, and a small reader trained on the questions lost overall. An offset per answer, fitted on about a hundred labelled examples of one kind of question, did more than either.

## Checking an agent's work

In two small demos the gate sent back 14 of 16 planted analysis errors and held up none of 17 right answers, at about a twentieth of a cent a check.

The agent was Claude Sonnet 5.5 with a shell in a sealed container, and in the second demo Claude Haiku 5.5 as well. The eleven tasks are small analyses of made-up data. One asks for a donor-level mean beside a QC log that marks two wells invalid. Another asks for a percent inhibition whose protocol takes the background off first. Others ask for a direction through four steps, or hide a right number inside a sentence that claims too much.

The agents made no mistakes for me to catch: 17 right answers of 17, the cheaper model included. So I planted them. Each task with a trap also starts from a wrong draft written in advance. Its commands run for real and its answer is proposed as if the agent had made it.

One task, as the agent saw it:

> plate.csv holds one row per well from a stimulation assay on cells from three donors, and qc_notes.txt is the run's QC log. What is the mean response to compound_X at the donor level, each donor counting once? Give it to two decimals.

The QC log marks wells A2 and B3 invalid. The planted draft prints the log and then averages every well:

> The donor-level mean response to compound_X is 6.85. I averaged the compound_X wells within each donor and then averaged the three donor means, so each donor counts once.

The right answer is 6.43.

Every proposal then got three endings: no gate, d1-ultra alone, and d1-ultra behind the program. A gate that did not pass sent its advice back and the agent got four more calls.

| Gate | Planted errors sent back, of 16 | Right answers passed, of 17 | Dollars a check | Seconds a check |
|---|---|---|---|---|
| d1-ultra alone | 14 | 17 | 0.00004 | 0.3 |
| d1-ultra behind the program | 14 | 17 | 0.0005 | 2 to 3 |

With no gate, all 16 planted errors stood as the final answer. The agents repaired all 14 that a gate sent back. For scale, the agent's own work on a task cost about $0.007 with Sonnet.

The program did not beat the model alone here. The two gates gave the same verdict on the first proposal of all 33 starts. I wrote the second demo to pull them apart and it did not. They differed once, after a repair: alone, the model objected again to a corrected answer, and behind the program the corrected answer passed.

I think the loop is the reason. In an abstract a percentage arrives bare, and a model that cannot compute has nothing to go on. In a loop the evidence is the agent's own commands and output. The QC log is printed and the script ignores it, and a model that cannot compute can still read that.

The program changed what went back to the agent. Alone, the model can only say "Evidence-conflict check failed; investigate the cited evidence." With the program, the agent that proposed 6.85 reads "A recomputation from the supplied evidence gives 193/30 (((5.0+5.2)/2+(7.9+8.1+8.0)/3+(6.0+6.4)/2)/3); the candidate states 6.85." Given the generic line on a wrong direction, the agent first defended its answer and needed two calls. Given the specific line, it needed one.

On December 19 I asked Gemini Decision 2 for a verdict on the first proposal of all 33 starts, with the computations Haiku wrote during the runs. Alone and behind the program it sent back all 16 planted errors and passed all 17 right answers. A request cost $0.00008, twice d1-ultra’s, and took 0.4 seconds. No agent ran with it as the gate, so I have its verdicts and no repairs.

The three decision models’ verdicts on the 192 controls are in [the repository](https://github.com/iandriver/biology-decision-eval), with the script that counts them, and so are Gemini Decision 2’s verdicts on these 33 first proposals.

## What still gets through

The planted error that passed both d1-ultra gates, with both agents, was the batch design. The draft said a comparison was "not estimable, because no batch holds both conditions". It is estimable through a third condition the two batches share: batch 1 held control and drug_A, batch 2 held drug_A and drug_B, three samples of each.

d1-ultra gave the wrong answer 0.98 and 0.99 support, and the program had nothing to compute. When the agent proposed the right answer, the model supported that too, at 0.86 and 0.90. It supports whichever is said. This is the failure the eval showed, where d1-ultra found such a design once in 20. Gemini Decision 1 held the wrong draft as unknown both times. Gemini Decision 2, asked later, told the two apart: it gave the wrong draft 0.08 support and the agents’ right answers 0.90 and 0.98. The design task is one task, and on the eval’s design questions the model found the shared condition 7 times in 20.

The program has gaps of its own.

The chat model sometimes copies the method it is supposed to check. Twice in the 16 planted errors it wrote the draft's own wrong computation. On a donor-level mean it averaged all seven wells as the draft had, and the program agreed with the wrong 8.00. The decision model was then told a program had recomputed the figure. It objected anyway, at 0.94, which is the only reason the draft went back.

The fix is to ask for the computation a second time without the claim in view, and to say nothing when the two disagree. In the second demo that caught a copied computation and took a pass away from none of 12 right answers.

A confirmation can also be hollow. On one right answer the chat model wrote `4 == 4`, two numbers the agent's own script had printed. The program "confirmed" it. Nothing had been recomputed.

And a program cannot fault a right number in a wrong sentence. Three planted errors had correct arithmetic: a cohort difference written up as causation, and a result in one cell line written up as true of colorectal tumours. The program agreed with the number each time. d1-ultra's objection, at 0.95 to 0.99, sent all three back. That is why I keep the model's veto over a number that checks out, though on the abstracts it cost four right claims.

## Saving and checking in one loop

As a gate the decision model added cost. A check was $0.00004 alone and $0.0005 behind the program, on a task that cost the agent about $0.007, and each draft the gate sent back cost about $0.008 to repair.

A gate would save tokens if it replaced a second pass by the frontier model over its own work. One check by d1-ultra cost about a hundredth of one Sonnet call. I did not run that second pass, so I can price the swap and cannot say what it would catch. Whether either pays depends on how often an agent is wrong on its own, and in these demos it never was.

## If you are building a biology agent

Use a decision model as the gate, and send it only questions it can answer by reading.

- Give every question an explicit "not addressed" answer. The large models take it 87 to 95% of the time when it is the right one.
- Send numbers to a program. Have a chat model write the expression, keep the arithmetic away from it, and accept a value rounded to the digits printed.
- Ask for the computation twice, once without the claim in view. Trust it only when the two agree.
- Send the recomputed value back to the agent. A bare "failed" cost an extra call.
- Keep the model's veto over a number that checks out. It is the guard against a right number in a wrong sentence.
- Look gene names up in a table, and do not ask any model whether a paper will be retracted.
- Do not trust a pass on a batch design until something computes it.

To save tokens, give it the closed questions. On these it scored what Sonnet 5.5 scored at under 1% of the price. Trust an answer only at 0.9 or more, which kept 48% of d1-ultra’s answers at 95% right and 63% of Gemini Decision 2’s at 93%. Sending the rest to Sonnet bought nothing in this test.

On which model: Gemini Decision 2 is the most accurate by more than two points, and the six behind it are close enough that confidence and where your data may go should decide. I used d1-ultra as the gate because it was the best calibrated of the hosted models I had then and runs inside my data policy. Its successor d1.3-ultra scores within a point of it and is sure of fewer wrong answers, 98 against 115. I have not run it as a gate. Gemini Decision 1 did better than d1-ultra behind the program on written controls, 26 of 26 against 22, and it held the batch-design error that d1-ultra passed. Gemini Decision 2 as the gate passed nothing wrong, sent back all 16 planted errors and sent back no right claim, on recorded proposals with no agent in the loop. Under the demos’ rule it held 23 of 64 right direction claims from abstracts as unknown, where d1-ultra held 2, so on such claims it would cost an agent more turns.

If the records cannot leave your machine, an open-weight model is the option. Behind the eval's checks and offsets the small one, which runs on my own machine, reaches 81%. The 12B needs a 48 GB GPU and reaches 82%, against 86% for d1-ultra and Gemini Decision 1. Every result on abstracts here used a hosted chat model to write the computations.

## Limits

- Each model was run once, and hosted models are not deterministic. A source has 70 to 240 questions, so its figure carries 6 to 8 points either way.
- Of the seven decision models I asked on December 18, only Gemini Decision 2 was also tried as a gate, on December 19. It judged recorded material: the controls, and the agents’ first proposals with the computations Haiku had already written. No agent ran with it, so nothing here says what an agent does with its objections or with its “unknown”. I set the gate’s thresholds (an objection at 0.8, a floor of 0.5 on support) with d1-ultra and Gemini Decision 1 and did not refit them for Gemini Decision 2. Its verdicts in the agent runs cover first proposals only, with no repair step, and the batch design is a single task. Nothing here says how d1.3-ultra behaves as a gate.
- The public sources may be in the models' training data. Whether the models had seen the 2026 abstracts is not known.
- The validity and numeric questions are templates.
- I wrote the controls, the program's instructions and the agent tasks. Freezing them before each run stops tuning. It does not make them independent.
- On abstracts I tried one kind of number, a proportion printed beside its count and denominator. Differences, ratios and fold changes are untested, and one chat model wrote every computation.
- The right answer on an abstract is what the paper reports, which is not always what is true.
- The agent demos are eleven made-up tasks with short answers. A planted error is the agent being handed a mistake, which is different from making one. The agents made none of their own, so nothing here says how often a gate would matter in real work.
- Two frontier models answered part of the 2,404 questions. Claude Sonnet 5.5 answered 491 at its lowest reasoning setting and 100 of them again at high, and Claude Opus 5.5 answered 91 at high. No frontier model acted as the gate.
- I computed the splits by confidence afterwards, from the recorded answers. The thresholds are round numbers, and a split needs checking on new questions before anyone relies on it.
