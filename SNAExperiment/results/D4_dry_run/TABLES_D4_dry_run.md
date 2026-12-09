DRY RUN on model seeds. These are not results of D4.

# Experiment D4

## The models

| Model | Monte Carlo runs | Records | Record-after-send samples |
|---|---|---|---|
| fitted on 1 model run | 1 | 3,240 | 9,720 |
| fitted on 3 model runs | 3 | 9,604 | 28,812 |
| fitted on 10 model runs | 10 | 32,214 | 96,642 |
| fitted on 30 model runs | 30 | 96,571 | 289,713 |
| rung 0: the repo's exact model (full set) | 93 | 300,169 | 900,507 |
| rung 1: every hold's mean x 0.75 or 1.25 | 91 | 301,214 | 903,642 |
| rung 2: every hold's mean x 0.5 or 2 | 87 | 302,077 | 906,231 |
| rung 3: one gamma density, no per-hop structure | 93 | 300,169 | 900,507 |


## K = 1: the naive observer under each model, no grouping given

| Model | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|
| fitted on 1 model run | W0 | R = 1 | 5.09% [4.35%, 5.78%] | 1.14% | 7,975 (406 right, 7,569 wrong; 40 runs) | stable |
| fitted on 3 model runs | W0 | R = 1 | 5.08% [4.33%, 5.83%] | 1.14% | 7,975 (405 right, 7,570 wrong; 40 runs) | stable |
| fitted on 10 model runs | W0 | R = 1 | 5.14% [4.43%, 5.90%] | 1.12% | 7,975 (410 right, 7,565 wrong; 40 runs) | stable |
| fitted on 30 model runs | W0 | R = 1 | 5.17% [4.43%, 5.88%] | 1.12% | 7,975 (412 right, 7,563 wrong; 40 runs) | stable |
| rung 0: the repo's exact model (full set) | W0 | R = 1 | 5.17% [4.35%, 5.93%] | 1.12% | 7,975 (412 right, 7,563 wrong; 40 runs) | stable |
| rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 5.28% [4.46%, 6.13%] | 1.12% | 7,975 (421 right, 7,554 wrong; 40 runs) | stable |
| rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 4.68% [3.85%, 5.55%] | 1.05% | 7,975 (373 right, 7,602 wrong; 40 runs) | stable |
| rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 4.98% [4.20%, 5.71%] | 1.03% | 7,975 (397 right, 7,578 wrong; 40 runs) | stable |
| fitted on 1 model run | W1 | R = 1 | 0.18% [0.06%, 0.30%] | 1.40% | 7,944 (14 right, 7,930 wrong; 40 runs) | unstable |
| fitted on 3 model runs | W1 | R = 1 | 0.18% [0.06%, 0.32%] | 1.40% | 7,944 (14 right, 7,930 wrong; 40 runs) | unstable |
| fitted on 10 model runs | W1 | R = 1 | 0.18% [0.07%, 0.31%] | 1.37% | 7,944 (14 right, 7,930 wrong; 40 runs) | unstable |
| fitted on 30 model runs | W1 | R = 1 | 0.16% [0.05%, 0.29%] | 1.36% | 7,944 (13 right, 7,931 wrong; 40 runs) | unstable |
| rung 0: the repo's exact model (full set) | W1 | R = 1 | 0.18% [0.06%, 0.31%] | 1.36% | 7,944 (14 right, 7,930 wrong; 40 runs) | unstable |
| rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 0.10% [0.03%, 0.20%] | 1.37% | 7,944 (8 right, 7,936 wrong; 40 runs) | unstable |
| rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 1.26% | 7,944 (0 right, 7,944 wrong; 40 runs) | unstable |
| rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 0.19% [0.08%, 0.32%] | 1.21% | 7,944 (15 right, 7,929 wrong; 40 runs) | unstable |


## K > 1: the naive K-record attacker under each model

Every K > 1 rate is given a grouping: the attacker is told that the K records come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device.

| K | Grouping | Purity | Stride | Model | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | fitted on 1 model run | W0 | R = 1 | 13.93% [12.67%, 15.27%] | 1.58% | 1,579 (220 right, 1,359 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 1 model run | W0 | R = 1 | 51.53% [48.71%, 54.43%] | 2.38% | 782 (403 right, 379 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 3 model runs | W0 | R = 1 | 13.74% [12.36%, 15.19%] | 1.57% | 1,579 (217 right, 1,362 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 3 model runs | W0 | R = 1 | 52.30% [49.17%, 55.61%] | 2.37% | 782 (409 right, 373 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 10 model runs | W0 | R = 1 | 13.55% [11.95%, 15.29%] | 1.49% | 1,579 (214 right, 1,365 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 10 model runs | W0 | R = 1 | 53.32% [50.19%, 56.44%] | 2.14% | 782 (417 right, 365 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 30 model runs | W0 | R = 1 | 13.93% [12.52%, 15.40%] | 1.47% | 1,579 (220 right, 1,359 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 30 model runs | W0 | R = 1 | 54.09% [51.16%, 57.31%] | 2.07% | 782 (423 right, 359 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W0 | R = 1 | 13.74% [12.32%, 15.29%] | 1.46% | 1,579 (217 right, 1,362 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W0 | R = 1 | 53.96% [50.98%, 57.11%] | 2.05% | 782 (422 right, 360 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 11.78% [10.33%, 13.17%] | 1.48% | 1,579 (186 right, 1,393 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 44.63% [41.47%, 47.86%] | 2.12% | 782 (349 right, 433 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 6.02% [4.82%, 7.24%] | 1.20% | 1,579 (95 right, 1,484 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 16.75% [14.45%, 19.07%] | 1.42% | 782 (131 right, 651 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 14.63% [13.17%, 16.13%] | 1.11% | 1,579 (231 right, 1,348 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 54.48% [51.17%, 57.72%] | 1.23% | 782 (426 right, 356 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 1 model run | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 2.15% | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 1 model run | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 3.01% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | fitted on 3 model runs | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 2.15% | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 3 model runs | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 3.00% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | fitted on 10 model runs | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 2.04% | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 10 model runs | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.81% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | fitted on 30 model runs | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 2.01% | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 30 model runs | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.75% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 2.00% | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.72% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.04% | 1,575 (0 right, 1,575 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.79% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 1.64% | 1,575 (0 right, 1,575 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.07% | 778 (0 right, 778 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 1.48% | 1,575 (1 right, 1,574 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 1.80% | 778 (0 right, 778 wrong; 40 runs) | unstable |
