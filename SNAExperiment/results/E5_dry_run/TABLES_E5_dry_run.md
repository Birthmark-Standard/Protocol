DRY RUN on model seeds. These are not results of E5.

# Experiment E5

## The models

| Model | Monte Carlo runs | Records | Record-after-send samples |
|---|---|---|---|
| fitted on 1 model run | 1 | 3,213 | 9,639 |
| fitted on 3 model runs | 3 | 9,664 | 28,992 |
| fitted on 10 model runs | 10 | 32,146 | 96,438 |
| fitted on 30 model runs | 30 | 96,495 | 289,485 |
| rung 0: the repo's exact model (full set) | 94 | 302,434 | 907,302 |
| rung 1: every hold's mean x 0.75 or 1.25 | 91 | 301,312 | 903,936 |
| rung 2: every hold's mean x 0.5 or 2 | 87 | 302,753 | 908,259 |
| rung 3: one gamma density, no per-hop structure | 94 | 302,434 | 907,302 |


## K = 1: the naive observer under each model, no grouping given

| Model | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|
| fitted on 1 model run | W0 | R = 1 | 4.34% [3.81%, 4.91%] | 1.14% | 7,965 (346 right, 7,619 wrong; 40 runs) | stable |
| fitted on 3 model runs | W0 | R = 1 | 4.43% [3.92%, 4.96%] | 1.13% | 7,965 (353 right, 7,612 wrong; 40 runs) | stable |
| fitted on 10 model runs | W0 | R = 1 | 4.53% [4.02%, 5.04%] | 1.11% | 7,965 (361 right, 7,604 wrong; 40 runs) | stable |
| fitted on 30 model runs | W0 | R = 1 | 4.66% [4.11%, 5.19%] | 1.11% | 7,965 (371 right, 7,594 wrong; 40 runs) | stable |
| rung 0: the repo's exact model (full set) | W0 | R = 1 | 4.46% [3.96%, 4.93%] | 1.11% | 7,965 (355 right, 7,610 wrong; 40 runs) | stable |
| rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 4.49% [3.94%, 5.05%] | 1.11% | 7,965 (358 right, 7,607 wrong; 40 runs) | stable |
| rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 3.97% [3.28%, 4.73%] | 1.05% | 7,965 (316 right, 7,649 wrong; 40 runs) | stable |
| rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 4.61% [4.07%, 5.15%] | 1.03% | 7,965 (367 right, 7,598 wrong; 40 runs) | stable |
| fitted on 1 model run | W1 | R = 1 | 0.35% [0.15%, 0.58%] | 1.41% | 8,016 (28 right, 7,988 wrong; 40 runs) | unstable |
| fitted on 3 model runs | W1 | R = 1 | 0.44% [0.19%, 0.72%] | 1.40% | 8,016 (35 right, 7,981 wrong; 40 runs) | unstable |
| fitted on 10 model runs | W1 | R = 1 | 0.39% [0.16%, 0.63%] | 1.38% | 8,016 (31 right, 7,985 wrong; 40 runs) | unstable |
| fitted on 30 model runs | W1 | R = 1 | 0.41% [0.17%, 0.68%] | 1.37% | 8,016 (33 right, 7,983 wrong; 40 runs) | unstable |
| rung 0: the repo's exact model (full set) | W1 | R = 1 | 0.44% [0.19%, 0.74%] | 1.37% | 8,016 (35 right, 7,981 wrong; 40 runs) | unstable |
| rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 0.32% [0.12%, 0.55%] | 1.36% | 8,016 (26 right, 7,990 wrong; 40 runs) | unstable |
| rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 0.07% [0.00%, 0.20%] | 1.27% | 8,016 (6 right, 8,010 wrong; 40 runs) | unstable |
| rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 0.45% [0.19%, 0.73%] | 1.22% | 8,016 (36 right, 7,980 wrong; 40 runs) | unstable |


## K > 1: the naive K-record attacker under each model

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device.

| K | Grouping | Purity | Stride | Model | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | fitted on 1 model run | W0 | R = 1 | 12.88% [11.22%, 14.36%] | 1.58% | 1,576 (203 right, 1,373 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 1 model run | W0 | R = 1 | 50.77% [47.63%, 54.01%] | 2.39% | 778 (395 right, 383 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 3 model runs | W0 | R = 1 | 11.74% [10.41%, 13.04%] | 1.53% | 1,576 (185 right, 1,391 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 3 model runs | W0 | R = 1 | 52.06% [48.79%, 54.92%] | 2.24% | 778 (405 right, 373 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 10 model runs | W0 | R = 1 | 11.87% [10.58%, 13.11%] | 1.46% | 1,576 (187 right, 1,389 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 10 model runs | W0 | R = 1 | 53.86% [50.78%, 57.01%] | 2.05% | 778 (419 right, 359 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 30 model runs | W0 | R = 1 | 11.68% [10.37%, 12.99%] | 1.43% | 1,576 (184 right, 1,392 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | fitted on 30 model runs | W0 | R = 1 | 53.47% [50.13%, 56.43%] | 1.98% | 778 (416 right, 362 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W0 | R = 1 | 12.06% [10.74%, 13.40%] | 1.43% | 1,576 (190 right, 1,386 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W0 | R = 1 | 53.98% [50.84%, 57.14%] | 1.97% | 778 (420 right, 358 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 10.47% [9.01%, 11.91%] | 1.42% | 1,576 (165 right, 1,411 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 45.37% [41.79%, 48.97%] | 1.96% | 778 (353 right, 425 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 5.58% [4.65%, 6.57%] | 1.21% | 1,576 (88 right, 1,488 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 16.58% [14.10%, 19.18%] | 1.43% | 778 (129 right, 649 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 13.20% [11.79%, 14.75%] | 1.11% | 1,576 (208 right, 1,368 wrong; 40 runs) | stable |
| 10 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 54.37% [51.10%, 57.65%] | 1.22% | 778 (423 right, 355 wrong; 40 runs) | stable |
| 5 | given | 1 | 1 | fitted on 1 model run | W1 | R = 1 | 0.13% [0.00%, 0.31%] | 2.19% | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 1 model run | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 3.06% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | fitted on 3 model runs | W1 | R = 1 | 0.13% [0.00%, 0.32%] | 2.13% | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 3 model runs | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.95% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | fitted on 10 model runs | W1 | R = 1 | 0.13% [0.00%, 0.32%] | 2.05% | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 10 model runs | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.79% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | fitted on 30 model runs | W1 | R = 1 | 0.13% [0.00%, 0.31%] | 2.01% | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | fitted on 30 model runs | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.73% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W1 | R = 1 | 0.13% [0.00%, 0.32%] | 2.01% | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.72% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 0.06% [0.00%, 0.19%] | 2.00% | 1,587 (1 right, 1,586 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.70% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 1.69% | 1,587 (0 right, 1,587 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 2.14% | 784 (0 right, 784 wrong; 40 runs) | unstable |
| 5 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 0.13% [0.00%, 0.32%] | 1.51% | 1,587 (2 right, 1,585 wrong; 40 runs) | unstable |
| 10 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 0.00% [0.00%, 0.00%] | 1.83% | 784 (0 right, 784 wrong; 40 runs) | unstable |
