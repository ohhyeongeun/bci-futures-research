---
title: "After the Brain–Computer Interface"
subtitle: "Validation gates and resource requirements for clinical BCIs, whole brain emulation and posthumous digital reconstruction"
author: |
  Hyeon-Geun Oh\
  Department of Land Management, College of Humanities and Social Sciences,\
  Cheongju University, Cheongju, Republic of Korea\
  ORCID: 0009-0007-6327-2520
date: "26 December 2026 · Public working paper v0.3 · English translation"
documentclass: article
papersize: a4
geometry: margin=23mm
fontsize: 11pt
monofont: DejaVu Sans Mono
monofontoptions: Scale=0.85
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
linestretch: 1.1
numbersections: true
header-includes: |
  \usepackage{xeCJK}\setCJKmainfont{Noto Serif CJK SC}
  \usepackage{xurl}\usepackage{needspace}
  \renewcommand{\arraystretch}{1.15}
  \AtBeginEnvironment{longtable}{\small\setstretch{1.0}}
  \setlength{\LTpre}{2pt}\setlength{\LTpost}{4pt}
---

# Abstract {-}

**Purpose.** Moving a cursor with neural signals, restoring what a person intends to say, reproducing one person's brain computationally, and judging that this person's consciousness continues after death are four different research problems. This paper separates them and states, for each, what has been confirmed and what is assumed. **Research questions.** (1) Which functions do clinical data demonstrate, and where does assumption begin? (2) Which validation gates must whole brain emulation and post-mortem reconstruction pass, and why can no date be given? (3) What budget and workforce would it take to test each gate? **Material and method.** Peer-reviewed papers, trial registrations, public budgets, company announcements and patent publications, checked up to 26 December 2026, were read by type of evidence and combined with a scenario calculation whose inputs are all disclosed. **Results.** Speech restoration has reached more than 3,800 hours of home use by one participant without researchers present, but three of the key papers report on that same participant. The early window for considering limited device control in the United States is calculated as 2029–2034; this adds an assumed delay of 1–6 years to 2028, the expected primary completion year of the LINK trial. China already approved an implantable product for limited hand-function assistance in 2026. The date of a human whole brain emulation cannot be identified from current data. The base values of the resource model are USD 174.74 million over 5 years for a present-day multisite study and USD 2,393.47 million over 8 years for the whole-brain research gates. **Significance.** These amounts and years are not forecasts but conditional values that can be recalculated with other inputs, and the difference in validation criteria shows why a persona imitated from posthumous records is not evidence of transferred consciousness.

**Keywords:** brain–computer interface, neuroprosthesis, whole brain emulation, connectome, posthumous digital persona, technology foresight, research resource model

# Introduction

Discussions of brain–computer interfaces (BCIs) easily string together achievements of different kinds. A clinical result in which a person with paralysis moved a cursor, a wiring diagram of a fruit fly brain, and a chatbot that imitates the speech of someone who has died are all presented as steps towards "uploading the mind". Yet they measure different things and are judged by different criteria of success. If the criteria are not separated, progress on one problem is mistaken for evidence on another, and both research funding and patients' expectations are distorted.

The aim of this paper is to draw the boundaries between the four problems by their validation criteria, to give a conditional time window for the near problem, and to explain why no date can be given for the distant ones. It asks three questions.

1. Which functions do actual clinical data demonstrate, and at which step does assumption begin?
2. What are the validation gates for human whole brain emulation and post-mortem reconstruction, and what prevents a date from being identified?
3. How large are the budget and the skilled workforce needed to test each gate?

The argument is as follows. Clinical BCIs have reached the stage at which replication and long-term use, rather than efficacy alone, must be confirmed. Whole brain emulation needs validation criteria before its cost can be discussed. The continuity of consciousness has no agreed observational criterion at present, so it is not a matter for schedules and budgets. Section 2 identifies the gap in previous research and Section 3 describes the method. Sections 4 and 5 deal with clinical evidence and patents, Section 6 with whole brain emulation and post-mortem reconstruction, and Sections 7 and 8 with time and resources.

# Previous research

Related work falls into three strands. The first is **clinical neuroprosthetics**. Willett et al. (2023) and Metzger et al. (2023) reported sentence decoding at 62 and 78 words per minute in two different participants, but with word error rates of 23.8% and 25% on large vocabularies. Card et al. (2024, 2026) lowered the error rate substantially and showed long-term use at home. These studies demonstrate function; they do not address cost or the timing of wider access.

The second strand is the **technical roadmap for whole brain emulation**. Sandberg and Bostrom (2008) broke down the required technologies by level of resolution. Zanichelli et al. (2025) updated this work by assessing three capabilities, namely recording neural activity, reconstructing wiring and computational modelling, and concluded that no method has yet recorded a whole brain at single-neuron, single-spike resolution. The summary released with the report gives cost thresholds for a whole-brain connectome of USD 1 billion for the mouse and USD 100 billion for the human (Zanichelli et al., 2025). It covers cost but does not compare whole brain emulation with clinical BCIs or post-mortem reconstruction in one framework.

The third strand is the **ethics of posthumous digital reconstruction**. Hollanek and Nowaczyk-Basińska (2024) proposed, as a design principle, the consent of both those who leave the data and those who use the service. Their concern is responsible service design; the validation criteria that separate imitation of a persona from reproduction of an individual's function are not their main subject.

This selective review did not find a study that places the three strands in a single validation framework and also compares their resources with inputs on the same price basis. This paper addresses that gap. Because it is not a systematic review, it says "did not find" rather than "does not exist".

# Method

This study is **a selective evidence review with a reproducible scenario calculation**, not a preregistered systematic review or meta-analysis. Sources were official research and regulatory bodies, ClinicalTrials.gov, journals and original patent publications. Representative search terms were 'implantable BCI speech longitudinal', 'Neuralink PRIME LINK', 'DARPA N3 NESD', 'whole brain connectome fly MICrONS human petavoxel', 'post-mortem BrainEx' and 'Neuralink polymer enclosure robotic electrode'. The last check was made on 26 December 2026.

The evidence was read by type, as set out in Table 1. Success rates of different products were not pooled, and different measures were not averaged.

\needspace{11\baselineskip}

**Table 1.** Types of evidence and their use in this paper

| Type of evidence | What it can confirm | What it cannot confirm |
|:-----------|:-----------------|:-----------------|
| Peer-reviewed paper | Performance in the given participants and tasks | Generalisation to other patients or conditions |
| Trial registration | Study design, target enrolment, expected dates | Results on efficacy and safety |
| Company announcement | Milestones stated by the company | Independently validated performance |
| Patent publication | Technical claims made public | Use in a product, legal force of the rights |
| Public budget | Amounts allocated or planned | The full cost of completing a given technology |

Source: author.

Units of measurement were also kept apart. The number of electrodes counts physical contacts; the number of effective channels counts recording or stimulation paths that meet a signal-quality standard; the number of neurons is an estimate from a tissue sample. To say that synapses were reconstructed is not to say that the dynamic state of neurons, biochemical modulation or learning rules were measured. Values in different units were therefore not divided by one another to derive a "fraction of thought" or an upload schedule.

The equations of the time scenario and the resource model are given in Sections 7 and 8, and all arithmetic can be recalculated with `verify.py` and `scenarios.csv`.

# Clinical BCIs: between performance and commercialisation

## Performance confirmed in peer-reviewed studies

**Intracortical speech restoration.** Card et al. (2024) implanted 256 microelectrodes in a 45-year-old man with amyotrophic lateral sclerosis (ALS) and severe dysarthria. Accuracy was 99.6% with a 50-word vocabulary on the first day and 90.2% with a 125,000-word vocabulary on the second, and 97.5% was sustained over 8.4 months after implantation. The participant conversed for more than 248 cumulative hours at about 32 words per minute. Vocabulary size, accuracy on prompted sentences and speed in free conversation are different measurements and should not be read as a single performance figure.

In a follow-up of the same participant, Card et al. (2026) reported 19 months of use at home without researchers present. Cumulative use exceeded 3,800 hours, 183,060 sentences were communicated at an average of 56 words per minute, and word accuracy on the prompted task was 99.2%. In actual use, however, the participant rated 53.3% of sentences as completely correct and 26.1% as mostly correct, while he corrected 12.9% himself. The 99% of the prompted task cannot be read as the accuracy of everyday conversation. The connection was wired through the skin, and care partners needed about 20 minutes of preparation each day.

**Other outputs: voice and movement.** Wairagkar et al. (2025) synthesised attempted speech as voice in steps of 10 milliseconds. When listeners chose from six options, mean accuracy exceeded 94%; when they transcribed without options, the median word error rate was 43.75%. The brain–spine interface of Lorach et al. (2023) helped one person with chronic tetraplegia to stand and walk, and its reliability held for one year. Success with one output is not evidence that it transfers to other conditions or to cognitive functions.

**The limit of a shared participant.** Card et al. (2024), Wairagkar et al. (2025) and Card et al. (2026) all report on one person, participant 'T15' of the BrainGate2 trial. There are three papers, but they are not independent replications. Willett et al. (2023) and Metzger et al. (2023) provide evidence from other participants; because their recording methods and error rates differ, the results were not pooled.

**Endovascular access.** The SWITCH study enrolled 5 people and implanted the device in 4; over 12 months of follow-up none of the 4 had a serious adverse event, vessel occlusion or device migration (Mitchell et al., 2023). COMMAND, its successor, is an early feasibility study with 6 participants and no results posted in the registry (ClinicalTrials.gov, 2026a). Intracortical and endovascular access differ in observational resolution and clinical risk, so studies of the two are not treated here as if they were a head-to-head trial.

**Non-invasive access.** Input based on electroencephalography avoids surgery, but in daily life noise, recalibration, variation between users and electrode upkeep become problems. Performance figures or electrode counts of invasive BCIs cannot simply be carried over as targets for non-invasive products.

## Neuralink, DARPA and the case of China

**Neuralink.** The company describes the N1 implant as having 1,024 electrodes on 64 flexible threads (Neuralink, 2024). This is neither the number of usable single units nor the number of channels that keep working over time. The registered trials are listed in Table 2. The company announced approval by the US Food and Drug Administration (FDA) to launch LINK on 25 November 2026 and the first participant's surgery on 23 December (Neuralink, 2026a, 2026b). This is approval to begin a clinical trial, not marketing authorisation or validated efficacy.

\needspace{11\baselineskip}

**Table 2.** Registration status of implantable BCI trials (checked 26 December 2026)

| Trial (registration number) | Stage | Enrolment (persons) | Primary completion | Status |
|:------------|:-------------|:---------|:---------|:---------|
| COMMAND (NCT05035823) | Early feasibility | 6 (actual) | September 2024 (completed) | Not recruiting, follow-up active |
| PRIME (NCT06429735) | Early feasibility | 15 (expected) | September 2027 (expected) | Not recruiting, active |
| VOICE (NCT07224256) | Early feasibility, speech restoration | 6 (expected) | October 2028 (expected) | Recruiting |
| LINK (NCT07990801) | Pivotal, ALS | 20 (expected) | December 2028 (expected) | Recruiting |

Source: ClinicalTrials.gov (2026a, 2026b, 2026c, 2026d). No results have been posted for any of the four trials.

Two features of the LINK design deserve attention. There is no comparison group, each participant being compared with his or her own state before implantation, and the primary safety and effectiveness endpoints are assessed 90 days after implantation (ClinicalTrials.gov, 2026b). Even if the primary results are good, use over several years and benefit relative to existing assistive devices would still have to be confirmed separately.

**DARPA.** N³, a programme on nonsurgical neurotechnology, set the goal of reading from and writing to 16 independent channels within 16 mm³ of neural tissue in under 50 milliseconds (DARPA, n.d.-a). NESD aimed to read 1 million neurons, write to 100,000 and interact with 1,000 in both directions at once (DARPA, n.d.-b). These are design goals, not results independently validated in humans, and the end of a programme does not mean that its goals were met. They were therefore not used as measured values in the time calculation.

**China.** In March 2026 China's National Medical Products Administration approved the registration of an "implantable brain–computer interface system for compensation of hand motor function" from Neuracle (博睿康) (Shanghai Municipal Medical Products Administration, 2026; Xinhua, 2026). The device helps people with tetraplegia caused by cervical spinal cord injury to grasp objects with a pneumatic glove. Its electrodes lie outside the dura; an earlier preprint on one patient reported home use with 8 epidural electrodes (Liu et al., 2024). The National Healthcare Security Administration assigned the product a medical-consumables code (National Healthcare Security Administration, 2026), but in the Shanghai consumables catalogue in force from 24 March both related items are listed as "not paid" (不支付) (Shanghai Municipal Healthcare Security Bureau and Health Commission, 2026). The code therefore does not mean a single nationwide reimbursement rate or a general approval for speech or device control. No peer-reviewed paper on the multicentre trial behind the approval was found. This is a separate path that has already been taken, so the years 2029–2034 in Section 7 are not a forecast of the "world's first launch".

## Regulation and access

The FDA (2021) guidance covers non-clinical and clinical considerations from investigational studies to marketing submissions. In its light, investigational study, marketing authorisation, insurance coverage and actual functional improvement should be seen as separate gates. Comparators should include devices already in daily use, such as eye tracking, switches and speech aids. In Card et al. (2026), the participant achieved 1.67 bits per second with the neural cursor and 2.59 bits per second with gaze control on a grid of large targets. An invasive device is not ahead on every task.

This paper proposes that the following be recorded separately: hours of home use over 12 months or more, the burden of recalibration, erroneous commands and recovery time, protection of privacy, serious device-related events, discontinuation and explantation with their reasons, and the benefit actually obtained by patients and carers. The design should also include an emergency stop, correction and deletion of unintended utterances, and an alternative means of communication for when the equipment fails.

One arithmetic example guards against over-reading small studies. Under the **hypothetical condition** that 20 independent participants were all followed for the same period and no event occurred, the one-sided 95% binomial upper bound on the event probability is $1-0.05^{1/20}=13.91\%$. Under the same assumptions, 299 people are needed to bring the bound below 1%. This is neither a LINK result nor a sample-size design; it is a simple check that ignores risk over time, dropout, correlation within sites and the severity of events.

\needspace{11\baselineskip}

# What published patents tell us

**Table 3.** The two patent publications reviewed

| Document and publication date | Technical scope confirmed | What cannot be inferred |
|:-------------|:-----------------|:-----------------|
| WO2020056179A1, 19 March 2020 (Neuralink Corp., 2020) | A surgical system that uses computer vision to locate microelectrodes and needles and to confirm insertion | Accuracy and long-term safety in humans, implementation in a commercial device |
| US20230148968A1, 18 May 2023 (Neuralink Corp., 2023) | A polymer enclosure for an implantable device and its wire passthrough | Manufacturing yield and service life, loss per channel, use in a product |

Source: compiled by the author from the patent publications.

Both documents were read by publication number. An A1 publication was not interpreted as a granted right or as enforceable claims, and the embodiments described were not taken as patient outcomes. Duplication within patent families, stage of examination, legal status and freedom to operate were not examined. The patents were used only to see where engineering bottlenecks lie, such as positioning accuracy and packaging reliability; for the long-term outlook, follow-up data that include failures and explantations were given priority over patent counts.

# Whole brain emulation and posthumous digital reconstruction

## A structural map, a dynamic model and the reproduction of an individual are different things

The whole-brain map of an adult female fruit fly contains 139,255 neurons and about 50 million chemical synapses (Dorkenwald et al., 2024). A computational model built from this wiring and from neurotransmitter information predicted which neurons respond in feeding and grooming circuits, and some predictions were confirmed experimentally (Shiu et al., 2024). It was not a test that explained all behaviour, lifelong memory or subjective experience.

In mammals the picture is still partial. The MICrONS Consortium (2025) released data linking more than 200,000 cells, about 500 million synapses and about 75,000 neurons with recorded activity in roughly 1 mm³ of the visual cortex of one mouse. A circuit map covering the entire mouse brain appeared in December 2026 (Mitra et al., 2026); it integrates the projection maps and single-neuron reconstructions of the BRAIN Initiative Cell Census Network. About 25,000 neurons were reconstructed (Allen Institute, 2026), showing patterns of long-range connection across several animals. It is not a functional model that captures every synapse and the dynamic state of one individual. In humans, about 57,000 cells and about 150 million synapses were reconstructed from roughly 1 mm³ of temporal cortex, yielding 1.4 PB of data (Shapson-Coe et al., 2024). A piece of cortex and a whole brain, reconstructed tissue and an executable model, a model that solves the same task and the same individual must each be distinguished.

This paper defines whole brain emulation operationally as follows: **after a brain model specific to one individual has been built, it predicts that individual's behaviour and neural responses in diverse tasks not used in building it, and an independent team reproduces the model, its confidence and its failures.** To test whether structure alone is sufficient, three models are compared on identically split data: (a) one given structure only, (b) one combining structure with functional recordings, and (c) one trained on behavioural history only. The comparison uses responses to new tasks and to safe perturbations rather than memorised output, and considers generalisation error, the rate of confusion with other individuals, and uncertainty about unmeasured states. If different models cannot be distinguished by the data, the state of the brain cannot be identified from those observations. This is why success in the fruit fly is not extrapolated to humans.

\needspace{11\baselineskip}

## Calculating scale: what can be stored and what must be known

**Table 4.** Scale calculations for a hypothetical human whole brain

| Item | Inputs (including assumptions) | Result | Not included |
|:---------|:-------------------|:-----------|:-------------------|
| Raw images | 1.4 PB/mm³ × 1 million mm³ | 1.4 ZB | Differences in tissue density, compression, re-imaging, copies, proofreading labour |
| Graph representation | 86 billion neurons × 1,000–10,000 links × 16 bytes | 1.376–13.76 PB | Indexes, duplicates, reconstruction error, time-varying weights, intracellular states |
| Event-based operations | the links above × 1–10 events per second × 10–100 operations per event | $8.6\times10^{14}$–$8.6\times10^{17}$ operations/s | Cost of memory traffic and synchronisation |

Source: author's calculation (`verify.py`). The image volume is from Shapson-Coe et al. (2024); the number of neurons rounds the 86.1 ± 8.1 billion of Azevedo et al. (2009). Total volume, number of links, bytes and event rates are assumptions. Decimal units are used.

The image extrapolation simply multiplies the value for one piece of cortex by the whole brain; it is neither a measurement nor a lower bound of storage demand. The operation counts are the two ends of a simple event model and were not converted into standard FLOP/s, numbers of GPUs or the computation needed for consciousness. The more basic constraint is not computing power but identifiability. A data centre can store data and run simulations, but adding equipment cannot recover information that was not recorded in life and cannot be restored after death. If the data have been reduced in size, whether that compression preserves an individual's memory must also be validated separately.

## Post-mortem reconstruction must be divided into three

**Record-based avatars.** A service that reproduces a person's way of speaking and records from text, voice and video left with consent can be built with present software (Hollanek and Nowaczyk-Basińska, 2024). It should be restricted from stating fabricated content as fact, from acting on the deceased's behalf as if by their will, and from exposing personal information about living people who had dealt with them. Disclosure that it is an AI, explicit consent and withdrawal during life, the rights of data donors, access control and a deletion procedure are treated as design requirements. National legal requirements were not assessed.

**Reproducing individual function from post-mortem tissue.** One study restored microcirculation, some cellular functions and spontaneous synaptic activity in pig brains up to four hours after death, but observed no global electrical activity (Vrselja et al., 2019). This is neither the restoration of a human memory nor an awakening. If the state before death was not recorded separately and a model is fitted after death to records from life, it is hard to avoid evaluating the model with the very answers used to train it. Independent test items and access rights must first be fixed before death, and comparison must use only data the research team has not seen. That tissue can be preserved, or that a long-term storage contract exists, does not guarantee the restoration of a person.

**Continuity of consciousness or of the same person.** Even perfect imitation of behaviour does not by itself imply that the original person continues to exist as a conscious being. That two models can be run at once from the same records is enough to show that behavioural match and numerical identity are separate problems. Because there is no agreed observational criterion to decide the matter, no year, probability of success or required funding is given.

\needspace{11\baselineskip}

# Time scenario and conditions for revision

**Table 5.** Position of the evidence and time interpretation by goal

| Goal | Position of the evidence in 2026 | Time interpretation | Conditions for revision |
|:----------------|:-------------------|:-------------------|:-------------------|
| Device control in severe paralysis | Early feasibility studies; pivotal trial begun | 2029–2034, a scenario of preparation for US review in a limited indication | Release of multisite results and safety data |
| Real-time speech restoration in a limited indication | Studies of a few participants; 19 months of home use by one | A question for the 2030s; no year by product | Replication across sites, home use over 12 months or more, benefit over alternative devices |
| Cognitive enhancement of the general population | Studies of restricted input and output tasks | Not estimated | Separate demonstration of long-term risk and net benefit |
| A verifiable functional model of a whole mammalian brain | Structural and functional maps of parts of the brain | A research gate for the 2030s, not a forecast of completion | Prediction of perturbation responses in independent animals |
| Whole-brain model of an individual; memory reproduced from post-mortem tissue | No validating evidence found at the level of an individual | No date | Sufficiency of data, discrimination of individuals, independent replication |
| Record-based posthumous avatar | Feasible with software | Present | Design for consent, error and termination |
| Transfer of consciousness; persistence of the same person | No discriminating test established | No date | Agreement on an observable criterion |

Source: author.

The equation for the first row is

$$t = 2028 + d,\qquad d\in\{1,3,6\}\ \text{(years)}$$

The year 2028 is the **expected** primary completion year in the LINK registration, not a sales schedule. The term $d$ is an assumed time for maturing data, gathering further evidence and preparing for review; it is not a measured processing time of the regulator. If the expected date slips by two years, so does the result. If repeat surgery, discontinuation or long-term quality problems are found, they should not be treated only as delay; a separate branch for **failure or discontinuation** should be kept. The times in the second and fourth rows are research goals and were not obtained from this equation. Nor should US milestones be read as dates for approval or health-insurance coverage in Korea.

\needspace{11\baselineskip}

# Resource model: past investment and bottom-up cost

## Past investments cannot be added together

**Table 6.** Published investment figures (nominal amounts at the time)

| Figure | Amount confirmed | Coverage and interpretation |
|:--------------------|:----------------------|:----------------------|
| US NIH BRAIN Initiative | USD 680 million in fiscal year 2023, USD 402 million in 2024, USD 429.38 million in 2026 | Neuroscience allocation per fiscal year (operating plan for 2026). Not the cost of one BCI company or of a finished technology |
| EU Human Brain Project | EUR 607 million in total over about 10 years, of which EUR 406 million from the EU | Total including partners' contributions. The EU share is not added again to the total |
| Neuralink Series E | USD 650 million in June 2025 | Private capital raised. Not expenditure or the cost of one trial |

Source: NIH BRAIN Initiative (2026), NIH (2026b), European Commission (2023), Neuralink (2025).

The BRAIN Initiative budget fell between 2023 and 2024 because base funding stayed at USD 230 million while funds under the 21st Century Cures Act declined, as set in advance, from USD 450 million to USD 172 million (NIH BRAIN Initiative, 2026). It should not be read as a cut for poor results. The three figures differ in currency, period and coverage, and the same money may have been re-granted, so they were not summed and no coefficient of performance gain per unit of investment was estimated.

## Equation and inputs of the bottom-up model

Prices are **planning inputs** in 2026 US dollars, for an international consortium on a US and European scale. The annual cost per person (salary, support and employer contributions, excluding indirect costs) is set at USD 200,000 for professors and principal investigators, USD 75,000 for graduate students, USD 180,000 for engineers and USD 145,000 for clinical, operations and quality staff.

These inputs are not averages of public data but values with a margin. For comparison, NIH predoctoral support in fiscal year 2026 consists of a stipend of USD 29,364, tuition of up to USD 16,000 and related expenses of USD 4,750, at most USD 50,114 in total (NIH, 2026a). The median annual wage of US bioengineers and biomedical engineers was USD 109,370 in May 2025 (U.S. Bureau of Labor Statistics, 2026); the model's engineer cost is about 1.65 times this. Anyone who prefers lower inputs can change `scenarios.csv` and the unit costs and recalculate.

$T$ is the duration in years, $x_j$ the annual average full-time equivalents (FTE) of staff group $j$, $w_j$ the annual cost per person, and $I$, $D$ and $Q$ the yearly costs of equipment, data and independent audit. $n$ is total enrolment, $k$ the external institutional cost per participant (excluding overlap with internal staff), $i$ the indirect cost rate and $r$ the contingency rate.

$$
C=\left[T\left(\sum_j w_j x_j+I+D+Q\right)+nk\right](1+i)(1+r)
$$

\needspace{11\baselineskip}

**Table 7.** Inputs by planning case

| Planning case | Duration (years) | Professors / graduate students / engineers / operations (FTE) | Enrolment (persons) | Equipment / data / audit (USD million per year) |
|:----------------------|-----:|:------------------|-----:|:----------------|
| Single-site proof of concept | 3 | 4 / 10 / 12 / 8 | 15 | 1.8 / 0.8 / 0.4 |
| Present-day multisite clinical study | 5 | 8 / 24 / 45 / 25 | 60 | 5 / 2 / 2 |
| Validation for wider use in a limited indication | 6 | 12 / 40 / 90 / 65 | 220 | 12 / 5 / 6 |
| Whole-brain research gates | 8 | 45 / 180 / 260 / 100 | not assumed | 80 / 45 / 8 |

Source: author's assumptions (`scenarios.csv`).

The single-site case is not actual past expenditure; it is a counterfactual plan that asks what a small demonstration team would cost if assembled again in today's dollars. The enrolments of 15, 60 and 220 are budget inputs, not sample sizes derived from a power calculation. $k$ is USD 50,000 in the single-site case and USD 100,000 in the two larger clinical cases. The whole-brain case applies **only to research gates** such as functional models based on animal and public data, structure–function comparison in some human data, data proofreading and failure analysis. It is not the cost of a human whole-brain specimen or of a post-mortem upload.

The base values are $i=20\%$ and $r=15\%$. The low case uses 0.80 times staff cost, 0.65 times non-staff and external cost, 15% indirect cost and 10% contingency; the high case uses 1.25 times, 1.60 times, 30% and 25%. This range is not a confidence interval. Inflation, interest and delays of several years caused by repeated failure are not reflected.

\needspace{11\baselineskip}

## Results

**Table 8.** Cost and workforce by planning case

| Planning case | Cost: low / base / high (USD million) | Professors / graduate students (persons) | Company teams (units) | Weighted research time (10,000 hours) |
|:------------------|:-------------------|:-----------|-------:|---------:|
| Single-site proof of concept | 22.80 / 33.62 / 55.03 | 10 / 14 | 1 | 14.57 |
| Present-day multisite clinical study | 118.47 / 174.74 / 286.21 | 20 / 32 | 3 | 72.03 |
| Validation for wider use in a limited indication | 319.94 / 477.69 / 794.12 | 30 / 54 | 5 | 171.76 |
| Whole-brain research gates | 1,553.32 / 2,393.47 / 4,128.15 | 113 / 240 | 13 | 682.18 |

Source: author's calculation (`verify.py`).

In the present-day multisite study, for example, staff cost is USD 15.125 million per year and USD 75.625 million over 5 years. Adding other direct costs of USD 51 million and applying indirect cost and contingency gives USD 174.74 million.

Numbers of persons assume that a professor contributes 0.40 FTE and a graduate student 0.75 FTE to the project, rounded up. They are headcounts at one point in time, not cumulative numbers that include turnover. A company team is a unit, rounded up, on the assumption that companies supply 60% of engineer FTE and that one team supplies 12 FTE per year; it is not a number of companies. Because it is already contained in staff cost, it is not added to the budget again. Weighted research time multiplies 1,760 hours per year by research shares of 70%, 100%, 80% and 65% (professors, graduate students, engineers, operations) and accumulates over the project; it says nothing about talent or intelligence.

The base value of USD 2,393.47 million for the whole-brain research gates must not be read as the cost of a human whole-brain map. The summary of Zanichelli et al. (2025) puts the cost threshold of a human whole-brain connectome alone at USD 100 billion, about 42 times the gate budget in this paper. The two values refer to different things: theirs is the cost of a finished wiring map, ours the cost of testing which resolution of measurement predicts which behaviour. For use in Korea, staff cost, imported equipment, hospital contracts, electricity and exchange rates must each be changed. The equation does not assess a sales price or commercial viability.

## Towards an econometric analysis

The unit of observation would be the **project–year**. For public projects, approved amounts, annual payments and actual expenditure would be collected from NIH RePORTER and CORDIS; for companies, published fundraising and the timing of investment. Participants and outcomes, equipment utilisation, usable data volume and research FTE would be recorded separately. Inputs would be converted to constant prices and re-granted funds removed. As outcomes, long-term retention of effective channels, days of home use, benefit over alternative devices and independently verifiable reconstructed volume take priority over electrode counts. Discontinued studies stay in the sample, and undisclosed results are treated as missing or right-censored, not as zero.

Candidate methods are a fixed-effects panel model relating outcomes by technology to lagged expenditure, FTE and facility use, and a survival analysis of reaching each gate. Even if projects with more money or staff do better, this may be mixed with selection of good projects, funding conditions, and differences in regulation and disease. Regression discontinuity would be used only if assignment near a funding-score threshold is public and manipulation and simultaneous shocks can be ruled out, and before–after comparison of budget shocks only after checking parallel trends and missing data. No such panel exists for this paper, so regression coefficients and causal effects were **not estimated**.

# Conclusion

The answers to the research questions are as follows. First, the most advanced functions shown by clinical data are limited device control and speech restoration in people with severe paralysis. One participant used a speech BCI at home for 19 months without researchers present. The key papers rest on the same participant, however, so the next gate is not higher accuracy but replication at other sites and in other participants. Second, whole brain emulation must first be validated by whether an individual-specific model succeeds in predicting new tasks and perturbations. States that were not measured cannot be identified by adding computing resources, so no date can be given for humans. A more refined record-based avatar adds no evidence of transferred consciousness. Third, the base planning amounts are USD 174.74 million for a present-day multisite study and USD 2,393.47 million for the whole-brain research gates; both are conditional values that depend on the disclosed inputs.

The contribution of this paper is to distinguish the four problems by validation criteria and to present time and cost as calculations with open inputs, so that they can be corrected whenever new data appear. Research funds are better spent through gate-by-gate contracts that establish which measurement predicts which behaviour than on a promise to complete a mind.

The limits are also clear. Because the review is selective, studies may have been missed. Most of the clinical evidence comes from one or a few people, and company announcements and registrations are plans and milestones, not results. The delay $d$, staffing, unit costs and equipment costs are assumptions, not measurements, and the code confirms arithmetic only, not clinical efficacy or future realisation. This manuscript has not been peer reviewed.

Four tasks remain: (1) to check the LINK schedule and published results and revise the time scenario; (2) to compare long-term speech restoration across sites and participants with the same measures; (3) to track whether mammalian models predict undisclosed tasks and perturbations; and (4) to collect unit costs of data proofreading and actual staffing so that the model's assumptions can be replaced by measurements. New evidence may bring the outlook forward, and it may also delay or cancel it.

# Data, code and AI disclosure {-}

**Data and code.** The inputs (`scenarios.csv`), checking code (`verify.py`), output (`verification.txt`) and verification record (`VERIFICATION_ko.md`) are available in the public repository (<https://github.com/ohhyeongeun/bci-futures-research>). No individual patient data are included.

**Use of AI.** ChatGPT (OpenAI), Gemini (Google), Antigravity (Google), Muse and Claude (Anthropic) were used in preparing this manuscript. Of these, Claude was used for checking the literature, editing the text and format of v0.2 and v0.3, and preparing the English and Chinese translations. The research questions, the choice of assumptions and the final content are the author's responsibility.

**Competing interests and funding.** The author is a student in the Department of Land Management, College of Humanities and Social Sciences, Cheongju University. The author declares no competing interests and received no funding for this work.

**Edition.** Public working paper v0.3 (26 December 2026). It has not been peer reviewed or submitted to a journal. This is the English translation; if it differs from the Korean edition, the Korean edition prevails.

**Licence.** The text, tables and input data are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the checking code under the MIT licence.

# References {-}

Allen Institute, “The largest, most detailed 3D wiring diagram of the mouse brain to date reconstructs around 25,000 neurons”, *Allen Institute*, 2026-12-16, <https://alleninstitute.org/news/the-largest-most-detailed-3d-wiring-diagram-of-the-mouse-brain-to-date-reconstructs-around-25-000-neurons>, accessed 26 December 2026.

Azevedo, F. A. C., et al., “Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain”, *Journal of Comparative Neurology* 513(5), 2009, 532–541. [PMID 19226510](https://pubmed.ncbi.nlm.nih.gov/19226510/).

Card, N. S., et al., “An Accurate and Rapidly Calibrating Speech Neuroprosthesis”, *New England Journal of Medicine* 391(7), 2024, 609–618. DOI: [10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132).

Card, N. S., et al., “Long-term independent use of an intracortical brain–computer interface for speech and cursor control”, *Nature Medicine* 32(7), 2026, 2504–2510. DOI: [10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6).

ClinicalTrials.gov (2026a), “COMMAND Early Feasibility Study, NCT05035823”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT05035823>, accessed 26 December 2026.

ClinicalTrials.gov (2026b), “LINK Pivotal Study, NCT07990801”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT07990801>, accessed 26 December 2026.

ClinicalTrials.gov (2026c), “PRIME, NCT06429735”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT06429735>, accessed 26 December 2026.

ClinicalTrials.gov (2026d), “VOICE, NCT07224256”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT07224256>, accessed 26 December 2026.

DARPA (n.d.-a), “N3: Next-Generation Nonsurgical Neurotechnology”, *DARPA*, <https://www.darpa.mil/research/programs/next-generation-nonsurgical-neurotechnology>, accessed 26 December 2026.

DARPA (n.d.-b), “NESD: Neural Engineering System Design”, *DARPA*, <https://www.darpa.mil/research/programs/neural-engineering-system-design>, accessed 26 December 2026.

Dorkenwald, S., et al., “Neuronal wiring diagram of an adult brain”, *Nature* 634, 2024, 124–138. DOI: [10.1038/s41586-024-07558-y](https://doi.org/10.1038/s41586-024-07558-y).

European Commission, “Final Human Brain Project Summit: Achievements and future of digital brain research”, *Shaping Europe’s digital future*, 2023, <https://digital-strategy.ec.europa.eu/en/news/final-human-brain-project-summit-achievements-and-future-digital-brain-research>, accessed 26 December 2026.

FDA, “Implanted Brain-Computer Interface (BCI) Devices for Patients with Paralysis or Amputation: Non-clinical Testing and Clinical Considerations”, *U.S. Food and Drug Administration*, 2021-05-20, <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/implanted-brain-computer-interface-bci-devices-patients-paralysis-or-amputation-non-clinical-testing>, accessed 26 December 2026.

Hollanek, T., and Nowaczyk-Basińska, K., “Griefbots, Deadbots, Postmortem Avatars: on Responsible Applications of Generative AI in the Digital Afterlife Industry”, *Philosophy & Technology* 37, 2024, 63. DOI: [10.1007/s13347-024-00744-w](https://doi.org/10.1007/s13347-024-00744-w).

Liu, D., et al., “Reclaiming Hand Functions after Complete Spinal Cord Injury with Epidural Brain-Computer Interface (preprint)”, *medRxiv*, 2024, <https://doi.org/10.1101/2024.09.05.24313041>, accessed 26 December 2026.

Lorach, H., et al., “Walking naturally after spinal cord injury using a brain–spine interface”, *Nature* 618, 2023, 126–133. DOI: [10.1038/s41586-023-06094-5](https://doi.org/10.1038/s41586-023-06094-5).

Metzger, S. L., et al., “A high-performance neuroprosthesis for speech decoding and avatar control”, *Nature* 620, 2023, 1037–1046. DOI: [10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4).

MICrONS Consortium, “Functional connectomics spanning multiple areas of mouse visual cortex”, *Nature* 640, 2025, 435–447. DOI: [10.1038/s41586-025-08790-w](https://doi.org/10.1038/s41586-025-08790-w).

Mitchell, P., et al., “Assessment of Safety of a Fully Implanted Endovascular Brain-Computer Interface for Severe Paralysis in 4 Patients: The Stentrode With Thought-Controlled Digital Switch (SWITCH) Study”, *JAMA Neurology* 80(3), 2023, 270–278. DOI: [10.1001/jamaneurol.2022.4847](https://doi.org/10.1001/jamaneurol.2022.4847).

Mitra, P. P., et al., “The neuronal circuit architecture of mouse brains”, *Nature* 660, 2026, 785–799. DOI: [10.1038/s41586-026-11381-y](https://doi.org/10.1038/s41586-026-11381-y).

National Healthcare Security Administration (国家医疗保障局), “医保“码”力全开！全球首个脑机接口创新产品获得医保编码”, 《国家医疗保障局》, 2026-03-22, <https://www.nhsa.gov.cn/art/2026/3/22/art_14_19989.html>, accessed 26 December 2026.

Neuralink (2024), “PRIME Study Progress Update”, *Neuralink*, 2024, <https://neuralink.com/updates/prime-study-progress-update/>, accessed 26 December 2026.

Neuralink (2025), “Neuralink raises \$650 million Series E”, *Neuralink*, 2025-06-02, <https://neuralink.com/updates/neuralink-raises-650m-series-e/>, accessed 26 December 2026.

Neuralink (2026a), “Neuralink Receives FDA Approval to Launch LINK Pivotal Study”, *Neuralink*, 2026-11-25, <https://neuralink.com/updates/neuralink-receives-fda-approval-to-launch-link-pivotal-study/>, accessed 26 December 2026.

Neuralink (2026b), “Neuralink Completes First Surgery of LINK Pivotal Study”, *Neuralink*, 2026-12-23, <https://neuralink.com/updates/neuralink-completes-first-surgery-of-link-pivotal-study/>, accessed 26 December 2026.

Neuralink Corp. (2020), “Computer vision techniques, WO2020056179A1”, *Google Patents*, 2020-03-19, <https://patents.google.com/patent/WO2020056179A1/en>, accessed 26 December 2026.

Neuralink Corp. (2023), “Polymer enclosure with wire passthrough for implantable device, US20230148968A1”, *Google Patents*, 2023-05-18, <https://patents.google.com/patent/US20230148968A1/en>, accessed 26 December 2026.

NIH (2026a), “Ruth L. Kirschstein National Research Service Award (NRSA) Stipends, Tuition/Fees and Other Budgetary Levels Effective for Fiscal Year 2026, NOT-OD-26-044”, *NIH Grants & Funding*, 2026-03-18, <https://grants.nih.gov/grants/guide/notice-files/not-od-26-044.html>, accessed 26 December 2026.

NIH (2026b), “FY 2026 NIH Operating Plan, footnote 22”, *NIH Office of Budget*, 2026, <https://officeofbudget.od.nih.gov/pdfs/FY27/FY%202026%20NIH%20Operating%20Plan.pdf>, accessed 26 December 2026.

NIH BRAIN Initiative, “Understanding the BRAIN Initiative Budget”, *NIH BRAIN Initiative*, 2026, <https://braininitiative.nih.gov/funding/understanding-brain-initiative-budget>, accessed 26 December 2026.

Sandberg, A., and Bostrom, N., “Whole Brain Emulation: A Roadmap (Technical Report #2008-3)”, *Future of Humanity Institute, University of Oxford*, 2008, Oxford University Research Archive, <https://ora.ox.ac.uk/objects/uuid:a6880196-34c7-47a0-80f1-74d32ab98788>, accessed 26 December 2026.

Shanghai Municipal Healthcare Security Bureau and Shanghai Municipal Health Commission (上海市医疗保障局·上海市卫生健康委员会), “关于新增本市部分医保医用耗材目录的通知 (沪医保价采发〔2026〕5号)”, 《上海市医疗保障局》, 2026-03-24, <https://ybj.sh.gov.cn/cmsres/e8/e8c3335f5e664182b78ea4c03ae486e3/d1250198d2bf3326dfff0e594f48441e.pdf>, accessed 26 December 2026.

Shanghai Municipal Medical Products Administration (上海市药品监督管理局), “首款侵入式脑机接口医疗器械获批上市”, 《上海市药品监督管理局》, 2026-03-13, <https://yjj.sh.gov.cn/zjyw/20260313/04985a5fbe284e9c806ff5f370cb00b2.html>, accessed 26 December 2026.

Shapson-Coe, A., et al., “A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution”, *Science* 384(6696), 2024, eadk4858. DOI: [10.1126/science.adk4858](https://doi.org/10.1126/science.adk4858).

Shiu, P. K., et al., “A Drosophila computational brain model reveals sensorimotor processing”, *Nature* 634, 2024, 210–219. DOI: [10.1038/s41586-024-07763-9](https://doi.org/10.1038/s41586-024-07763-9).

U.S. Bureau of Labor Statistics, “Bioengineers and Biomedical Engineers”, *Occupational Outlook Handbook*, 2026, <https://www.bls.gov/ooh/architecture-and-engineering/biomedical-engineers.htm>, accessed 26 December 2026.

Vrselja, Z., et al., “Restoration of brain circulation and cellular functions hours post-mortem”, *Nature* 568, 2019, 336–343. DOI: [10.1038/s41586-019-1099-1](https://doi.org/10.1038/s41586-019-1099-1).

Wairagkar, M., et al., “An instantaneous voice-synthesis neuroprosthesis”, *Nature* 644, 2025, 145–152. DOI: [10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3).

Willett, F. R., et al., “A high-performance speech neuroprosthesis”, *Nature* 620, 2023, 1031–1036. DOI: [10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x).

Xinhua (新华网), “首款侵入式脑机接口医疗器械获批上市”, 《新华网》, 2026-03-16, <https://www.news.cn/health/20260316/51633f2682b04b168c54e976eb4330be/c.html>, accessed 26 December 2026.

Zanichelli, N., Schons, M., Freeman, I., Shiu, P., and Arkhipov, A., “State of Brain Emulation Report 2025 (v3; summary: State of Brain Emulation 2025 at a glance)”, *arXiv*, 2025-11-05, <https://arxiv.org/abs/2510.15745v3>, accessed 26 December 2026.
