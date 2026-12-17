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
| fitted on 1 model run | W0 | R = 1 | 4.66% [4.45%, 4.86%] | 1.14% | 79,887 (3,720 right, 76,167 wrong; 400 runs) | stable |
| fitted on 3 model runs | W0 | R = 1 | 4.68% [4.48%, 4.90%] | 1.13% | 79,887 (3,736 right, 76,151 wrong; 400 runs) | stable |
| fitted on 10 model runs | W0 | R = 1 | 4.70% [4.49%, 4.92%] | 1.11% | 79,887 (3,753 right, 76,134 wrong; 400 runs) | stable |
| fitted on 30 model runs | W0 | R = 1 | 4.70% [4.48%, 4.93%] | 1.11% | 79,887 (3,754 right, 76,133 wrong; 400 runs) | stable |
| rung 0: the repo's exact model (full set) | W0 | R = 1 | 4.67% [4.45%, 4.89%] | 1.11% | 79,887 (3,734 right, 76,153 wrong; 400 runs) | stable |
| rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 4.55% [4.33%, 4.79%] | 1.11% | 79,887 (3,636 right, 76,251 wrong; 400 runs) | stable |
| rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 3.99% [3.75%, 4.23%] | 1.05% | 79,887 (3,186 right, 76,701 wrong; 400 runs) | stable |
| rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 4.69% [4.47%, 4.91%] | 1.03% | 79,887 (3,745 right, 76,142 wrong; 400 runs) | stable |
| fitted on 1 model run | W1 | R = 1 | 7.92% [4.77%, 11.02%] | 1.41% | 81,891 (6,487 right, 75,404 wrong; 400 runs) | stable |
| fitted on 3 model runs | W1 | R = 1 | 7.92% [4.77%, 11.06%] | 1.39% | 81,891 (6,486 right, 75,405 wrong; 400 runs) | stable |
| fitted on 10 model runs | W1 | R = 1 | 7.90% [4.75%, 11.11%] | 1.37% | 81,891 (6,469 right, 75,422 wrong; 400 runs) | stable |
| fitted on 30 model runs | W1 | R = 1 | 7.93% [4.90%, 11.03%] | 1.36% | 81,891 (6,492 right, 75,399 wrong; 400 runs) | stable |
| rung 0: the repo's exact model (full set) | W1 | R = 1 | 7.95% [4.67%, 11.03%] | 1.36% | 81,891 (6,508 right, 75,383 wrong; 400 runs) | stable |
| rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 7.90% [4.70%, 11.14%] | 1.36% | 81,891 (6,473 right, 75,418 wrong; 400 runs) | stable |
| rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 7.44% [4.11%, 10.99%] | 1.27% | 81,891 (6,089 right, 75,802 wrong; 400 runs) | stable |
| rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 7.94% [4.80%, 11.30%] | 1.21% | 81,891 (6,499 right, 75,392 wrong; 400 runs) | stable |


## K > 1: the naive K-record attacker under each model

Every K > 1 rate is given a grouping of K records that you are told come from one device. Purity is the share of the group's records that are that device's; stride s means the group is every s-th record of the device.

| K | Grouping | Purity | Stride | Model | Setting | Cell | Rate | Chance | Decisions | Stability |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | given | 1 | 1 | fitted on 1 model run | W0 | R = 1 | 13.09% [12.58%, 13.57%] | 1.58% | 15,829 (2,072 right, 13,757 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 1 model run | W0 | R = 1 | 49.53% [48.40%, 50.57%] | 2.39% | 7,816 (3,871 right, 3,945 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 3 model runs | W0 | R = 1 | 13.24% [12.77%, 13.75%] | 1.53% | 15,829 (2,096 right, 13,733 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 3 model runs | W0 | R = 1 | 51.29% [50.17%, 52.40%] | 2.24% | 7,816 (4,009 right, 3,807 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 10 model runs | W0 | R = 1 | 13.32% [12.87%, 13.84%] | 1.46% | 15,829 (2,109 right, 13,720 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 10 model runs | W0 | R = 1 | 51.91% [50.79%, 53.08%] | 2.05% | 7,816 (4,057 right, 3,759 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 30 model runs | W0 | R = 1 | 13.18% [12.71%, 13.64%] | 1.43% | 15,829 (2,087 right, 13,742 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 30 model runs | W0 | R = 1 | 51.61% [50.49%, 52.74%] | 1.99% | 7,816 (4,034 right, 3,782 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W0 | R = 1 | 13.15% [12.66%, 13.62%] | 1.43% | 15,829 (2,082 right, 13,747 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W0 | R = 1 | 51.32% [50.25%, 52.44%] | 1.98% | 7,816 (4,011 right, 3,805 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 11.31% [10.86%, 11.78%] | 1.43% | 15,829 (1,790 right, 14,039 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W0 | R = 1 | 44.08% [43.04%, 45.17%] | 1.96% | 7,816 (3,445 right, 4,371 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 5.41% [5.05%, 5.76%] | 1.21% | 15,829 (856 right, 14,973 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W0 | R = 1 | 16.10% [15.35%, 16.96%] | 1.43% | 7,816 (1,258 right, 6,558 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 13.96% [13.46%, 14.45%] | 1.11% | 15,829 (2,209 right, 13,620 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W0 | R = 1 | 52.89% [51.80%, 53.99%] | 1.22% | 7,816 (4,134 right, 3,682 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 1 model run | W1 | R = 1 | 8.26% [5.00%, 11.94%] | 2.01% | 16,218 (1,339 right, 14,879 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 1 model run | W1 | R = 1 | 9.30% [5.38%, 13.50%] | 2.72% | 8,010 (745 right, 7,265 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 3 model runs | W1 | R = 1 | 8.26% [4.88%, 11.75%] | 1.96% | 16,218 (1,339 right, 14,879 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 3 model runs | W1 | R = 1 | 9.31% [5.38%, 13.43%] | 2.62% | 8,010 (746 right, 7,264 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 10 model runs | W1 | R = 1 | 8.29% [4.80%, 11.85%] | 1.89% | 16,218 (1,345 right, 14,873 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 10 model runs | W1 | R = 1 | 9.38% [5.49%, 13.48%] | 2.49% | 8,010 (751 right, 7,259 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | fitted on 30 model runs | W1 | R = 1 | 8.33% [5.09%, 11.91%] | 1.86% | 16,218 (1,351 right, 14,867 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | fitted on 30 model runs | W1 | R = 1 | 9.58% [5.61%, 13.99%] | 2.44% | 8,010 (767 right, 7,243 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W1 | R = 1 | 8.28% [4.73%, 11.96%] | 1.86% | 16,218 (1,343 right, 14,875 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 0: the repo's exact model (full set) | W1 | R = 1 | 9.66% [5.53%, 13.74%] | 2.43% | 8,010 (774 right, 7,236 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 8.10% [4.54%, 11.54%] | 1.85% | 16,218 (1,314 right, 14,904 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 1: every hold's mean x 0.75 or 1.25 | W1 | R = 1 | 9.01% [5.01%, 13.26%] | 2.42% | 8,010 (722 right, 7,288 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 7.41% [3.96%, 11.09%] | 1.59% | 16,218 (1,201 right, 15,017 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 2: every hold's mean x 0.5 or 2 | W1 | R = 1 | 7.68% [4.05%, 11.61%] | 1.95% | 8,010 (615 right, 7,395 wrong; 400 runs) | stable |
| 5 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 8.37% [4.91%, 11.83%] | 1.44% | 16,218 (1,358 right, 14,860 wrong; 400 runs) | stable |
| 10 | given | 1 | 1 | rung 3: one gamma density, no per-hop structure | W1 | R = 1 | 9.63% [5.63%, 13.76%] | 1.69% | 8,010 (771 right, 7,239 wrong; 400 runs) | stable |
