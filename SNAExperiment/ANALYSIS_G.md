# The G series: what the final design shows

This document pulls G1 to G7 together. It has two parts:

- **Part 1, findings.** Numbers and what they show, with no claims about the paper.
- **Part 2, interpretation.** It is marked as such. Each point names the evidence it rests on.

**Sources.**

- `RESULTS_G1.md` to `RESULTS_G7.md`, and the committed tables under `results/G1/` to `results/G7/`.
- `results/analysis_g.json` and `results/analysis_g.txt`: the tables behind sections 1 to 8. `python analyze_g.py` rebuilds them from the committed tables, with no simulation and no raw files.
- A page with the charts, for sharing: https://claude.ai/artifact/QqDkf4TdSoteV58hs4vZqx. It is private until Sam shares it.

**Terms.**

- **Named:** the share of a phone's published records that an attacker attributes to the right phone. In brackets a 95% interval that resamples whole runs.
- **A plain guess:** one pick at random among all phones. 10% with 10 phones, 3.2% with 31, 1.0% with 103, 0.3% with 308.
- **The busiest 1%:** phones with more than about 20 photos an hour. The average phone makes 3.
- **Linked photos:** photos that an attacker knows to come from one phone, for example because one account posted them.
- **Offline 5%:** phones are offline 5% of the time on average, in outages of 2 hours on average. Some phones are offline much more than others. All G results for phones that go offline have this outage length.

## The answer in short

- **One photo at a time, from phones that are online:** no attacker names the phone better than a plain guess by a measurable amount, with 103 or 308 phones. That includes the busiest phones. Before the G design they were named 61% and 37% of the time.
- **Many linked photos:** the delay setting keeps an attacker with 50 photos and a week of watching at 1.4% with 103 phones and 0.4% with 308. Without the setting it is right 44% and 36% of the time.
- **Filler:** no party can tell a filler packet from a real one.
- **The price:** 50 minutes from photo to publication, 1.33 MB a day per phone, and 960 submissions a day per phone to check.
- **The open input:** how often real phones miss a bundle. Only a test on real phones can show it.

## The final design

Every phone sends the same 30 packets every 15 minutes, whether or not it took photos. Ten submissions of three packets fit in. Empty places hold filler.

| Part | Rule |
|---|---|
| Bundle | 30 packets every 15 minutes, from a random start per phone. Always full |
| Filler | Follows the full path. Its hashes never match, so no record forms. No component is told what is filler |
| Queue | Up to 40 submissions an hour go out at once. The rest wait for the next bundle |
| Marks | Second relays hold content, and the credential processor holds its verdict, until 5, 20, 35 or 50 minutes past the hour |
| Registry | Publishes every 15 minutes |
| Delay setting | Off by default. Its photos publish once every 24 hours. One length for everyone who uses it |
| System decoys | None by default. An option at launch, while fewer than about 30 phones are active |

## The series

| Experiment | Question | Runs | Predictions that hold |
|---|---|---|---|
| G1 | Does the bundle hold against eight attackers? | 23,000 | 8 of 9 |
| G2 | What do linked photos give away, over days? | 3,160 | 12 of 12 |
| G3 | Can any party tell filler from real packets? | 5,600 | 11 of 11 |
| G4 | Which schedule, and what does it cost? | 13,600 | 7 of 7 |
| G5 | Does filler work when no party can read it? | 6,000 | 8 of 9 |
| G6 | How should the delay setting be offered? | 920 | 5 of 5 |
| G7 | Does the final design hold as a whole? | 2,790 | 8 of 8 |
| Total | | 55,070 | 59 of 61 |

Every prediction and its rule was committed before the run. All runs use evaluation seeds, kept apart from the scratch seeds used while building. The seeds are the same in all seven experiments, so two cells compare the same phones and the same photos. It also means that G7 confirms the design on the same simulated crowds, and not on new ones.

**The two that did not hold.** In G1, a few very busy phones still had photos waiting when their run ended, because they took more than 40 an hour (`RESULTS_G1.md`, item 9). In G5, a check of the build missed its allowance by 0.01 and 0.02 points. All 120 names that differed were exact ties (`RESULTS_G5.md`, addendum).

**The design changed on the way.** It began with 60 packets every 30 minutes. Filler that no party can read came after G5, the 24-hour delay after G6, and the 15-minute schedule after G4. G4 tested the final design for one photo at 103 and 308 phones. G7 tested the rest of it. Where a number below comes from an earlier schedule, the text says so.

## Part 1: findings

### 1. The busiest phones are hidden

The passive observer, one photo at a time. *The earlier mechanism* is the one that F1 measured, run again here on the same seeds as the bundle in G1.

| Phones | Group | No mechanism | Earlier mechanism | Final design | A plain guess |
|---|---|---|---|---|---|
| 103 | Busiest 1% | 60.5% [56.1, 64.9] | 61.1% [56.2, 65.7] | **0.9% [0.1, 2.0]** | 1.0% |
| 103 | Busiest 5% | 36.4% [34.2, 38.7] | 35.1% [32.7, 37.6] | **0.7% [0.4, 1.1]** | 1.0% |
| 103 | All records | 11.6% [10.9, 12.3] | 9.9% [9.2, 10.7] | **0.9% [0.8, 1.0]** | 1.0% |
| 308 | Busiest 1% | 36.1% [32.9, 39.4] | 37.2% [33.8, 40.6] | **0.1% [0.0, 0.4]** | 0.3% |
| 308 | Busiest 5% | 19.7% [18.4, 21.1] | 17.8% [16.5, 19.2] | **0.3% [0.1, 0.5]** | 0.3% |
| 308 | All records | 5.9% [5.6, 6.3] | 4.9% [4.5, 5.2] | **0.3% [0.3, 0.4]** | 0.3% |

### 2. A compromised component learns no more than an outsider

The final design, one photo at a time. *All* is all records.

| Attacker | 103 phones, busiest 1% | 103 phones, all | 308 phones, busiest 1% | 308 phones, all |
|---|---|---|---|---|
| Passive observer | 0.86% [0.11, 2.03] | 0.93% | 0.14% [0.00, 0.43] | 0.31% |
| Observer of every link | 1.00% [0.20, 2.25] | 0.96% | 0.14% [0.00, 0.44] | 0.33% |
| First relay | 0.87% [0.11, 2.05] | 0.94% | 0.14% [0.00, 0.43] | 0.32% |
| Credential processor | 0.73% [0.25, 1.31] | 0.94% | 0.16% [0.00, 0.47] | 0.31% |
| Gatekeeper | 0.84% [0.39, 1.42] | 0.94% | 0.19% [0.01, 0.55] | 0.32% |
| Content server | 0.87% [0.63, 1.16] | 0.98% | 0.35% [0.24, 0.48] | 0.32% |
| Validator | 1.00% [0.65, 1.40] | 0.96% | 0.23% [0.10, 0.38] | 0.32% |
| One node with every role | 0.76% [0.34, 1.27] | 0.95% | 0.21% [0.04, 0.53] | 0.31% |
| *A plain guess* | *0.97%* | *0.97%* | *0.32%* | *0.32%* |
| *The pass bar* | *4.85%* | | *1.62%* | |

All 16 pass the bar, which was five times a plain guess on the busiest 1%.

**The test can fail.** When every party can recognize filler, the same attackers name the busiest 1% on 34% to 53% of their records with 103 phones, and on 20% to 24% with 308. All 16 fail the bar.

### 3. Small crowds

One photo at a time, over all records. The highest of the eight attackers.

| Phones | Without system decoys | A plain guess | With 103 system decoys | A plain guess |
|---|---|---|---|---|
| 10 | 11.8% [10.6, 13.0] | 10.0% | 1.2% [0.5, 2.2] | 0.9% |
| 31 | 3.2% [3.0, 3.4] | 3.2% | 0.75% [0.61, 0.89] | 0.75% |

With 10 phones the observer of every link is at 1.18 times a guess. That is the largest advantage in the final design for phones that are online.

### 4. No party can tell filler from real packets

A classifier was trained for each party on all it can see. A score of 0.5 is a coin flip.

- **Single packets:** 0.499 to 0.502 for all seven parties, with 103 and 308 phones.
- **Whole bundles:** 0.499 to 0.504 for the parties with one role. One node with every role is at 0.506 and 0.504, and it names nobody better than a guess.
- **The test finds mistakes.** Four were planted, and it found all four (G3).
- **There is room for error.** The bar holds while up to 7% of filler can be recognized, and fails at 10% (scratch seeds, 30-minute schedule).

### 5. Linked photos: missed bundles are the only leak that was found

A phone that is offline misses its bundle. A photo that publishes just then cannot be its own, and that rules the phone out. With every linked photo more phones drop out.

**Phones that never miss a bundle give nothing away.** With 50 linked photos and a week of watching they are at 3.3%, 1.0% and 0.3% with 31, 103 and 308 phones, a plain guess each time (G2, 30-minute schedule).

**Phones that are offline 5% of the time,** a week of watching, the passive observer that knows which bundles each phone missed:

| Linked photos | 31 phones: off | On | 103 phones: off | On | 308 phones: off | On |
|---|---|---|---|---|---|---|
| 1 | 6.4% | 3.4% | 3.5% | 1.0% | 2.0% | 0.4% |
| 5 | 15.2% | 3.5% | 8.6% | 1.2% | 4.8% | 0.3% |
| 10 | 22.9% | 3.8% | 14.2% | 1.2% | 9.3% | 0.4% |
| 20 | 34.7% | 3.7% | 24.4% | 1.4% | 17.7% | 0.5% |
| 50 | 54.0% | **3.9%** | 43.9% | **1.4%** | 35.6% | **0.4%** |
| *A plain guess* | *3.2%* | *3.2%* | *1.0%* | *1.0%* | *0.3%* | *0.3%* |

*Off* and *on* are the delay setting. The limit with the setting on was 1 in 10 for up to 50 photos. All 180 verdicts pass, also when phones are offline 20% of the time. The highest rate is 4.9% [4.4, 5.5].

**The first row matters for one photo.** With the setting off, an attacker that follows which phones miss bundles is 2 to 6 times as good as a guess on a single photo. Sections 1 to 3 have phones that are always online.

### 6. The risk sits with phones that are often offline

The same attacker, a week of watching, phones offline 5% of the time on average.

| Bundles missed | Share of phones | 1 photo, 103 phones, off | 50 photos, 103 phones, off | 50 photos, on: 31 phones | 103 phones | 308 phones |
|---|---|---|---|---|---|---|
| Under 2% | 40% | 0.2% | 3.8% | 0.1% | 0.0% | 0.0% |
| 2% to 10% | 44% | 3.3% | 60.8% | 3.8% | 1.1% | 0.2% |
| Over 10% | 16% | 12.5% | 98.5% | **14.1% [12.2, 16.1]** | 5.9% | 2.1% |

One group stays above 1 in 10 with the setting on: phones that miss over 10% of their bundles in a crowd of 31.

### 7. What each part does

Each part was taken away or changed in a test of its own.

| Part | Without it | Evidence |
|---|---|---|
| Filler that nobody recognizes | The busiest 1% are named 34% to 53% of the time (103 phones) | G7, control |
| Filler sizes from the same range as real packets | 23.0% [19.0, 27.3], when filler leaves out the top tenth of the range | G3 |
| Every bundle is sent, also with no photo in it | 8.2% [6.6, 10.1] when bundles without photos stay home. The bar fails | G4 |
| Marks before publication | A compromised content server is right 2.9 to 3.7 times as often as a guess | G5 |
| Filler that the credential processor cannot read | With 10 phones, the observer of every link goes from 11.0% to 14.3% | G5 against G1 |
| One length of delay for all | When only the phones at risk wait 24 hours and the others 12, 31 phones go from 4.0% to 8.8% | G6 |

G3 to G6 ran on the 30-minute schedule or on several schedules.

### 8. What it costs

| | No mechanism | Earlier mechanism | Final design | Final design, delay setting on |
|---|---|---|---|---|
| Photo to publication, mean | 19 min | 48 min | **51 min** | 12.8 to 14.5 hours |
| 95% are published within | 28 min | 77 min | 67 min | |
| Busiest 1%, mean | 19 min | 49 min | 83 min | |
| Data a day per phone | 0.10 MB | 0.33 MB | **1.33 MB** | 1.33 MB |
| Submissions to check a day per phone | 72 | 81 | **960** | 960 |

The first three columns are for 103 phones. With 308 phones the times differ by less than a minute, except for the busiest 1% (88 min).

- **The schedule sets the waiting time, and the crowd does not.** 10 phones wait 49 minutes and 308 phones 52.
- **Half the interval and half the packets cost nothing.** 30 packets every 15 minutes in place of 60 every 30 take the wait from 88 to 51 minutes, for the same data and the same checks.
- **The busiest 1% wait longest over a whole day,** about two hours on average, because they take more than 40 photos in some hours (scratch seeds, `RESULTS_G4.md`).

## Part 2: interpretation

These points go beyond the numbers. Each names its evidence.

**A. The problem that F1 found is solved, for phones that are online.** F1 showed that the average rate hides the busiest phones, and that decoys sent at random do not cover them. A fixed schedule removes the volume itself. Every phone sends the same, so there is no busiest sender to find. Evidence: findings 1 and 2.

**B. What is left is about presence, not volume.** The only thing that still tells phones apart is whether they were there. That is one cause with one measure, the rate of missed bundles. It is also the only number in the model that decides whether the default setting is safe, and it is an assumption today. Evidence: findings 5 and 6.

**C. The delay setting is what protects a person whose photos can be linked.** A journalist or a witness who posts several photos under one name is that person. The app should say so where the setting is offered. Evidence: finding 5.

**D. More people make it safer, and do not make it slower.** Going from 31 to 308 phones cuts the rate with the delay setting on from 3.9% to 0.4%. The wait stays the same. Evidence: findings 5 and 8.

**E. The security argument does not rest on trusting one component.** None of the eight attackers does better than an outsider, and no component is told what is filler. Evidence: findings 2 and 4. The limit of this: two or more operators that work together were tested only as one node that holds every role.

### What the paper can state

Each line has the condition it needs.

| Statement | Condition | Evidence |
|---|---|---|
| Neither a network observer nor any compromised component names the device behind a record measurably better than a random guess | One record at a time, phones online, 103 and 308 phones | Findings 1 and 2 |
| This holds for the most active 1% of devices, which were named 61% and 37% of the time before | The same | Finding 1 |
| No party on the path can tell filler from real traffic | In the simulator, with a classifier per party | Finding 4 |
| With the delay setting, an attacker that links 50 photos and watches for a week names the device less than 1 time in 10 | 31 phones or more, offline 5% to 20% of the time in outages of 2 hours on average, over all phones | Finding 5 |
| Protection costs 1.33 MB a day per phone and about 50 minutes | The default setting | Finding 8 |

### What the paper should not state

- **That linked photos are safe by default.** They are not. 50 photos name the phone 36% to 54% of the time.
- **That one photo is at a plain guess for every phone by default.** Phones that miss over 10% of their bundles are at 12.5% with 103 phones, when the attacker follows the gaps.
- **That every phone is under 1 in 10 with the setting on.** In a crowd of 31, phones that are often offline are at 14.1%.
- **That outages of any length are covered.** A check on scratch seeds, made after the series, has outages of 8 hours. At 5% offline the limit still holds, with 6.3% [5.2, 7.3] at 31 phones and 2.6% [2.0, 3.2] at 103. At 20% offline 31 phones are at the limit, with 10.3% [8.8, 11.9], and 103 are under it, with 4.6% [3.7, 5.5] (`PHONE_TEST.md`).
- **That it works on a real phone.** That is not tested yet.

### What the series does not cover

- **Real phones.** Whether they can send every 15 minutes in the background, and how often they miss a bundle.
- **A real app and real servers.** The filler test should run on captured traffic before launch.
- **Active attackers.** All attackers here watch. None drops, delays or replays packets.
- **Operators that work together,** beyond one node with every role.
- **More than a week of watching,** and more than 50 linked photos.
- **The observer of every link with the delay setting on.** That attacker is not built. Without the setting it added nothing for linked photos (G2).
- **Four questions of the F series.** An attacker that links photos by itself (F5), several phones that share an address (F7), an attacker trained on the wrong traffic (F9), and an attacker whose links are partly wrong (F11). In G the attacker is told which photos belong together, it is right about that, and it knows how the traffic behaves. That is the stronger attacker for F5, F9 and F11. F7 stays open: every phone in G has an address of its own.
- **Activity.** How many photos people take is a model: 3 an hour on average, and far more for a few. It is not measured on users of an app.

### What to do next

1. **The paper.** Decided by Sam: it reports G, with F1 as the baseline, and the F series stops after F1. `PAPER_DRAFT_G.md` is a draft of its Appendix B. `PAPER_CHANGES_G.md` lists what else changes.
2. **The confidence test of the paper is done.** With bundles no attacker has a group of its most confident guesses that is right more than half the time, at 10, 31, 103 and 308 phones. Without bundles some attackers have one, of about 1% of their guesses at most (`results/analysis_g_conf.txt`). An 80-run scratch sample had put it at 5% (`results/conf_checks/scratch.txt`). The full runs replace it.
3. **Before an app is built:** the phone test (`PHONE_TEST.md`), and the load on the gatekeepers. Each checks 960 submissions a day per phone, about 11 a second for 1,000 phones.
