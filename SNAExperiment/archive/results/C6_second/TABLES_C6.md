# Experiment C6: the credential path and blind-issued one-time certificates

Chance is the expected accuracy of naming, for each decision, one candidate drawn uniformly from those the vantage finds feasible; zero when the truth is not feasible. Latency: the mean time from capture to posted record of each candidate in that cell.


## passive observer

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | observer | 100 | 20,147 | 5.25% [4.80%, 5.70%] | 1.47% | ×3.56 | +0.00 | 0.551 | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | observer | 100 | 20,147 | 5.25% [4.77%, 5.69%] | 1.47% | ×3.56 | +0.00 | 0.551 | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | observer | 100 | 20,147 | 5.25% [4.77%, 5.72%] | 1.47% | ×3.56 | +0.00 | 0.551 | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | observer | 100 | 20,147 | 5.25% [4.82%, 5.71%] | 1.47% | ×3.56 | +0.00 | 0.551 | yes | 10.50% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | observer | 100 | 61,672 | 3.16% [3.01%, 3.32%] | 0.73% | ×4.31 | +0.00 | 0.545 | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | observer | 100 | 61,672 | 3.16% [3.01%, 3.32%] | 0.73% | ×4.31 | +0.00 | 0.545 | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | observer | 100 | 61,672 | 3.16% [3.02%, 3.32%] | 0.73% | ×4.31 | +0.00 | 0.545 | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | observer | 100 | 61,672 | 3.16% [3.01%, 3.31%] | 0.73% | ×4.31 | +0.00 | 0.545 | yes | 5.33% |

## first relay

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | first_hop | 100 | 402,940 | 5.27% [4.84%, 5.71%] | 1.47% | ×3.57 | +0.02 | 0.552 | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | first_hop | 100 | 402,940 | 5.27% [4.82%, 5.71%] | 1.47% | ×3.57 | +0.02 | 0.552 | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | first_hop | 100 | 402,940 | 5.27% [4.80%, 5.70%] | 1.47% | ×3.57 | +0.02 | 0.552 | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | first_hop | 100 | 402,940 | 5.27% [4.83%, 5.72%] | 1.47% | ×3.57 | +0.02 | 0.552 | yes | 10.50% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | first_hop | 100 | 1,233,440 | 3.16% [3.01%, 3.29%] | 0.73% | ×4.31 | -0.01 | 0.547 | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | first_hop | 100 | 1,233,440 | 3.16% [3.01%, 3.31%] | 0.73% | ×4.31 | -0.01 | 0.547 | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | first_hop | 100 | 1,233,440 | 3.16% [3.01%, 3.31%] | 0.73% | ×4.31 | -0.01 | 0.547 | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | first_hop | 100 | 1,233,440 | 3.16% [3.01%, 3.30%] | 0.73% | ×4.31 | -0.01 | 0.547 | yes | 5.33% |

## destination

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | destination | 100 | 20,147 | 5.41% [4.98%, 5.85%] | 1.63% | ×3.31 | +0.16 | 0.561 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | destination | 100 | 20,147 | 5.41% [4.97%, 5.84%] | 1.63% | ×3.31 | +0.16 | 0.561 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | destination | 100 | 20,147 | 5.41% [4.97%, 5.85%] | 1.63% | ×3.31 | +0.16 | 0.561 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | destination | 100 | 20,147 | 5.41% [4.99%, 5.85%] | 1.63% | ×3.31 | +0.16 | 0.561 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | destination | 100 | 61,672 | 3.12% [2.97%, 3.26%] | 0.81% | ×3.83 | -0.04 | 0.553 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | destination | 100 | 61,672 | 3.12% [2.98%, 3.28%] | 0.81% | ×3.83 | -0.04 | 0.553 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | destination | 100 | 61,672 | 3.12% [2.98%, 3.26%] | 0.81% | ×3.83 | -0.04 | 0.553 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | destination | 100 | 61,672 | 3.12% [2.98%, 3.26%] | 0.81% | ×3.83 | -0.04 | 0.553 | yes | not applicable |

## destination_keyed

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | destination_keyed | 100 | 20,147 | 12.63% [11.74%, 13.51%] | 4.77% | ×2.65 | +7.39 | 0.615 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | destination_keyed | 100 | 20,147 | 12.63% [11.75%, 13.59%] | 4.77% | ×2.65 | +7.39 | 0.615 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | destination_keyed | 100 | 20,147 | 12.63% [11.76%, 13.55%] | 4.77% | ×2.65 | +7.39 | 0.615 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | destination_keyed | 100 | 20,147 | 12.63% [11.73%, 13.54%] | 4.77% | ×2.65 | +7.39 | 0.615 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | destination_keyed | 100 | 61,672 | 7.69% [7.46%, 7.92%] | 2.45% | ×3.14 | +4.52 | 0.621 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | destination_keyed | 100 | 61,672 | 7.69% [7.46%, 7.93%] | 2.45% | ×3.14 | +4.52 | 0.621 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | destination_keyed | 100 | 61,672 | 7.69% [7.45%, 7.92%] | 2.45% | ×3.14 | +4.52 | 0.621 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | destination_keyed | 100 | 61,672 | 7.69% [7.45%, 7.93%] | 2.45% | ×3.14 | +4.52 | 0.621 | yes | not applicable |

## first relay with the destination on its path

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | first_relay_with_destination | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +94.75 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | first_relay_with_destination | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +94.75 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | first_relay_with_destination | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +94.75 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | first_relay_with_destination | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +94.75 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | first_relay_with_destination | 100 | 61,672 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +96.84 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | first_relay_with_destination | 100 | 61,672 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +96.84 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | first_relay_with_destination | 100 | 61,672 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +96.84 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | first_relay_with_destination | 100 | 61,672 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +96.84 | — | no | not applicable |

## issuer_0

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0 [share 50%, all records] | 100 | 20,147 | 4.86% [3.83%, 5.86%] | 1.49% | ×3.27 | -0.39 | 0.513 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0 [share 50%, all records] | 100 | 20,147 | 3.16% [2.48%, 3.86%] | 1.00% | ×3.16 | -2.09 | 0.452 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0 [share 50%, all records] | 100 | 20,147 | 2.44% [1.91%, 3.04%] | 1.00% | ×2.44 | -2.81 | 0.563 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0 [share 50%, all records] | 100 | 20,147 | 2.12% [0.68%, 4.21%] | 1.00% | ×2.12 | -3.13 | 0.499 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0 [share 50%, its own devices] | 100 | 10,266 | 9.54% [8.75%, 10.37%] | 2.92% | ×3.27 | +4.34 | 0.561 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0 [share 50%, its own devices] | 100 | 10,266 | 6.20% [5.61%, 6.76%] | 1.96% | ×3.16 | +1.00 | 0.519 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0 [share 50%, its own devices] | 100 | 10,266 | 4.78% [4.30%, 5.38%] | 1.96% | ×2.44 | -0.41 | 0.587 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0 [share 50%, its own devices] | 100 | 10,266 | 4.16% [1.40%, 8.32%] | 1.96% | ×2.12 | -1.03 | 0.541 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0 [share 50%, other issuers' devices] | 100 | 9,881 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.30 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0 [share 50%, other issuers' devices] | 100 | 9,881 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.30 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0 [share 50%, other issuers' devices] | 100 | 9,881 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.30 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0 [share 50%, other issuers' devices] | 100 | 9,881 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.30 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0 [share 50%, all records] | 100 | 61,672 | 2.83% [2.69%, 2.97%] | 0.73% | ×3.86 | -0.33 | 0.560 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0 [share 50%, all records] | 100 | 61,672 | 1.71% [1.60%, 1.81%] | 0.49% | ×3.51 | -1.45 | 0.519 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0 [share 50%, all records] | 100 | 61,672 | 1.38% [1.29%, 1.47%] | 0.53% | ×2.61 | -1.79 | 0.557 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0 [share 50%, all records] | 100 | 61,672 | 0.92% [0.83%, 1.01%] | 0.52% | ×1.76 | -2.25 | 0.559 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0 [share 50%, its own devices] | 100 | 31,271 | 5.58% [5.30%, 5.86%] | 1.45% | ×3.86 | +2.35 | 0.575 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0 [share 50%, its own devices] | 100 | 31,271 | 3.37% [3.18%, 3.57%] | 0.96% | ×3.51 | +0.14 | 0.534 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0 [share 50%, its own devices] | 100 | 31,271 | 2.71% [2.53%, 2.91%] | 1.04% | ×2.61 | -0.52 | 0.562 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0 [share 50%, its own devices] | 100 | 31,271 | 1.81% [1.64%, 2.00%] | 1.03% | ×1.76 | -1.43 | 0.562 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0 [share 50%, other issuers' devices] | 100 | 30,401 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.09 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0 [share 50%, other issuers' devices] | 100 | 30,401 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.09 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0 [share 50%, other issuers' devices] | 100 | 30,401 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.09 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0 [share 50%, other issuers' devices] | 100 | 30,401 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.09 | — | no | not applicable |

## issuer_0_with_observer

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_observer [share 50%, all records] | 100 | 20,147 | 4.87% [3.86%, 5.94%] | 1.47% | ×3.31 | -0.38 | 0.556 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_observer [share 50%, all records] | 100 | 20,147 | 4.19% [3.45%, 4.97%] | 1.47% | ×2.85 | -1.05 | 0.545 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_observer [share 50%, all records] | 100 | 20,147 | 4.60% [4.19%, 5.02%] | 1.47% | ×3.12 | -0.65 | 0.527 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_observer [share 50%, all records] | 100 | 20,147 | 5.05% [4.63%, 5.47%] | 1.47% | ×3.43 | -0.19 | 0.539 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 10,266 | 9.55% [8.77%, 10.35%] | 1.47% | ×6.47 | +4.35 | 0.545 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 10,266 | 7.52% [6.81%, 8.29%] | 1.47% | ×5.10 | +2.33 | 0.569 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 10,266 | 5.82% [5.28%, 6.37%] | 1.47% | ×3.94 | +0.62 | 0.615 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 10,266 | 5.08% [4.51%, 5.71%] | 1.47% | ×3.44 | -0.12 | 0.562 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 9,881 | 0.01% [0.00%, 0.03%] | 1.47% | ×0.01 | -5.29 | 0.046 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 9,881 | 0.74% [0.52%, 0.98%] | 1.47% | ×0.50 | -4.56 | 0.177 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 9,881 | 3.33% [2.88%, 3.78%] | 1.47% | ×2.26 | -1.97 | 0.361 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 9,881 | 5.03% [4.45%, 5.59%] | 1.47% | ×3.42 | -0.27 | 0.515 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_observer [share 50%, all records] | 100 | 61,672 | 2.78% [2.64%, 2.92%] | 0.73% | ×3.79 | -0.39 | 0.547 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_observer [share 50%, all records] | 100 | 61,672 | 2.21% [2.09%, 2.33%] | 0.73% | ×3.01 | -0.96 | 0.536 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_observer [share 50%, all records] | 100 | 61,672 | 2.72% [2.58%, 2.87%] | 0.73% | ×3.72 | -0.44 | 0.511 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_observer [share 50%, all records] | 100 | 61,672 | 3.15% [3.01%, 3.30%] | 0.73% | ×4.30 | -0.01 | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 31,271 | 5.47% [5.19%, 5.74%] | 0.73% | ×7.47 | +2.24 | 0.546 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 31,271 | 4.30% [4.08%, 4.54%] | 0.73% | ×5.87 | +1.07 | 0.540 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 31,271 | 3.61% [3.37%, 3.88%] | 0.73% | ×4.93 | +0.38 | 0.573 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_observer [share 50%, its own devices] | 100 | 31,271 | 3.26% [3.03%, 3.49%] | 0.73% | ×4.44 | +0.02 | 0.559 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 30,401 | 0.00% [0.00%, 0.00%] | 0.73% | ×0.00 | -3.09 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 30,401 | 0.05% [0.02%, 0.08%] | 0.73% | ×0.07 | -3.04 | 0.075 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 30,401 | 1.81% [1.63%, 1.99%] | 0.73% | ×2.47 | -1.28 | 0.384 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_observer [share 50%, other issuers' devices] | 100 | 30,401 | 3.05% [2.83%, 3.29%] | 0.73% | ×4.16 | -0.04 | 0.530 | yes | not applicable |

## issuer_0_with_first_relay

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 20,147 | 4.86% [3.84%, 5.89%] | 1.47% | ×3.30 | -0.39 | 0.555 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 20,147 | 4.19% [3.41%, 5.02%] | 1.47% | ×2.84 | -1.06 | 0.547 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 20,147 | 4.63% [4.20%, 5.05%] | 1.47% | ×3.14 | -0.62 | 0.522 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 20,147 | 5.18% [4.76%, 5.61%] | 1.47% | ×3.52 | -0.06 | 0.535 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 10,266 | 9.52% [8.75%, 10.29%] | 1.47% | ×6.45 | +4.32 | 0.542 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 10,266 | 7.54% [6.78%, 8.35%] | 1.47% | ×5.11 | +2.35 | 0.570 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 10,266 | 5.82% [5.27%, 6.36%] | 1.47% | ×3.94 | +0.62 | 0.614 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 10,266 | 5.24% [4.57%, 5.90%] | 1.47% | ×3.55 | +0.05 | 0.561 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 9,881 | 0.02% [0.00%, 0.05%] | 1.47% | ×0.01 | -5.28 | 0.029 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 9,881 | 0.71% [0.50%, 0.96%] | 1.47% | ×0.48 | -4.59 | 0.181 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 9,881 | 3.39% [2.97%, 3.86%] | 1.47% | ×2.30 | -1.91 | 0.354 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 9,881 | 5.12% [4.57%, 5.68%] | 1.47% | ×3.48 | -0.18 | 0.507 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 61,672 | 2.76% [2.63%, 2.90%] | 0.73% | ×3.77 | -0.40 | 0.549 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 61,672 | 2.19% [2.07%, 2.31%] | 0.73% | ×2.98 | -0.98 | 0.539 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 61,672 | 2.72% [2.57%, 2.87%] | 0.73% | ×3.70 | -0.45 | 0.511 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_first_relay [share 50%, all records] | 100 | 61,672 | 3.17% [3.03%, 3.31%] | 0.73% | ×4.32 | +0.00 | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 31,271 | 5.45% [5.19%, 5.71%] | 0.73% | ×7.44 | +2.22 | 0.548 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 31,271 | 4.26% [4.03%, 4.51%] | 0.73% | ×5.81 | +1.03 | 0.543 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 31,271 | 3.62% [3.36%, 3.88%] | 0.73% | ×4.94 | +0.39 | 0.571 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_first_relay [share 50%, its own devices] | 100 | 31,271 | 3.29% [3.06%, 3.54%] | 0.73% | ×4.48 | +0.05 | 0.555 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 30,401 | 0.00% [0.00%, 0.00%] | 0.73% | ×0.00 | -3.09 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 30,401 | 0.05% [0.02%, 0.09%] | 0.73% | ×0.07 | -3.04 | 0.074 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 30,401 | 1.79% [1.61%, 1.96%] | 0.73% | ×2.44 | -1.31 | 0.385 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_first_relay [share 50%, other issuers' devices] | 100 | 30,401 | 3.05% [2.85%, 3.26%] | 0.73% | ×4.15 | -0.05 | 0.533 | yes | not applicable |

## issuer_0_with_destination

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_0_with_destination | 100 | 10,266 | 9.87% [9.13%, 10.65%] | 3.25% | ×3.04 | +4.68 | 0.550 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_0_with_destination | 100 | 10,266 | 8.09% [7.41%, 8.82%] | 3.23% | ×2.50 | +2.90 | 0.579 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_0_with_destination | 100 | 10,266 | 8.23% [7.57%, 8.92%] | 3.23% | ×2.55 | +3.04 | 0.551 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_0_with_destination | 100 | 10,266 | 9.01% [8.27%, 9.80%] | 3.23% | ×2.79 | +3.82 | 0.540 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_0_with_destination | 100 | 31,271 | 5.70% [5.43%, 5.97%] | 1.61% | ×3.53 | +2.47 | 0.557 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_0_with_destination | 100 | 31,271 | 4.41% [4.19%, 4.65%] | 1.61% | ×2.75 | +1.18 | 0.542 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_0_with_destination | 100 | 31,271 | 4.89% [4.62%, 5.16%] | 1.61% | ×3.05 | +1.66 | 0.537 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_0_with_destination | 100 | 31,271 | 5.55% [5.26%, 5.86%] | 1.61% | ×3.46 | +2.32 | 0.568 | yes | not applicable |

## issuer_1

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1 [share 30%, all records] | 100 | 20,147 | 4.23% [2.96%, 5.57%] | 1.49% | ×2.85 | -1.01 | 0.551 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1 [share 30%, all records] | 100 | 20,147 | 2.85% [1.97%, 3.79%] | 1.00% | ×2.86 | -2.39 | 0.539 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1 [share 30%, all records] | 100 | 20,147 | 2.25% [1.32%, 3.55%] | 1.00% | ×2.26 | -2.99 | 0.610 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1 [share 30%, all records] | 100 | 20,147 | 0.50% [0.33%, 0.68%] | 1.00% | ×0.50 | -4.75 | 0.589 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1 [share 30%, its own devices] | 100 | 6,052 | 14.09% [12.81%, 15.45%] | 4.95% | ×2.85 | +9.01 | 0.592 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1 [share 30%, its own devices] | 100 | 6,052 | 9.50% [8.59%, 10.46%] | 3.32% | ×2.86 | +4.41 | 0.559 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1 [share 30%, its own devices] | 100 | 6,052 | 7.50% [5.46%, 10.93%] | 3.32% | ×2.26 | +2.41 | 0.608 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1 [share 30%, its own devices] | 100 | 6,052 | 1.65% [1.38%, 1.96%] | 3.32% | ×0.50 | -3.44 | 0.598 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1 [share 30%, other issuers' devices] | 100 | 14,095 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.31 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1 [share 30%, other issuers' devices] | 100 | 14,095 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.31 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1 [share 30%, other issuers' devices] | 100 | 14,095 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.31 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1 [share 30%, other issuers' devices] | 100 | 14,095 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.31 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1 [share 30%, all records] | 100 | 61,672 | 2.48% [2.33%, 2.63%] | 0.73% | ×3.39 | -0.68 | 0.542 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1 [share 30%, all records] | 100 | 61,672 | 1.61% [1.50%, 1.72%] | 0.49% | ×3.29 | -1.55 | 0.517 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1 [share 30%, all records] | 100 | 61,672 | 1.28% [1.18%, 1.37%] | 0.53% | ×2.41 | -1.89 | 0.567 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1 [share 30%, all records] | 100 | 61,672 | 0.72% [0.63%, 0.83%] | 0.51% | ×1.43 | -2.44 | 0.540 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1 [share 30%, its own devices] | 100 | 18,476 | 8.28% [7.85%, 8.69%] | 2.44% | ×3.39 | +5.18 | 0.566 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1 [share 30%, its own devices] | 100 | 18,476 | 5.37% [5.03%, 5.71%] | 1.63% | ×3.29 | +2.27 | 0.538 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1 [share 30%, its own devices] | 100 | 18,476 | 4.26% [3.96%, 4.57%] | 1.77% | ×2.41 | +1.16 | 0.576 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1 [share 30%, its own devices] | 100 | 18,476 | 2.41% [2.07%, 2.73%] | 1.69% | ×1.43 | -0.69 | 0.547 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1 [share 30%, other issuers' devices] | 100 | 43,196 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.19 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1 [share 30%, other issuers' devices] | 100 | 43,196 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.19 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1 [share 30%, other issuers' devices] | 100 | 43,196 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.19 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1 [share 30%, other issuers' devices] | 100 | 43,196 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.19 | — | no | not applicable |

## issuer_1_with_observer

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_observer [share 30%, all records] | 100 | 20,147 | 4.18% [2.93%, 5.49%] | 1.47% | ×2.84 | -1.07 | 0.559 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_observer [share 30%, all records] | 100 | 20,147 | 3.96% [3.08%, 4.94%] | 1.47% | ×2.69 | -1.29 | 0.549 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_observer [share 30%, all records] | 100 | 20,147 | 4.61% [4.14%, 5.14%] | 1.47% | ×3.13 | -0.64 | 0.517 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_observer [share 30%, all records] | 100 | 20,147 | 5.10% [4.70%, 5.52%] | 1.47% | ×3.46 | -0.14 | 0.537 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 6,052 | 13.68% [12.50%, 14.95%] | 1.47% | ×9.28 | +8.59 | 0.556 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 6,052 | 10.62% [9.75%, 11.62%] | 1.47% | ×7.21 | +5.54 | 0.618 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 6,052 | 6.87% [5.99%, 7.74%] | 1.47% | ×4.66 | +1.78 | 0.662 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 6,052 | 5.62% [4.86%, 6.38%] | 1.47% | ×3.81 | +0.53 | 0.598 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 14,095 | 0.10% [0.05%, 0.16%] | 1.47% | ×0.07 | -5.21 | 0.103 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 14,095 | 1.10% [0.86%, 1.37%] | 1.47% | ×0.75 | -4.21 | 0.227 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 14,095 | 3.64% [3.18%, 4.11%] | 1.47% | ×2.47 | -1.67 | 0.398 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 14,095 | 4.88% [4.40%, 5.37%] | 1.47% | ×3.31 | -0.43 | 0.507 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_observer [share 30%, all records] | 100 | 61,672 | 2.42% [2.28%, 2.57%] | 0.73% | ×3.30 | -0.74 | 0.557 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_observer [share 30%, all records] | 100 | 61,672 | 2.04% [1.93%, 2.16%] | 0.73% | ×2.79 | -1.12 | 0.544 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_observer [share 30%, all records] | 100 | 61,672 | 2.85% [2.70%, 3.00%] | 0.73% | ×3.89 | -0.31 | 0.516 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_observer [share 30%, all records] | 100 | 61,672 | 3.15% [3.00%, 3.31%] | 0.73% | ×4.30 | -0.01 | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 18,476 | 8.07% [7.67%, 8.48%] | 0.73% | ×11.01 | +4.97 | 0.553 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 18,476 | 6.21% [5.88%, 6.53%] | 0.73% | ×8.47 | +3.11 | 0.577 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 18,476 | 4.19% [3.85%, 4.54%] | 0.73% | ×5.72 | +1.09 | 0.614 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_observer [share 30%, its own devices] | 100 | 18,476 | 3.14% [2.83%, 3.44%] | 0.73% | ×4.28 | +0.04 | 0.549 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 43,196 | 0.01% [0.00%, 0.01%] | 0.73% | ×0.01 | -3.18 | 0.043 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 43,196 | 0.26% [0.19%, 0.33%] | 0.73% | ×0.36 | -2.93 | 0.127 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 43,196 | 2.27% [2.10%, 2.45%] | 0.73% | ×3.10 | -0.92 | 0.437 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_observer [share 30%, other issuers' devices] | 100 | 43,196 | 3.16% [2.97%, 3.34%] | 0.73% | ×4.31 | -0.03 | 0.543 | yes | not applicable |

## issuer_1_with_first_relay

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 20,147 | 4.18% [2.98%, 5.43%] | 1.47% | ×2.84 | -1.07 | 0.563 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 20,147 | 4.02% [3.08%, 4.98%] | 1.47% | ×2.73 | -1.23 | 0.547 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 20,147 | 4.68% [4.17%, 5.21%] | 1.47% | ×3.18 | -0.57 | 0.516 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 20,147 | 5.15% [4.72%, 5.56%] | 1.47% | ×3.50 | -0.09 | 0.536 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 6,052 | 13.63% [12.38%, 14.96%] | 1.47% | ×9.25 | +8.54 | 0.562 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 6,052 | 10.67% [9.73%, 11.73%] | 1.47% | ×7.24 | +5.58 | 0.619 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 6,052 | 6.82% [5.99%, 7.65%] | 1.47% | ×4.63 | +1.73 | 0.662 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 6,052 | 5.60% [4.84%, 6.35%] | 1.47% | ×3.80 | +0.51 | 0.594 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 14,095 | 0.12% [0.06%, 0.18%] | 1.47% | ×0.08 | -5.19 | 0.106 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 14,095 | 1.16% [0.90%, 1.44%] | 1.47% | ×0.79 | -4.16 | 0.228 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 14,095 | 3.76% [3.32%, 4.25%] | 1.47% | ×2.55 | -1.55 | 0.401 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 14,095 | 4.96% [4.45%, 5.49%] | 1.47% | ×3.37 | -0.35 | 0.507 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 61,672 | 2.44% [2.29%, 2.58%] | 0.73% | ×3.32 | -0.73 | 0.554 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 61,672 | 2.06% [1.95%, 2.17%] | 0.73% | ×2.81 | -1.10 | 0.541 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 61,672 | 2.86% [2.71%, 3.01%] | 0.73% | ×3.91 | -0.30 | 0.519 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_first_relay [share 30%, all records] | 100 | 61,672 | 3.15% [3.00%, 3.29%] | 0.73% | ×4.29 | -0.02 | 0.547 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 18,476 | 8.12% [7.70%, 8.53%] | 0.73% | ×11.08 | +5.02 | 0.550 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 18,476 | 6.27% [5.94%, 6.61%] | 0.73% | ×8.55 | +3.17 | 0.574 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 18,476 | 4.18% [3.85%, 4.53%] | 0.73% | ×5.71 | +1.08 | 0.619 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_first_relay [share 30%, its own devices] | 100 | 18,476 | 3.07% [2.78%, 3.39%] | 0.73% | ×4.19 | -0.03 | 0.552 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 43,196 | 0.01% [0.00%, 0.02%] | 0.73% | ×0.01 | -3.18 | 0.044 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 43,196 | 0.26% [0.19%, 0.33%] | 0.73% | ×0.35 | -2.93 | 0.131 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 43,196 | 2.30% [2.14%, 2.47%] | 0.73% | ×3.13 | -0.89 | 0.439 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_first_relay [share 30%, other issuers' devices] | 100 | 43,196 | 3.18% [3.00%, 3.35%] | 0.73% | ×4.33 | -0.01 | 0.544 | yes | not applicable |

## issuer_1_with_destination

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_1_with_destination | 100 | 6,052 | 14.06% [12.86%, 15.35%] | 5.52% | ×2.55 | +8.97 | 0.590 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_1_with_destination | 100 | 6,052 | 12.84% [11.79%, 13.99%] | 5.49% | ×2.34 | +7.75 | 0.591 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_1_with_destination | 100 | 6,052 | 12.82% [11.73%, 13.94%] | 5.49% | ×2.33 | +7.73 | 0.573 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_1_with_destination | 100 | 6,052 | 14.13% [12.99%, 15.30%] | 5.49% | ×2.57 | +9.04 | 0.558 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_1_with_destination | 100 | 18,476 | 8.18% [7.75%, 8.61%] | 2.73% | ×3.00 | +5.08 | 0.575 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_1_with_destination | 100 | 18,476 | 6.54% [6.20%, 6.89%] | 2.71% | ×2.41 | +3.44 | 0.587 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_1_with_destination | 100 | 18,476 | 7.54% [7.15%, 7.95%] | 2.71% | ×2.78 | +4.44 | 0.552 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_1_with_destination | 100 | 18,476 | 8.21% [7.73%, 8.67%] | 2.71% | ×3.03 | +5.10 | 0.580 | yes | not applicable |

## issuer_2

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2 [share 20%, all records] | 100 | 20,147 | 3.52% [2.16%, 5.07%] | 1.33% | ×2.65 | -1.72 | 0.522 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2 [share 20%, all records] | 100 | 20,147 | 2.52% [1.51%, 3.59%] | 0.90% | ×2.78 | -2.73 | 0.542 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2 [share 20%, all records] | 100 | 20,147 | 1.72% [0.83%, 3.01%] | 0.90% | ×1.90 | -3.53 | 0.589 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2 [share 20%, all records] | 100 | 20,147 | 1.15% [0.17%, 3.05%] | 0.90% | ×1.27 | -4.09 | 0.351 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2 [share 20%, its own devices] | 100 | 3,829 | 18.54% [16.85%, 20.16%] | 7.01% | ×2.65 | +12.90 | 0.602 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2 [share 20%, its own devices] | 100 | 3,829 | 13.24% [12.01%, 14.59%] | 4.75% | ×2.78 | +7.60 | 0.576 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2 [share 20%, its own devices] | 100 | 3,829 | 9.04% [6.08%, 13.95%] | 4.75% | ×1.90 | +3.40 | 0.617 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2 [share 20%, its own devices] | 100 | 3,829 | 6.06% [1.15%, 15.59%] | 4.75% | ×1.27 | +0.42 | 0.293 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2 [share 20%, other issuers' devices] | 100 | 16,318 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.15 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2 [share 20%, other issuers' devices] | 100 | 16,318 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.15 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2 [share 20%, other issuers' devices] | 100 | 16,318 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.15 | — | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2 [share 20%, other issuers' devices] | 100 | 16,318 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -5.15 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2 [share 20%, all records] | 100 | 61,672 | 2.34% [2.19%, 2.48%] | 0.74% | ×3.16 | -0.83 | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2 [share 20%, all records] | 100 | 61,672 | 1.47% [1.36%, 1.59%] | 0.49% | ×3.01 | -1.69 | 0.528 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2 [share 20%, all records] | 100 | 61,672 | 1.05% [0.96%, 1.14%] | 0.55% | ×1.89 | -2.11 | 0.584 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2 [share 20%, all records] | 100 | 61,672 | 0.68% [0.58%, 0.78%] | 0.59% | ×1.15 | -2.48 | 0.540 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2 [share 20%, its own devices] | 100 | 11,925 | 12.09% [11.44%, 12.75%] | 3.82% | ×3.16 | +9.01 | 0.586 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2 [share 20%, its own devices] | 100 | 11,925 | 7.62% [7.08%, 8.18%] | 2.53% | ×3.01 | +4.55 | 0.560 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2 [share 20%, its own devices] | 100 | 11,925 | 5.43% [5.00%, 5.85%] | 2.87% | ×1.89 | +2.35 | 0.588 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2 [share 20%, its own devices] | 100 | 11,925 | 3.54% [3.00%, 4.08%] | 3.07% | ×1.15 | +0.46 | 0.555 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2 [share 20%, other issuers' devices] | 100 | 49,747 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.18 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2 [share 20%, other issuers' devices] | 100 | 49,747 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.18 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2 [share 20%, other issuers' devices] | 100 | 49,747 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.18 | — | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2 [share 20%, other issuers' devices] | 100 | 49,747 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -3.18 | — | no | not applicable |

## issuer_2_with_observer

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_observer [share 20%, all records] | 100 | 20,147 | 3.76% [2.44%, 5.26%] | 1.47% | ×2.55 | -1.49 | 0.560 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_observer [share 20%, all records] | 100 | 20,147 | 4.06% [3.19%, 4.96%] | 1.47% | ×2.76 | -1.19 | 0.533 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_observer [share 20%, all records] | 100 | 20,147 | 4.82% [4.34%, 5.31%] | 1.47% | ×3.28 | -0.42 | 0.527 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_observer [share 20%, all records] | 100 | 20,147 | 5.09% [4.64%, 5.51%] | 1.47% | ×3.45 | -0.16 | 0.534 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 3,829 | 18.02% [16.46%, 19.67%] | 1.47% | ×12.27 | +12.38 | 0.575 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 3,829 | 13.35% [12.50%, 14.23%] | 1.47% | ×9.09 | +7.70 | 0.661 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 3,829 | 7.47% [6.72%, 8.26%] | 1.47% | ×5.09 | +1.83 | 0.676 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 3,829 | 6.03% [5.08%, 6.93%] | 1.47% | ×4.11 | +0.39 | 0.567 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 16,318 | 0.41% [0.29%, 0.55%] | 1.47% | ×0.28 | -4.74 | 0.128 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 16,318 | 1.88% [1.59%, 2.20%] | 1.47% | ×1.28 | -3.27 | 0.355 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 16,318 | 4.20% [3.75%, 4.67%] | 1.47% | ×2.85 | -0.95 | 0.463 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 16,318 | 4.87% [4.39%, 5.35%] | 1.47% | ×3.30 | -0.29 | 0.524 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_observer [share 20%, all records] | 100 | 61,672 | 2.23% [2.11%, 2.36%] | 0.73% | ×3.04 | -0.94 | 0.563 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_observer [share 20%, all records] | 100 | 61,672 | 2.12% [2.01%, 2.25%] | 0.73% | ×2.90 | -1.04 | 0.496 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_observer [share 20%, all records] | 100 | 61,672 | 2.97% [2.82%, 3.12%] | 0.73% | ×4.05 | -0.19 | 0.536 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_observer [share 20%, all records] | 100 | 61,672 | 3.16% [3.01%, 3.32%] | 0.73% | ×4.31 | -0.01 | 0.547 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 11,925 | 11.33% [10.71%, 11.96%] | 0.73% | ×15.45 | +8.25 | 0.555 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 11,925 | 8.54% [8.05%, 9.06%] | 0.73% | ×11.64 | +5.46 | 0.570 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 11,925 | 4.47% [4.05%, 4.93%] | 0.73% | ×6.09 | +1.39 | 0.660 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_observer [share 20%, its own devices] | 100 | 11,925 | 3.12% [2.72%, 3.55%] | 0.73% | ×4.25 | +0.04 | 0.526 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 49,747 | 0.05% [0.02%, 0.07%] | 0.73% | ×0.06 | -3.14 | 0.040 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 49,747 | 0.59% [0.50%, 0.68%] | 0.73% | ×0.80 | -2.60 | 0.184 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 49,747 | 2.61% [2.44%, 2.78%] | 0.73% | ×3.56 | -0.57 | 0.484 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_observer [share 20%, other issuers' devices] | 100 | 49,747 | 3.17% [2.98%, 3.35%] | 0.73% | ×4.32 | -0.02 | 0.552 | yes | not applicable |

## issuer_2_with_first_relay

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 20,147 | 3.78% [2.51%, 5.20%] | 1.47% | ×2.57 | -1.46 | 0.559 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 20,147 | 4.07% [3.14%, 5.02%] | 1.47% | ×2.76 | -1.18 | 0.531 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 20,147 | 4.90% [4.41%, 5.38%] | 1.47% | ×3.33 | -0.35 | 0.527 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 20,147 | 5.17% [4.71%, 5.65%] | 1.47% | ×3.51 | -0.07 | 0.533 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 3,829 | 18.10% [16.40%, 19.85%] | 1.47% | ×12.32 | +12.46 | 0.574 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 3,829 | 13.32% [12.39%, 14.23%] | 1.47% | ×9.07 | +7.68 | 0.657 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 3,829 | 7.31% [6.57%, 8.06%] | 1.47% | ×4.98 | +1.67 | 0.676 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 3,829 | 5.93% [5.09%, 6.74%] | 1.47% | ×4.04 | +0.29 | 0.567 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 16,318 | 0.42% [0.29%, 0.57%] | 1.47% | ×0.29 | -4.73 | 0.205 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 16,318 | 1.89% [1.61%, 2.22%] | 1.47% | ×1.28 | -3.26 | 0.361 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 16,318 | 4.33% [3.86%, 4.83%] | 1.47% | ×2.94 | -0.82 | 0.467 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 16,318 | 4.99% [4.46%, 5.52%] | 1.47% | ×3.39 | -0.16 | 0.524 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 61,672 | 2.21% [2.08%, 2.34%] | 0.73% | ×3.02 | -0.95 | 0.567 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 61,672 | 2.13% [2.00%, 2.25%] | 0.73% | ×2.90 | -1.04 | 0.495 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 61,672 | 2.95% [2.81%, 3.09%] | 0.73% | ×4.02 | -0.22 | 0.538 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_first_relay [share 20%, all records] | 100 | 61,672 | 3.15% [3.02%, 3.29%] | 0.73% | ×4.30 | -0.01 | 0.548 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 11,925 | 11.26% [10.65%, 11.91%] | 0.73% | ×15.35 | +8.18 | 0.558 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 11,925 | 8.58% [8.05%, 9.13%] | 0.73% | ×11.70 | +5.50 | 0.567 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 11,925 | 4.44% [3.99%, 4.92%] | 0.73% | ×6.06 | +1.37 | 0.661 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_first_relay [share 20%, its own devices] | 100 | 11,925 | 3.15% [2.76%, 3.57%] | 0.73% | ×4.30 | +0.08 | 0.533 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 49,747 | 0.04% [0.02%, 0.07%] | 0.73% | ×0.06 | -3.14 | 0.042 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 49,747 | 0.58% [0.49%, 0.67%] | 0.73% | ×0.79 | -2.61 | 0.186 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 49,747 | 2.59% [2.43%, 2.74%] | 0.73% | ×3.53 | -0.60 | 0.487 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_first_relay [share 20%, other issuers' devices] | 100 | 49,747 | 3.15% [2.99%, 3.32%] | 0.73% | ×4.30 | -0.03 | 0.551 | yes | not applicable |

## issuer_2_with_destination

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | issuer_2_with_destination | 100 | 3,829 | 19.01% [17.33%, 20.65%] | 7.80% | ×2.44 | +13.37 | 0.599 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | issuer_2_with_destination | 100 | 3,829 | 16.82% [15.72%, 17.84%] | 7.76% | ×2.17 | +11.18 | 0.605 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | issuer_2_with_destination | 100 | 3,829 | 16.69% [15.08%, 18.22%] | 7.76% | ×2.15 | +11.05 | 0.596 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | issuer_2_with_destination | 100 | 3,829 | 18.05% [16.88%, 19.19%] | 7.76% | ×2.33 | +12.41 | 0.589 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | issuer_2_with_destination | 100 | 11,925 | 11.97% [11.28%, 12.69%] | 4.28% | ×2.80 | +8.89 | 0.583 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | issuer_2_with_destination | 100 | 11,925 | 9.84% [9.32%, 10.42%] | 4.26% | ×2.31 | +6.77 | 0.566 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | issuer_2_with_destination | 100 | 11,925 | 11.29% [10.68%, 11.96%] | 4.26% | ×2.65 | +8.21 | 0.571 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | issuer_2_with_destination | 100 | 11,925 | 12.25% [11.55%, 12.94%] | 4.26% | ×2.88 | +9.17 | 0.586 | yes | not applicable |

## ceiling

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | ceiling | 100 | 20,147 | 10.49% [10.06%, 10.94%] | 9.62% | ×1.09 | — | — | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | ceiling | 100 | 20,147 | 10.49% [10.03%, 10.91%] | 9.62% | ×1.09 | — | — | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | ceiling | 100 | 20,147 | 10.49% [10.03%, 10.94%] | 9.62% | ×1.09 | — | — | yes | 10.50% |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | ceiling | 100 | 20,147 | 10.49% [10.03%, 10.91%] | 9.62% | ×1.09 | — | — | yes | 10.50% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | ceiling | 100 | 61,672 | 5.39% [5.20%, 5.58%] | 4.87% | ×1.11 | — | — | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | ceiling | 100 | 61,672 | 5.39% [5.21%, 5.58%] | 4.87% | ×1.11 | — | — | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | ceiling | 100 | 61,672 | 5.39% [5.20%, 5.58%] | 4.87% | ×1.11 | — | — | yes | 5.33% |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | ceiling | 100 | 61,672 | 5.39% [5.19%, 5.59%] | 4.87% | ×1.11 | — | — | yes | 5.33% |

## K records, K = 1

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | K records, K = 1 | 100 | 20,147 | 5.25% [4.78%, 5.71%] | 1.47% | ×3.56 | — | 0.551 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | K records, K = 1 | 100 | 20,147 | 5.25% [4.78%, 5.69%] | 1.47% | ×3.56 | — | 0.551 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | K records, K = 1 | 100 | 20,147 | 5.25% [4.78%, 5.69%] | 1.47% | ×3.56 | — | 0.551 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | K records, K = 1 | 100 | 20,147 | 5.25% [4.79%, 5.69%] | 1.47% | ×3.56 | — | 0.551 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | K records, K = 1 | 100 | 61,672 | 3.16% [3.01%, 3.31%] | 0.73% | ×4.31 | — | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | K records, K = 1 | 100 | 61,672 | 3.16% [3.01%, 3.31%] | 0.73% | ×4.31 | — | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | K records, K = 1 | 100 | 61,672 | 3.16% [3.01%, 3.32%] | 0.73% | ×4.31 | — | 0.545 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | K records, K = 1 | 100 | 61,672 | 3.16% [3.01%, 3.32%] | 0.73% | ×4.31 | — | 0.545 | yes | not applicable |

## K records, K = 2

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | K records, K = 2 | 100 | 10,049 | 7.30% [6.72%, 7.90%] | 1.92% | ×3.81 | — | 0.541 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | K records, K = 2 | 100 | 10,049 | 7.30% [6.76%, 7.90%] | 1.92% | ×3.81 | — | 0.541 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | K records, K = 2 | 100 | 10,049 | 7.30% [6.72%, 7.85%] | 1.92% | ×3.81 | — | 0.541 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | K records, K = 2 | 100 | 10,049 | 7.30% [6.75%, 7.89%] | 1.92% | ×3.81 | — | 0.541 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | K records, K = 2 | 100 | 28,280 | 4.39% [4.17%, 4.61%] | 0.95% | ×4.60 | — | 0.510 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | K records, K = 2 | 100 | 28,280 | 4.39% [4.16%, 4.62%] | 0.95% | ×4.60 | — | 0.510 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | K records, K = 2 | 100 | 28,280 | 4.39% [4.16%, 4.62%] | 0.95% | ×4.60 | — | 0.510 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | K records, K = 2 | 100 | 28,280 | 4.39% [4.16%, 4.63%] | 0.95% | ×4.60 | — | 0.510 | yes | not applicable |

## K records, K = 3

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | K records, K = 3 | 100 | 6,683 | 11.31% [10.42%, 12.19%] | 2.51% | ×4.50 | — | 0.523 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | K records, K = 3 | 100 | 6,683 | 11.31% [10.45%, 12.25%] | 2.51% | ×4.50 | — | 0.523 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | K records, K = 3 | 100 | 6,683 | 11.31% [10.39%, 12.17%] | 2.51% | ×4.50 | — | 0.523 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | K records, K = 3 | 100 | 6,683 | 11.31% [10.44%, 12.22%] | 2.51% | ×4.50 | — | 0.523 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | K records, K = 3 | 100 | 17,140 | 7.01% [6.62%, 7.41%] | 1.25% | ×5.63 | — | 0.504 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | K records, K = 3 | 100 | 17,140 | 7.01% [6.62%, 7.43%] | 1.25% | ×5.63 | — | 0.504 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | K records, K = 3 | 100 | 17,140 | 7.01% [6.59%, 7.46%] | 1.25% | ×5.63 | — | 0.504 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | K records, K = 3 | 100 | 17,140 | 7.01% [6.61%, 7.44%] | 1.25% | ×5.63 | — | 0.504 | yes | not applicable |

## K records, K = 5

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | K records, K = 5 | 100 | 3,992 | 29.46% [27.87%, 31.04%] | 4.37% | ×6.74 | — | 0.580 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | K records, K = 5 | 100 | 3,992 | 29.46% [27.93%, 31.10%] | 4.37% | ×6.74 | — | 0.580 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | K records, K = 5 | 100 | 3,992 | 29.46% [27.82%, 31.04%] | 4.37% | ×6.74 | — | 0.580 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | K records, K = 5 | 100 | 3,992 | 29.46% [27.79%, 31.10%] | 4.37% | ×6.74 | — | 0.580 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 1 | 484 s | K records, K = 5 | 100 | 8,202 | 21.02% [20.05%, 22.05%] | 2.09% | ×10.08 | — | 0.556 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 5 | 484 s | K records, K = 5 | 100 | 8,202 | 21.02% [20.08%, 22.03%] | 2.09% | ×10.08 | — | 0.556 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 20 | 484 s | K records, K = 5 | 100 | 8,202 | 21.02% [20.02%, 22.05%] | 2.09% | ×10.08 | — | 0.556 | yes | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural, batch 100 | 484 s | K records, K = 5 | 100 | 8,202 | 21.02% [19.99%, 21.98%] | 2.09% | ×10.08 | — | 0.556 | yes | not applicable |

## K records, K = 10

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | K records, K = 10 | 100 | 1,973 | 81.25% [79.44%, 82.99%] | 17.15% | ×4.74 | — | 0.815 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | K records, K = 10 | 100 | 1,973 | 81.25% [79.47%, 83.01%] | 17.15% | ×4.74 | — | 0.815 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | K records, K = 10 | 100 | 1,973 | 81.25% [79.35%, 83.06%] | 17.15% | ×4.74 | — | 0.815 | yes | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | K records, K = 10 | 100 | 1,973 | 81.25% [79.46%, 82.96%] | 17.15% | ×4.74 | — | 0.815 | yes | not applicable |

## K records, K = 20

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural, batch 1 | 481 s | K records, K = 20 | 100 | 962 | 99.69% [99.28%, 100.00%] | 79.57% | ×1.25 | — | 0.999 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 5 | 481 s | K records, K = 20 | 100 | 962 | 99.69% [99.28%, 100.00%] | 79.57% | ×1.25 | — | 0.999 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 20 | 481 s | K records, K = 20 | 100 | 962 | 99.69% [99.28%, 100.00%] | 79.57% | ×1.25 | — | 0.999 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural, batch 100 | 481 s | K records, K = 20 | 100 | 962 | 99.69% [99.28%, 100.00%] | 79.57% | ×1.25 | — | 0.999 | no | not applicable |

## destination that delays: observer

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | delay1800 | credential path | — | observer [all records] | 100 | 20,776 | 4.31% [3.87%, 4.79%] | 1.10% | ×3.90 | +0.00 | 0.533 | yes | 10.50% |
| R1 | delay1800 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 20,777 | 5.37% [5.01%, 5.74%] | 1.45% | ×3.71 | +0.00 | 0.562 | yes | 10.50% |
| R1 | delay1800 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 20,761 | 5.28% [4.95%, 5.63%] | 1.45% | ×3.63 | +0.00 | 0.551 | yes | 10.50% |
| R1 | delay1800 | credential path | — | observer [other records] | 100 | 18,371 | 4.72% [4.21%, 5.23%] | 1.11% | ×4.24 | +0.00 | 0.566 | yes | not applicable |
| R1 | delay1800 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 19,704 | 5.60% [5.22%, 6.00%] | 1.47% | ×3.80 | +0.00 | 0.562 | yes | not applicable |
| R1 | delay1800 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 19,684 | 5.55% [5.18%, 5.94%] | 1.48% | ×3.75 | +0.00 | 0.551 | yes | not applicable |
| R1 | delay1800 | credential path | — | observer [records the node delayed] | 100 | 2,405 | 1.12% [0.71%, 1.57%] | 1.03% | ×1.09 | +0.00 | 0.449 | no | not applicable |
| R1 | delay1800 | blind-issued one-time certificates, natural | — | observer [records the node delayed] | 100 | 1,073 | 1.12% [0.48%, 1.83%] | 0.97% | ×1.15 | +0.00 | 0.512 | no | not applicable |
| R1 | delay1800 | blind-issued one-time certificates, lengthened hold | — | observer [records the node delayed] | 100 | 1,077 | 0.28% [0.00%, 0.63%] | 0.97% | ×0.29 | +0.00 | 0.803 | no | not applicable |
| R1 | delay600 | credential path | — | observer [all records] | 100 | 20,776 | 4.48% [4.02%, 4.97%] | 1.11% | ×4.02 | +0.00 | 0.566 | yes | 10.50% |
| R1 | delay600 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 20,777 | 5.41% [5.04%, 5.79%] | 1.47% | ×3.68 | +0.00 | 0.560 | yes | 10.50% |
| R1 | delay600 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 20,761 | 5.34% [4.96%, 5.71%] | 1.47% | ×3.62 | +0.00 | 0.551 | yes | 10.50% |
| R1 | delay600 | credential path | — | observer [other records] | 100 | 18,371 | 4.72% [4.21%, 5.27%] | 1.11% | ×4.24 | +0.00 | 0.566 | yes | not applicable |
| R1 | delay600 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 19,704 | 5.60% [5.23%, 5.98%] | 1.47% | ×3.80 | +0.00 | 0.562 | yes | not applicable |
| R1 | delay600 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 19,684 | 5.55% [5.18%, 5.94%] | 1.48% | ×3.75 | +0.00 | 0.551 | yes | not applicable |
| R1 | delay600 | credential path | — | observer [records the node delayed] | 100 | 2,405 | 2.58% [1.89%, 3.31%] | 1.11% | ×2.31 | +0.00 | 0.572 | yes | not applicable |
| R1 | delay600 | blind-issued one-time certificates, natural | — | observer [records the node delayed] | 100 | 1,073 | 1.96% [1.23%, 2.75%] | 1.39% | ×1.41 | +0.00 | 0.487 | no | not applicable |
| R1 | delay600 | blind-issued one-time certificates, lengthened hold | — | observer [records the node delayed] | 100 | 1,077 | 1.39% [0.77%, 2.09%] | 1.36% | ×1.02 | +0.00 | 0.658 | no | not applicable |
| R100 | delay1800 | credential path | — | observer [all records] | 100 | 2,065,698 | 2.30% [2.28%, 2.33%] | 0.55% | ×4.22 | +0.00 | 0.541 | yes | 5.33% |
| R100 | delay1800 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 2,065,717 | 2.86% [2.83%, 2.88%] | 0.72% | ×3.96 | +0.00 | 0.548 | yes | 5.33% |
| R100 | delay1800 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 2,065,538 | 2.83% [2.81%, 2.86%] | 0.72% | ×3.91 | +0.00 | 0.546 | yes | 5.33% |
| R100 | delay1800 | credential path | — | observer [other records] | 100 | 1,822,318 | 2.55% [2.52%, 2.57%] | 0.55% | ×4.62 | +0.00 | 0.544 | yes | not applicable |
| R100 | delay1800 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 1,962,103 | 2.98% [2.96%, 3.01%] | 0.73% | ×4.06 | +0.00 | 0.549 | yes | not applicable |
| R100 | delay1800 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 1,961,956 | 2.96% [2.93%, 2.98%] | 0.74% | ×4.01 | +0.00 | 0.546 | yes | not applicable |
| R100 | delay1800 | credential path | — | observer [records the node delayed] | 100 | 243,380 | 0.49% [0.46%, 0.52%] | 0.51% | ×0.96 | +0.00 | 0.495 | yes | not applicable |
| R100 | delay1800 | blind-issued one-time certificates, natural | — | observer [records the node delayed] | 100 | 103,614 | 0.53% [0.48%, 0.57%] | 0.49% | ×1.08 | +0.00 | 0.486 | yes | not applicable |
| R100 | delay1800 | blind-issued one-time certificates, lengthened hold | — | observer [records the node delayed] | 100 | 103,582 | 0.49% [0.45%, 0.53%] | 0.48% | ×1.00 | +0.00 | 0.496 | yes | not applicable |
| R100 | delay600 | credential path | — | observer [all records] | 100 | 2,065,698 | 2.41% [2.38%, 2.43%] | 0.55% | ×4.38 | +0.00 | 0.542 | yes | 5.33% |
| R100 | delay600 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 2,065,717 | 2.87% [2.84%, 2.89%] | 0.73% | ×3.92 | +0.00 | 0.548 | yes | 5.33% |
| R100 | delay600 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 2,065,538 | 2.85% [2.82%, 2.87%] | 0.73% | ×3.88 | +0.00 | 0.546 | yes | 5.33% |
| R100 | delay600 | credential path | — | observer [other records] | 100 | 1,822,318 | 2.55% [2.52%, 2.57%] | 0.55% | ×4.62 | +0.00 | 0.544 | yes | not applicable |
| R100 | delay600 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 1,962,103 | 2.98% [2.96%, 3.00%] | 0.73% | ×4.06 | +0.00 | 0.549 | yes | not applicable |
| R100 | delay600 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 1,961,956 | 2.96% [2.93%, 2.99%] | 0.74% | ×4.01 | +0.00 | 0.546 | yes | not applicable |
| R100 | delay600 | credential path | — | observer [records the node delayed] | 100 | 243,380 | 1.38% [1.33%, 1.43%] | 0.55% | ×2.50 | +0.00 | 0.525 | yes | not applicable |
| R100 | delay600 | blind-issued one-time certificates, natural | — | observer [records the node delayed] | 100 | 103,614 | 0.74% [0.69%, 0.79%] | 0.68% | ×1.08 | +0.00 | 0.496 | yes | not applicable |
| R100 | delay600 | blind-issued one-time certificates, lengthened hold | — | observer [records the node delayed] | 100 | 103,582 | 0.74% [0.69%, 0.78%] | 0.69% | ×1.07 | +0.00 | 0.509 | yes | not applicable |

## destination that delays: delaying_destination

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | delay1800 | credential path | — | delaying_destination | 100 | 2,405 | 5.41% [4.35%, 6.46%] | 1.14% | ×4.74 | +4.28 | 0.515 | yes | not applicable |
| R1 | delay1800 | blind-issued one-time certificates, natural | — | delaying_destination | 100 | 1,073 | 6.15% [4.78%, 7.60%] | 1.63% | ×3.77 | +5.03 | 0.577 | yes | not applicable |
| R1 | delay1800 | blind-issued one-time certificates, lengthened hold | — | delaying_destination | 100 | 1,077 | 4.74% [3.64%, 5.91%] | 1.63% | ×2.90 | +4.46 | 0.514 | yes | not applicable |
| R1 | delay600 | credential path | — | delaying_destination | 100 | 2,405 | 5.53% [4.51%, 6.61%] | 1.14% | ×4.85 | +2.95 | 0.515 | yes | not applicable |
| R1 | delay600 | blind-issued one-time certificates, natural | — | delaying_destination | 100 | 1,073 | 6.15% [4.81%, 7.61%] | 1.63% | ×3.77 | +4.19 | 0.577 | yes | not applicable |
| R1 | delay600 | blind-issued one-time certificates, lengthened hold | — | delaying_destination | 100 | 1,077 | 4.74% [3.68%, 5.93%] | 1.63% | ×2.90 | +3.34 | 0.514 | yes | not applicable |
| R100 | delay1800 | credential path | — | delaying_destination | 100 | 243,380 | 2.78% [2.73%, 2.84%] | 0.56% | ×4.94 | +2.30 | 0.564 | yes | not applicable |
| R100 | delay1800 | blind-issued one-time certificates, natural | — | delaying_destination | 100 | 103,614 | 2.92% [2.83%, 3.02%] | 0.81% | ×3.59 | +2.40 | 0.552 | yes | not applicable |
| R100 | delay1800 | blind-issued one-time certificates, lengthened hold | — | delaying_destination | 100 | 103,582 | 2.92% [2.81%, 3.02%] | 0.81% | ×3.58 | +2.43 | 0.555 | yes | not applicable |
| R100 | delay600 | credential path | — | delaying_destination | 100 | 243,380 | 2.82% [2.76%, 2.88%] | 0.56% | ×5.01 | +1.44 | 0.562 | yes | not applicable |
| R100 | delay600 | blind-issued one-time certificates, natural | — | delaying_destination | 100 | 103,614 | 2.92% [2.83%, 3.02%] | 0.81% | ×3.59 | +2.19 | 0.552 | yes | not applicable |
| R100 | delay600 | blind-issued one-time certificates, lengthened hold | — | delaying_destination | 100 | 103,582 | 2.92% [2.81%, 3.03%] | 0.81% | ×3.58 | +2.18 | 0.555 | yes | not applicable |

## destination that drops: observer

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | drop_m1800 | credential path | — | observer [all records] | 100 | 20,739 | 4.44% [4.01%, 4.89%] | 1.08% | ×4.11 | +0.00 | 0.580 | yes | 10.50% |
| R1 | drop_m1800 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 20,768 | 5.69% [5.25%, 6.13%] | 1.43% | ×3.97 | +0.00 | 0.563 | yes | 10.50% |
| R1 | drop_m1800 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 20,736 | 5.32% [4.97%, 5.70%] | 1.44% | ×3.70 | +0.00 | 0.547 | yes | 10.50% |
| R1 | drop_m1800 | credential path | — | observer [other records] | 100 | 20,739 | 4.44% [4.01%, 4.86%] | 1.08% | ×4.11 | +0.00 | 0.580 | yes | not applicable |
| R1 | drop_m1800 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 20,768 | 5.69% [5.26%, 6.13%] | 1.43% | ×3.97 | +0.00 | 0.563 | yes | not applicable |
| R1 | drop_m1800 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 20,736 | 5.32% [4.96%, 5.69%] | 1.44% | ×3.70 | +0.00 | 0.547 | yes | not applicable |
| R1 | drop_m21600 | credential path | — | observer [all records] | 100 | 20,459 | 4.58% [4.11%, 5.04%] | 1.08% | ×4.23 | +0.00 | 0.553 | yes | 10.50% |
| R1 | drop_m21600 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 20,636 | 5.45% [5.02%, 5.90%] | 1.44% | ×3.79 | +0.00 | 0.566 | yes | 10.50% |
| R1 | drop_m21600 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 20,626 | 5.29% [4.89%, 5.70%] | 1.44% | ×3.67 | +0.00 | 0.563 | yes | 10.50% |
| R1 | drop_m21600 | credential path | — | observer [other records] | 100 | 20,459 | 4.58% [4.13%, 5.04%] | 1.08% | ×4.23 | +0.00 | 0.553 | yes | not applicable |
| R1 | drop_m21600 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 20,636 | 5.45% [5.05%, 5.86%] | 1.44% | ×3.79 | +0.00 | 0.566 | yes | not applicable |
| R1 | drop_m21600 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 20,626 | 5.29% [4.91%, 5.69%] | 1.44% | ×3.67 | +0.00 | 0.563 | yes | not applicable |
| R1 | drop_m3600 | credential path | — | observer [all records] | 100 | 20,671 | 4.20% [3.70%, 4.70%] | 1.08% | ×3.89 | +0.00 | 0.565 | yes | 10.50% |
| R1 | drop_m3600 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 20,719 | 5.33% [4.90%, 5.75%] | 1.43% | ×3.71 | +0.00 | 0.543 | yes | 10.50% |
| R1 | drop_m3600 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 20,700 | 5.29% [4.87%, 5.72%] | 1.44% | ×3.67 | +0.00 | 0.561 | yes | 10.50% |
| R1 | drop_m3600 | credential path | — | observer [other records] | 100 | 20,671 | 4.20% [3.72%, 4.71%] | 1.08% | ×3.89 | +0.00 | 0.565 | yes | not applicable |
| R1 | drop_m3600 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 20,719 | 5.33% [4.90%, 5.76%] | 1.43% | ×3.71 | +0.00 | 0.543 | yes | not applicable |
| R1 | drop_m3600 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 20,700 | 5.29% [4.86%, 5.74%] | 1.44% | ×3.67 | +0.00 | 0.561 | yes | not applicable |
| R1 | drop_m7200 | credential path | — | observer [all records] | 100 | 20,595 | 4.17% [3.73%, 4.64%] | 1.08% | ×3.86 | +0.00 | 0.553 | yes | 10.50% |
| R1 | drop_m7200 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 20,679 | 5.10% [4.73%, 5.46%] | 1.43% | ×3.55 | +0.00 | 0.551 | yes | 10.50% |
| R1 | drop_m7200 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 20,630 | 4.94% [4.56%, 5.31%] | 1.44% | ×3.43 | +0.00 | 0.558 | yes | 10.50% |
| R1 | drop_m7200 | credential path | — | observer [other records] | 100 | 20,595 | 4.17% [3.71%, 4.66%] | 1.08% | ×3.86 | +0.00 | 0.553 | yes | not applicable |
| R1 | drop_m7200 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 20,679 | 5.10% [4.74%, 5.47%] | 1.43% | ×3.55 | +0.00 | 0.551 | yes | not applicable |
| R1 | drop_m7200 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 20,630 | 4.94% [4.57%, 5.31%] | 1.44% | ×3.43 | +0.00 | 0.558 | yes | not applicable |
| R100 | drop_m1800 | credential path | — | observer [all records] | 100 | 2,063,451 | 2.39% [2.36%, 2.41%] | 0.53% | ×4.48 | +0.00 | 0.543 | yes | 5.33% |
| R100 | drop_m1800 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 2,065,314 | 2.90% [2.87%, 2.92%] | 0.71% | ×4.06 | +0.00 | 0.546 | yes | 5.33% |
| R100 | drop_m1800 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 2,064,274 | 2.88% [2.85%, 2.90%] | 0.72% | ×4.01 | +0.00 | 0.546 | yes | 5.33% |
| R100 | drop_m1800 | credential path | — | observer [other records] | 100 | 2,063,451 | 2.39% [2.36%, 2.41%] | 0.53% | ×4.48 | +0.00 | 0.543 | yes | not applicable |
| R100 | drop_m1800 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 2,065,314 | 2.90% [2.87%, 2.92%] | 0.71% | ×4.06 | +0.00 | 0.546 | yes | not applicable |
| R100 | drop_m1800 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 2,064,274 | 2.88% [2.85%, 2.90%] | 0.72% | ×4.01 | +0.00 | 0.546 | yes | not applicable |
| R100 | drop_m21600 | credential path | — | observer [all records] | 100 | 2,039,942 | 2.40% [2.37%, 2.42%] | 0.53% | ×4.49 | +0.00 | 0.542 | yes | 5.33% |
| R100 | drop_m21600 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 2,055,298 | 2.88% [2.86%, 2.91%] | 0.72% | ×4.03 | +0.00 | 0.549 | yes | 5.33% |
| R100 | drop_m21600 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 2,054,384 | 2.90% [2.87%, 2.93%] | 0.72% | ×4.04 | +0.00 | 0.548 | yes | 5.33% |
| R100 | drop_m21600 | credential path | — | observer [other records] | 100 | 2,039,942 | 2.40% [2.37%, 2.42%] | 0.53% | ×4.49 | +0.00 | 0.542 | yes | not applicable |
| R100 | drop_m21600 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 2,055,298 | 2.88% [2.86%, 2.91%] | 0.72% | ×4.03 | +0.00 | 0.549 | yes | not applicable |
| R100 | drop_m21600 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 2,054,384 | 2.90% [2.88%, 2.93%] | 0.72% | ×4.04 | +0.00 | 0.548 | yes | not applicable |
| R100 | drop_m3600 | credential path | — | observer [all records] | 100 | 2,061,295 | 2.39% [2.36%, 2.41%] | 0.53% | ×4.48 | +0.00 | 0.543 | yes | 5.33% |
| R100 | drop_m3600 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 2,064,236 | 2.89% [2.86%, 2.91%] | 0.71% | ×4.04 | +0.00 | 0.549 | yes | 5.33% |
| R100 | drop_m3600 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 2,063,484 | 2.89% [2.86%, 2.91%] | 0.72% | ×4.03 | +0.00 | 0.548 | yes | 5.33% |
| R100 | drop_m3600 | credential path | — | observer [other records] | 100 | 2,061,295 | 2.39% [2.36%, 2.41%] | 0.53% | ×4.48 | +0.00 | 0.543 | yes | not applicable |
| R100 | drop_m3600 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 2,064,236 | 2.89% [2.86%, 2.91%] | 0.71% | ×4.04 | +0.00 | 0.549 | yes | not applicable |
| R100 | drop_m3600 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 2,063,484 | 2.89% [2.86%, 2.91%] | 0.72% | ×4.03 | +0.00 | 0.548 | yes | not applicable |
| R100 | drop_m7200 | credential path | — | observer [all records] | 100 | 2,056,567 | 2.38% [2.35%, 2.40%] | 0.53% | ×4.46 | +0.00 | 0.545 | yes | 5.33% |
| R100 | drop_m7200 | blind-issued one-time certificates, natural | — | observer [all records] | 100 | 2,062,088 | 2.89% [2.86%, 2.91%] | 0.71% | ×4.05 | +0.00 | 0.547 | yes | 5.33% |
| R100 | drop_m7200 | blind-issued one-time certificates, lengthened hold | — | observer [all records] | 100 | 2,061,049 | 2.92% [2.89%, 2.94%] | 0.72% | ×4.07 | +0.00 | 0.547 | yes | 5.33% |
| R100 | drop_m7200 | credential path | — | observer [other records] | 100 | 2,056,567 | 2.38% [2.35%, 2.40%] | 0.53% | ×4.46 | +0.00 | 0.545 | yes | not applicable |
| R100 | drop_m7200 | blind-issued one-time certificates, natural | — | observer [other records] | 100 | 2,062,088 | 2.89% [2.86%, 2.91%] | 0.71% | ×4.05 | +0.00 | 0.547 | yes | not applicable |
| R100 | drop_m7200 | blind-issued one-time certificates, lengthened hold | — | observer [other records] | 100 | 2,061,049 | 2.92% [2.89%, 2.94%] | 0.72% | ×4.07 | +0.00 | 0.547 | yes | not applicable |

## destination that drops: drop_link

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | drop_m1800 | credential path | — | drop_link | 100 | 2,345 | 9.17% [7.90%, 10.43%] | 1.15% | ×7.95 | +4.73 | 0.593 | yes | not applicable |
| R1 | drop_m1800 | blind-issued one-time certificates, natural | — | drop_link | 100 | 1,053 | 12.82% [10.76%, 14.92%] | 2.27% | ×5.64 | +5.79 | 0.582 | yes | not applicable |
| R1 | drop_m1800 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 1,043 | 12.18% [10.02%, 14.29%] | 2.30% | ×5.30 | +6.42 | 0.595 | yes | not applicable |
| R1 | drop_m21600 | credential path | — | drop_link | 100 | 2,221 | 9.55% [8.05%, 10.95%] | 1.16% | ×8.23 | +5.13 | 0.600 | yes | not applicable |
| R1 | drop_m21600 | blind-issued one-time certificates, natural | — | drop_link | 100 | 997 | 13.04% [10.94%, 15.18%] | 2.29% | ×5.69 | +6.42 | 0.600 | yes | not applicable |
| R1 | drop_m21600 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 989 | 12.94% [10.98%, 15.18%] | 2.31% | ×5.60 | +7.99 | 0.631 | yes | not applicable |
| R1 | drop_m3600 | credential path | — | drop_link | 100 | 2,374 | 9.77% [8.49%, 11.12%] | 1.15% | ×8.47 | +5.64 | 0.560 | yes | not applicable |
| R1 | drop_m3600 | blind-issued one-time certificates, natural | — | drop_link | 100 | 1,050 | 12.86% [10.79%, 14.99%] | 2.29% | ×5.60 | +6.67 | 0.615 | yes | not applicable |
| R1 | drop_m3600 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 1,048 | 12.12% [10.19%, 14.18%] | 2.30% | ×5.27 | +6.68 | 0.589 | yes | not applicable |
| R1 | drop_m7200 | credential path | — | drop_link | 100 | 2,264 | 9.72% [8.44%, 10.98%] | 1.16% | ×8.41 | +5.43 | 0.533 | yes | not applicable |
| R1 | drop_m7200 | blind-issued one-time certificates, natural | — | drop_link | 100 | 1,023 | 13.20% [11.05%, 15.32%] | 2.29% | ×5.77 | +8.80 | 0.625 | yes | not applicable |
| R1 | drop_m7200 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 1,016 | 13.09% [11.04%, 15.18%] | 2.31% | ×5.66 | +7.48 | 0.604 | yes | not applicable |
| R100 | drop_m1800 | credential path | — | drop_link | 100 | 238,492 | 5.43% [5.33%, 5.52%] | 0.57% | ×9.48 | +3.05 | 0.577 | yes | not applicable |
| R100 | drop_m1800 | blind-issued one-time certificates, natural | — | drop_link | 100 | 102,178 | 7.74% [7.58%, 7.91%] | 1.15% | ×6.71 | +4.88 | 0.583 | yes | not applicable |
| R100 | drop_m1800 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 101,221 | 7.79% [7.64%, 7.95%] | 1.16% | ×6.70 | +5.00 | 0.584 | yes | not applicable |
| R100 | drop_m21600 | credential path | — | drop_link | 100 | 215,720 | 5.81% [5.71%, 5.90%] | 0.58% | ×10.10 | +3.46 | 0.578 | yes | not applicable |
| R100 | drop_m21600 | blind-issued one-time certificates, natural | — | drop_link | 100 | 93,186 | 7.80% [7.63%, 7.97%] | 1.17% | ×6.69 | +4.96 | 0.592 | yes | not applicable |
| R100 | drop_m21600 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 92,286 | 7.82% [7.65%, 8.00%] | 1.17% | ×6.68 | +4.89 | 0.593 | yes | not applicable |
| R100 | drop_m3600 | credential path | — | drop_link | 100 | 235,928 | 5.55% [5.47%, 5.64%] | 0.57% | ×9.69 | +3.16 | 0.576 | yes | not applicable |
| R100 | drop_m3600 | blind-issued one-time certificates, natural | — | drop_link | 100 | 101,261 | 7.66% [7.47%, 7.83%] | 1.16% | ×6.61 | +4.73 | 0.586 | yes | not applicable |
| R100 | drop_m3600 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 100,334 | 7.76% [7.59%, 7.92%] | 1.16% | ×6.66 | +4.92 | 0.583 | yes | not applicable |
| R100 | drop_m7200 | credential path | — | drop_link | 100 | 231,652 | 5.64% [5.54%, 5.73%] | 0.57% | ×9.83 | +3.31 | 0.575 | yes | not applicable |
| R100 | drop_m7200 | blind-issued one-time certificates, natural | — | drop_link | 100 | 99,438 | 7.89% [7.71%, 8.07%] | 1.16% | ×6.80 | +5.00 | 0.587 | yes | not applicable |
| R100 | drop_m7200 | blind-issued one-time certificates, lengthened hold | — | drop_link | 100 | 98,474 | 7.97% [7.80%, 8.14%] | 1.17% | ×6.84 | +5.04 | 0.583 | yes | not applicable |

## issuer withholding or delaying refills

| Cell | Workload | Candidate | Latency | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | AUC | Stable | Bound |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_delay_L1440 | 100 | 973 | 2.47% [1.64%, 3.37%] | 0.90% | ×2.75 | — | 0.568 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_delay_L360 | 100 | 777 | 1.93% [1.03%, 2.91%] | 0.90% | ×2.15 | — | 0.399 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_delay_L720 | 100 | 912 | 2.30% [1.37%, 3.29%] | 0.90% | ×2.57 | — | 0.509 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_none_L1440 | 100 | 973 | 2.47% [1.64%, 3.37%] | 0.89% | ×2.78 | — | 0.554 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_none_L360 | 100 | 777 | 1.93% [1.02%, 2.96%] | 0.89% | ×2.17 | — | 0.390 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_none_L720 | 100 | 912 | 2.30% [1.35%, 3.29%] | 0.89% | ×2.59 | — | 0.485 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_withhold_L1440 | 100 | 973 | 2.47% [1.63%, 3.32%] | 0.90% | ×2.75 | — | 0.568 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_withhold_L360 | 100 | 777 | 1.93% [1.04%, 2.92%] | 0.90% | ×2.15 | — | 0.398 | no | not applicable |
| R1 | W0 | blind-issued one-time certificates, natural | — | iwh_withhold_L720 | 100 | 912 | 2.30% [1.41%, 3.30%] | 0.90% | ×2.57 | — | 0.509 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_delay_L1440 | 100 | 943 | 1.48% [0.76%, 2.22%] | 0.46% | ×3.25 | — | 0.565 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_delay_L360 | 100 | 764 | 0.65% [0.13%, 1.28%] | 0.45% | ×1.45 | — | 0.626 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_delay_L720 | 100 | 883 | 0.91% [0.34%, 1.52%] | 0.45% | ×2.00 | — | 0.502 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_none_L1440 | 100 | 943 | 1.17% [0.53%, 1.90%] | 0.45% | ×2.60 | — | 0.538 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_none_L360 | 100 | 764 | 0.65% [0.13%, 1.30%] | 0.45% | ×1.46 | — | 0.619 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_none_L720 | 100 | 883 | 0.79% [0.33%, 1.43%] | 0.45% | ×1.76 | — | 0.379 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_withhold_L1440 | 100 | 943 | 1.48% [0.77%, 2.23%] | 0.46% | ×3.25 | — | 0.565 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_withhold_L360 | 100 | 764 | 0.65% [0.13%, 1.20%] | 0.45% | ×1.45 | — | 0.626 | no | not applicable |
| R100 | W0 | blind-issued one-time certificates, natural | — | iwh_withhold_L720 | 100 | 883 | 0.91% [0.34%, 1.51%] | 0.45% | ×2.00 | — | 0.502 | no | not applicable |

## Spread of the posterior and calibration

Entropy and min-entropy in bits at the calibrated temperature; the effective anonymity set is 2 to the entropy. Devices: the naming rate over true devices with at least 10 records (median, 90th percentile, and the worst-off device with its records). Sampling: the calibration error a perfectly calibrated attacker would reach at the 99th percentile by sampling alone, at the same confidences. Flag: the calibration error is above that and exceeds both 2 points and a quarter of the larger of the accuracy and the mean confidence.

| File | Vantage | Entropy | Effective set | Min-entropy | Top-1 | Top-5 | Top-10 | Devices: median, p90, worst (records) | Calibration error | Sampling | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| c6__otcB100_W0__R1 | observer | 5.63 | 49.8 | 4.24 | 5.25% | 21.15% | 36.12% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.67% |  |
| c6__otcB100_W0__R1 | first_hop | 5.63 | 49.7 | 4.24 | 5.27% | 21.13% | 36.06% | 5.37%, 7.88%, 9.77% (4380) | 0.35% | 0.14% |  |
| c6__otcB100_W0__R1 | destination | 5.52 | 46.0 | 4.13 | 5.41% | 21.49% | 36.36% | 5.50%, 7.94%, 9.59% (219) | 0.49% | 0.67% |  |
| c6__otcB100_W0__R1 | destination_keyed | 4.10 | 18.4 | 2.98 | 12.63% | 46.02% | 71.53% | 12.00%, 17.57%, 21.39% (187) | 1.01% | 0.94% |  |
| c6__otcB100_W0__R1 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c6__otcB100_W0__R1 | issuer_0 [share 50%, all records] | 5.62 | 49.3 | 5.23 | 6.13% | 28.11% | 47.41% | 0.64%, 2.17%, 34.02% (391) | 2.54% | 0.46% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_0 [share 50%, its own devices] | 5.67 | 51.0 | 5.30 | 12.03% | 55.16% | 93.04% | 1.53%, 2.87%, 66.83% (199) | 3.51% | 0.62% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_0 [share 50%, other issuers' devices] | 5.55 | 47.2 | 4.87 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (223) | 3.55% | 0.74% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_0_with_observer [share 50%, all records] | 5.62 | 49.4 | 4.15 | 5.06% | 20.92% | 35.93% | 4.93%, 7.22%, 8.93% (224) | 1.10% | 0.67% |  |
| c6__otcB100_W0__R1 | issuer_0_with_observer [share 50%, its own devices] | 5.62 | 49.3 | 4.14 | 5.08% | 21.06% | 35.80% | 4.77%, 7.61%, 8.80% (216) | 1.05% | 0.87% |  |
| c6__otcB100_W0__R1 | issuer_0_with_observer [share 50%, other issuers' devices] | 5.62 | 49.4 | 4.16 | 5.04% | 20.77% | 36.07% | 4.93%, 7.19%, 8.93% (224) | 1.42% | 0.89% |  |
| c6__otcB100_W0__R1 | issuer_0_with_first_relay [share 50%, all records] | 5.62 | 49.2 | 4.15 | 5.19% | 20.86% | 35.92% | 5.13%, 7.32%, 9.18% (196) | 1.16% | 0.67% |  |
| c6__otcB100_W0__R1 | issuer_0_with_first_relay [share 50%, its own devices] | 5.61 | 49.2 | 4.14 | 5.24% | 20.98% | 35.81% | 4.83%, 8.80%, 9.24% (184) | 0.91% | 0.89% |  |
| c6__otcB100_W0__R1 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 5.62 | 49.3 | 4.16 | 5.13% | 20.73% | 36.03% | 5.24%, 7.28%, 8.93% (224) | 1.46% | 0.91% |  |
| c6__otcB100_W0__R1 | issuer_0_with_destination | 4.65 | 25.4 | 3.51 | 9.01% | 35.75% | 58.88% | 8.70%, 11.71%, 13.95% (215) | 1.63% | 1.16% |  |
| c6__otcB100_W0__R1 | issuer_1 [share 30%, all records] | 4.87 | 29.7 | 4.38 | 5.23% | 22.69% | 28.18% | 0.00%, 1.83%, 2.72% (184) | 4.78% | 0.64% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_1 [share 30%, its own devices] | 4.89 | 30.1 | 4.40 | 17.42% | 75.55% | 93.82% | 1.74%, 2.45%, 3.86% (207) | 3.48% | 1.11% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_1 [share 30%, other issuers' devices] | 4.87 | 29.7 | 4.26 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 5.40% | 0.73% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_1_with_observer [share 30%, all records] | 5.62 | 49.5 | 4.18 | 5.10% | 21.02% | 35.99% | 5.16%, 7.32%, 9.59% (219) | 0.91% | 0.63% |  |
| c6__otcB100_W0__R1 | issuer_1_with_observer [share 30%, its own devices] | 5.62 | 49.4 | 4.18 | 5.62% | 21.66% | 36.27% | 5.43%, 8.64%, 10.19% (206) | 1.46% | 1.27% |  |
| c6__otcB100_W0__R1 | issuer_1_with_observer [share 30%, other issuers' devices] | 5.63 | 49.6 | 4.18 | 4.88% | 20.74% | 35.86% | 4.96%, 7.15%, 7.61% (197) | 1.04% | 0.81% |  |
| c6__otcB100_W0__R1 | issuer_1_with_first_relay [share 30%, all records] | 5.62 | 49.4 | 4.18 | 5.15% | 20.99% | 35.92% | 5.31%, 7.40%, 8.81% (193) | 0.93% | 0.63% |  |
| c6__otcB100_W0__R1 | issuer_1_with_first_relay [share 30%, its own devices] | 5.62 | 49.3 | 4.17 | 5.60% | 21.53% | 36.25% | 5.47%, 8.06%, 9.71% (206) | 0.98% | 1.22% |  |
| c6__otcB100_W0__R1 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 5.62 | 49.4 | 4.18 | 4.96% | 20.76% | 35.77% | 5.17%, 7.26%, 7.65% (196) | 1.17% | 0.79% |  |
| c6__otcB100_W0__R1 | issuer_1_with_destination | 3.90 | 15.5 | 2.92 | 14.13% | 51.82% | 79.99% | 13.87%, 18.29%, 21.39% (187) | 2.61% | 1.65% |  |
| c6__otcB100_W0__R1 | issuer_2 [share 20%, all records] | 4.25 | 19.5 | 3.68 | 5.36% | 16.18% | 17.18% | 0.00%, 0.73%, 86.60% (209) | 8.87% | 0.73% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_2 [share 20%, its own devices] | 4.29 | 19.9 | 3.58 | 28.18% | 85.14% | 90.39% | 1.35%, 2.62%, 86.60% (209) | 11.07% | 1.90% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_2 [share 20%, other issuers' devices] | 4.31 | 20.2 | 3.79 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 7.51% | 0.81% | badly miscalibrated |
| c6__otcB100_W0__R1 | issuer_2_with_observer [share 20%, all records] | 5.63 | 49.6 | 4.20 | 5.09% | 21.07% | 36.01% | 5.38%, 7.77%, 9.59% (219) | 0.71% | 0.63% |  |
| c6__otcB100_W0__R1 | issuer_2_with_observer [share 20%, its own devices] | 5.63 | 49.7 | 4.20 | 6.03% | 21.02% | 35.31% | 5.74%, 8.62%, 9.52% (210) | 1.15% | 1.53% |  |
| c6__otcB100_W0__R1 | issuer_2_with_observer [share 20%, other issuers' devices] | 5.63 | 49.6 | 4.21 | 4.87% | 21.08% | 36.17% | 5.10%, 7.67%, 9.59% (219) | 0.91% | 0.71% |  |
| c6__otcB100_W0__R1 | issuer_2_with_first_relay [share 20%, all records] | 5.62 | 49.5 | 4.20 | 5.17% | 21.03% | 36.07% | 5.40%, 7.81%, 9.59% (219) | 0.67% | 0.66% |  |
| c6__otcB100_W0__R1 | issuer_2_with_first_relay [share 20%, its own devices] | 5.63 | 49.6 | 4.19 | 5.93% | 21.31% | 35.36% | 5.71%, 8.28%, 9.05% (210) | 1.41% | 1.52% |  |
| c6__otcB100_W0__R1 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 5.62 | 49.5 | 4.20 | 4.99% | 20.96% | 36.24% | 4.86%, 7.92%, 9.59% (219) | 0.85% | 0.72% |  |
| c6__otcB100_W0__R1 | issuer_2_with_destination | 3.52 | 11.8 | 2.74 | 18.05% | 63.41% | 91.77% | 17.70%, 21.50%, 22.63% (190) | 3.26% | 2.27% |  |
| c6__otcB100_W0__R100 | observer | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.54% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.27% |  |
| c6__otcB100_W0__R100 | first_hop | 6.63 | 99.2 | 5.08 | 3.16% | 12.40% | 21.52% | 3.04%, 4.81%, 9.50% (6200) | 0.18% | 0.06% |  |
| c6__otcB100_W0__R100 | destination | 6.52 | 91.7 | 4.98 | 3.12% | 12.43% | 21.54% | 3.00%, 4.86%, 7.46% (362) | 0.23% | 0.29% |  |
| c6__otcB100_W0__R100 | destination_keyed | 5.06 | 35.9 | 3.76 | 7.69% | 28.19% | 47.31% | 7.52%, 10.47%, 16.02% (362) | 0.36% | 0.40% |  |
| c6__otcB100_W0__R100 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (254) | 0.00% | 0.00% |  |
| c6__otcB100_W0__R100 | issuer_0 [share 50%, all records] | 3.25 | 10.1 | 2.74 | 2.15% | 5.55% | 5.56% | 0.64%, 2.11%, 5.54% (343) | 15.94% | 0.60% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_0 [share 50%, its own devices] | 3.26 | 10.2 | 2.75 | 4.24% | 10.94% | 10.97% | 1.32%, 4.41%, 11.80% (161) | 14.98% | 0.85% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_0 [share 50%, other issuers' devices] | 3.29 | 10.4 | 3.19 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (154) | 11.91% | 0.72% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_0_with_observer [share 50%, all records] | 6.63 | 99.4 | 5.09 | 3.16% | 12.39% | 21.51% | 3.05%, 4.84%, 9.68% (310) | 0.20% | 0.26% |  |
| c6__otcB100_W0__R100 | issuer_0_with_observer [share 50%, its own devices] | 6.63 | 99.4 | 5.09 | 3.26% | 12.64% | 21.87% | 2.93%, 5.57%, 11.45% (131) | 0.37% | 0.40% |  |
| c6__otcB100_W0__R100 | issuer_0_with_observer [share 50%, other issuers' devices] | 6.63 | 99.4 | 5.08 | 3.05% | 12.13% | 21.14% | 2.73%, 5.27%, 11.04% (163) | 0.21% | 0.36% |  |
| c6__otcB100_W0__R100 | issuer_0_with_first_relay [share 50%, all records] | 6.63 | 99.1 | 5.08 | 3.17% | 12.34% | 21.50% | 3.10%, 4.71%, 9.68% (310) | 0.19% | 0.25% |  |
| c6__otcB100_W0__R100 | issuer_0_with_first_relay [share 50%, its own devices] | 6.63 | 99.1 | 5.08 | 3.29% | 12.55% | 21.85% | 2.92%, 5.75%, 11.45% (131) | 0.33% | 0.43% |  |
| c6__otcB100_W0__R100 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 6.63 | 99.1 | 5.08 | 3.05% | 12.11% | 21.14% | 2.77%, 5.38%, 11.04% (163) | 0.20% | 0.40% |  |
| c6__otcB100_W0__R100 | issuer_0_with_destination | 5.55 | 47.0 | 4.15 | 5.55% | 21.21% | 35.91% | 5.32%, 8.68%, 15.27% (131) | 0.27% | 0.53% |  |
| c6__otcB100_W0__R100 | issuer_1 [share 30%, all records] | 2.58 | 6.5 | 2.33 | 1.90% | 3.37% | 3.37% | 0.42%, 1.81%, 5.78% (294) | 21.24% | 0.62% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_1 [share 30%, its own devices] | 2.60 | 6.6 | 2.34 | 6.34% | 11.24% | 11.24% | 1.59%, 5.78%, 24.64% (69) | 19.41% | 1.17% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_1 [share 30%, other issuers' devices] | 2.59 | 6.5 | 2.54 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (145) | 18.74% | 0.72% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_1_with_observer [share 30%, all records] | 6.63 | 99.4 | 5.09 | 3.16% | 12.41% | 21.53% | 3.05%, 4.92%, 8.71% (310) | 0.18% | 0.27% |  |
| c6__otcB100_W0__R100 | issuer_1_with_observer [share 30%, its own devices] | 6.63 | 99.5 | 5.09 | 3.14% | 12.03% | 21.08% | 2.67%, 6.59%, 12.50% (88) | 0.29% | 0.50% |  |
| c6__otcB100_W0__R100 | issuer_1_with_observer [share 30%, other issuers' devices] | 6.63 | 99.4 | 5.09 | 3.16% | 12.58% | 21.72% | 3.04%, 5.35%, 10.56% (161) | 0.20% | 0.31% |  |
| c6__otcB100_W0__R100 | issuer_1_with_first_relay [share 30%, all records] | 6.63 | 99.1 | 5.08 | 3.15% | 12.35% | 21.51% | 3.09%, 4.70%, 8.71% (310) | 0.17% | 0.26% |  |
| c6__otcB100_W0__R100 | issuer_1_with_first_relay [share 30%, its own devices] | 6.63 | 99.2 | 5.08 | 3.07% | 12.03% | 21.10% | 2.63%, 6.65%, 12.50% (88) | 0.25% | 0.50% |  |
| c6__otcB100_W0__R100 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 6.63 | 99.1 | 5.08 | 3.18% | 12.49% | 21.68% | 3.14%, 5.29%, 10.56% (161) | 0.21% | 0.32% |  |
| c6__otcB100_W0__R100 | issuer_1_with_destination | 4.80 | 28.3 | 3.54 | 8.21% | 30.69% | 52.32% | 7.69%, 13.00%, 21.59% (88) | 0.66% | 0.83% |  |
| c6__otcB100_W0__R100 | issuer_2 [share 20%, all records] | 1.82 | 4.0 | 1.64 | 1.57% | 2.36% | 2.36% | 0.30%, 1.99%, 8.56% (292) | 35.29% | 0.71% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_2 [share 20%, its own devices] | 1.86 | 4.1 | 1.68 | 8.13% | 12.22% | 12.22% | 1.49%, 9.65%, 47.06% (17) | 31.43% | 1.49% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_2 [share 20%, other issuers' devices] | 1.84 | 4.0 | 1.80 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (209) | 32.63% | 0.74% | badly miscalibrated |
| c6__otcB100_W0__R100 | issuer_2_with_observer [share 20%, all records] | 6.63 | 99.4 | 5.09 | 3.16% | 12.40% | 21.55% | 3.03%, 4.90%, 9.68% (310) | 0.20% | 0.25% |  |
| c6__otcB100_W0__R100 | issuer_2_with_observer [share 20%, its own devices] | 6.63 | 99.3 | 5.08 | 3.12% | 12.62% | 21.74% | 2.63%, 7.42%, 16.00% (25) | 0.44% | 0.60% |  |
| c6__otcB100_W0__R100 | issuer_2_with_observer [share 20%, other issuers' devices] | 6.63 | 99.5 | 5.09 | 3.17% | 12.35% | 21.50% | 3.04%, 5.21%, 9.54% (262) | 0.26% | 0.30% |  |
| c6__otcB100_W0__R100 | issuer_2_with_first_relay [share 20%, all records] | 6.63 | 99.1 | 5.08 | 3.15% | 12.36% | 21.53% | 3.03%, 4.93%, 9.68% (310) | 0.19% | 0.26% |  |
| c6__otcB100_W0__R100 | issuer_2_with_first_relay [share 20%, its own devices] | 6.63 | 99.1 | 5.08 | 3.15% | 12.57% | 21.64% | 2.65%, 7.11%, 16.00% (25) | 0.37% | 0.66% |  |
| c6__otcB100_W0__R100 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 6.63 | 99.2 | 5.08 | 3.15% | 12.31% | 21.50% | 3.06%, 4.98%, 9.54% (262) | 0.21% | 0.31% |  |
| c6__otcB100_W0__R100 | issuer_2_with_destination | 4.17 | 18.4 | 3.03 | 12.25% | 42.47% | 69.09% | 11.11%, 19.70%, 30.00% (30) | 0.91% | 1.18% |  |
| c6__otcB1_W0__R1 | observer | 5.63 | 49.8 | 4.24 | 5.25% | 21.15% | 36.12% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.67% |  |
| c6__otcB1_W0__R1 | first_hop | 5.63 | 49.7 | 4.24 | 5.27% | 21.13% | 36.06% | 5.37%, 7.88%, 9.77% (4380) | 0.35% | 0.14% |  |
| c6__otcB1_W0__R1 | destination | 5.52 | 46.0 | 4.13 | 5.41% | 21.49% | 36.36% | 5.50%, 7.94%, 9.59% (219) | 0.49% | 0.67% |  |
| c6__otcB1_W0__R1 | destination_keyed | 4.10 | 18.4 | 2.98 | 12.63% | 46.02% | 71.53% | 12.00%, 17.57%, 21.39% (187) | 1.01% | 0.94% |  |
| c6__otcB1_W0__R1 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c6__otcB1_W0__R1 | issuer_0 [share 50%, all records] | 4.61 | 24.7 | 3.39 | 4.86% | 17.87% | 29.63% | 5.40%, 11.14%, 14.08% (426) | 4.96% | 0.79% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0 [share 50%, its own devices] | 4.66 | 25.7 | 3.44 | 9.55% | 35.08% | 58.14% | 9.19%, 13.00%, 14.88% (215) | 0.87% | 1.13% |  |
| c6__otcB1_W0__R1 | issuer_0 [share 50%, other issuers' devices] | 4.55 | 23.7 | 3.34 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (223) | 10.17% | 1.20% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0_with_observer [share 50%, all records] | 5.59 | 48.4 | 3.85 | 4.87% | 18.46% | 32.73% | 4.48%, 11.50%, 13.50% (200) | 2.29% | 0.76% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0_with_observer [share 50%, its own devices] | 5.32 | 41.0 | 3.43 | 9.55% | 34.47% | 53.85% | 9.84%, 12.96%, 13.66% (205) | 2.53% | 1.13% |  |
| c6__otcB1_W0__R1 | issuer_0_with_observer [share 50%, other issuers' devices] | 5.85 | 58.0 | 4.56 | 0.01% | 1.82% | 10.80% | 0.00%, 0.00%, 0.46% (219) | 4.30% | 0.86% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0_with_first_relay [share 50%, all records] | 5.59 | 48.3 | 3.85 | 4.86% | 18.42% | 32.76% | 4.11%, 11.69%, 13.64% (176) | 2.31% | 0.70% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0_with_first_relay [share 50%, its own devices] | 5.32 | 40.9 | 3.43 | 9.52% | 34.41% | 53.81% | 9.73%, 13.04%, 13.66% (205) | 2.58% | 1.16% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 5.85 | 57.9 | 4.56 | 0.02% | 1.80% | 10.89% | 0.00%, 0.00%, 0.46% (219) | 4.30% | 0.86% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_0_with_destination | 4.69 | 26.1 | 3.63 | 9.87% | 35.60% | 59.48% | 9.89%, 12.44%, 15.81% (215) | 1.60% | 1.08% |  |
| c6__otcB1_W0__R1 | issuer_1 [share 30%, all records] | 3.89 | 15.2 | 2.81 | 4.25% | 15.15% | 23.72% | 0.00%, 13.43%, 20.21% (193) | 10.53% | 1.00% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_1 [share 30%, its own devices] | 3.93 | 15.7 | 2.86 | 14.14% | 50.45% | 78.95% | 13.81%, 19.70%, 22.92% (192) | 1.08% | 1.86% |  |
| c6__otcB1_W0__R1 | issuer_1 [share 30%, other issuers' devices] | 3.87 | 15.0 | 2.80 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 14.95% | 1.11% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_1_with_observer [share 30%, all records] | 5.67 | 51.1 | 3.93 | 4.18% | 17.32% | 32.77% | 0.47%, 13.21%, 21.39% (187) | 2.67% | 0.74% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_1_with_observer [share 30%, its own devices] | 5.14 | 35.9 | 2.99 | 13.68% | 45.69% | 62.84% | 12.95%, 20.28%, 21.39% (187) | 2.80% | 1.71% |  |
| c6__otcB1_W0__R1 | issuer_1_with_observer [share 30%, other issuers' devices] | 5.89 | 59.6 | 4.63 | 0.10% | 5.14% | 19.86% | 0.00%, 0.47%, 1.02% (197) | 4.02% | 0.67% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_1_with_first_relay [share 30%, all records] | 5.67 | 51.0 | 3.93 | 4.18% | 17.42% | 32.71% | 0.47%, 12.95%, 22.99% (187) | 2.68% | 0.68% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_1_with_first_relay [share 30%, its own devices] | 5.14 | 35.8 | 2.99 | 13.63% | 45.80% | 62.76% | 12.94%, 19.86%, 22.99% (187) | 2.65% | 1.65% |  |
| c6__otcB1_W0__R1 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 5.89 | 59.5 | 4.63 | 0.12% | 5.24% | 19.81% | 0.00%, 0.48%, 1.02% (197) | 4.01% | 0.64% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_1_with_destination | 3.95 | 15.9 | 3.01 | 14.06% | 52.51% | 79.94% | 13.33%, 19.59%, 22.99% (187) | 1.75% | 1.67% |  |
| c6__otcB1_W0__R1 | issuer_2 [share 20%, all records] | 3.33 | 10.4 | 2.37 | 3.53% | 11.92% | 17.23% | 0.00%, 11.06%, 22.01% (209) | 16.69% | 1.17% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2 [share 20%, its own devices] | 3.44 | 11.1 | 2.46 | 18.57% | 62.73% | 90.68% | 18.80%, 22.92%, 25.12% (211) | 2.06% | 2.54% |  |
| c6__otcB1_W0__R1 | issuer_2 [share 20%, other issuers' devices] | 3.30 | 10.2 | 2.35 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 20.54% | 1.22% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_observer [share 20%, all records] | 5.72 | 52.9 | 4.03 | 3.76% | 17.09% | 33.01% | 0.51%, 11.41%, 21.05% (209) | 2.68% | 0.68% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_observer [share 20%, its own devices] | 5.23 | 38.2 | 3.05 | 18.02% | 51.58% | 65.40% | 18.13%, 22.54%, 24.34% (189) | 4.90% | 2.20% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_observer [share 20%, other issuers' devices] | 5.72 | 53.0 | 4.05 | 0.41% | 9.00% | 25.41% | 0.16%, 1.41%, 2.35% (213) | 5.96% | 0.74% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_first_relay [share 20%, all records] | 5.72 | 52.8 | 4.03 | 3.78% | 17.15% | 33.06% | 0.52%, 11.57%, 21.05% (209) | 2.67% | 0.65% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_first_relay [share 20%, its own devices] | 5.23 | 38.1 | 3.05 | 18.10% | 51.32% | 65.34% | 18.18%, 22.60%, 24.34% (189) | 4.84% | 2.13% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 5.82 | 56.8 | 4.39 | 0.42% | 9.13% | 25.48% | 0.26%, 1.39%, 2.35% (213) | 4.69% | 0.71% | badly miscalibrated |
| c6__otcB1_W0__R1 | issuer_2_with_destination | 3.46 | 11.3 | 2.61 | 19.01% | 64.27% | 91.98% | 19.67%, 23.01%, 25.26% (190) | 3.07% | 2.50% |  |
| c6__otcB1_W0__R100 | observer | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.54% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.27% |  |
| c6__otcB1_W0__R100 | first_hop | 6.63 | 99.2 | 5.08 | 3.16% | 12.40% | 21.52% | 3.04%, 4.81%, 9.50% (6200) | 0.18% | 0.06% |  |
| c6__otcB1_W0__R100 | destination | 6.52 | 91.7 | 4.98 | 3.12% | 12.43% | 21.54% | 3.00%, 4.86%, 7.46% (362) | 0.23% | 0.29% |  |
| c6__otcB1_W0__R100 | destination_keyed | 5.06 | 35.9 | 3.76 | 7.69% | 28.19% | 47.31% | 7.52%, 10.47%, 16.02% (362) | 0.36% | 0.40% |  |
| c6__otcB1_W0__R100 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (254) | 0.00% | 0.00% |  |
| c6__otcB1_W0__R100 | issuer_0 [share 50%, all records] | 5.65 | 50.6 | 4.25 | 2.83% | 10.85% | 18.12% | 2.62%, 4.86%, 7.23% (346) | 2.52% | 0.38% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_0 [share 50%, its own devices] | 5.66 | 51.0 | 4.27 | 5.59% | 21.39% | 35.73% | 5.20%, 8.91%, 15.27% (131) | 0.43% | 0.52% |  |
| c6__otcB1_W0__R100 | issuer_0 [share 50%, other issuers' devices] | 5.64 | 50.2 | 4.24 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (154) | 5.40% | 0.53% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_0_with_observer [share 50%, all records] | 6.59 | 96.6 | 4.66 | 2.78% | 10.47% | 17.88% | 2.60%, 4.60%, 7.84% (319) | 1.27% | 0.30% |  |
| c6__otcB1_W0__R100 | issuer_0_with_observer [share 50%, its own devices] | 6.59 | 96.5 | 4.66 | 5.47% | 20.61% | 34.38% | 4.98%, 8.29%, 13.16% (190) | 1.43% | 0.42% |  |
| c6__otcB1_W0__R100 | issuer_0_with_observer [share 50%, other issuers' devices] | 6.85 | 115.8 | 5.43 | 0.00% | 0.03% | 0.91% | 0.00%, 0.00%, 0.00% (154) | 2.34% | 0.36% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_0_with_first_relay [share 50%, all records] | 6.59 | 96.4 | 4.66 | 2.76% | 10.49% | 17.91% | 2.65%, 4.53%, 7.21% (319) | 1.29% | 0.30% |  |
| c6__otcB1_W0__R100 | issuer_0_with_first_relay [share 50%, its own devices] | 6.59 | 96.2 | 4.66 | 5.45% | 20.65% | 34.40% | 5.17%, 8.27%, 12.21% (131) | 1.40% | 0.43% |  |
| c6__otcB1_W0__R100 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 6.85 | 115.5 | 5.43 | 0.00% | 0.04% | 0.96% | 0.00%, 0.00%, 0.00% (154) | 2.34% | 0.34% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_0_with_destination | 5.69 | 52.1 | 4.51 | 5.70% | 21.13% | 35.62% | 5.58%, 8.92%, 14.50% (131) | 1.24% | 0.45% |  |
| c6__otcB1_W0__R100 | issuer_1 [share 30%, all records] | 4.89 | 30.0 | 3.62 | 2.48% | 9.18% | 15.32% | 2.01%, 4.68%, 7.78% (347) | 5.84% | 0.45% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_1 [share 30%, its own devices] | 4.92 | 30.6 | 3.65 | 8.29% | 30.63% | 51.14% | 7.27%, 14.29%, 25.00% (88) | 0.36% | 0.77% |  |
| c6__otcB1_W0__R100 | issuer_1 [share 30%, other issuers' devices] | 4.88 | 29.8 | 3.61 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (145) | 8.38% | 0.52% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_1_with_observer [share 30%, all records] | 6.68 | 102.6 | 4.72 | 2.42% | 9.12% | 17.33% | 2.06%, 4.41%, 7.74% (297) | 1.49% | 0.30% |  |
| c6__otcB1_W0__R100 | issuer_1_with_observer [share 30%, its own devices] | 6.16 | 72.2 | 3.67 | 8.07% | 29.06% | 46.40% | 7.44%, 13.77%, 21.59% (88) | 1.23% | 0.78% |  |
| c6__otcB1_W0__R100 | issuer_1_with_observer [share 30%, other issuers' devices] | 6.90 | 119.4 | 5.49 | 0.01% | 0.59% | 4.90% | 0.00%, 0.00%, 0.56% (180) | 2.24% | 0.27% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_1_with_first_relay [share 30%, all records] | 6.67 | 102.3 | 4.72 | 2.44% | 9.16% | 17.38% | 2.21%, 4.34%, 7.74% (297) | 1.48% | 0.31% |  |
| c6__otcB1_W0__R100 | issuer_1_with_first_relay [share 30%, its own devices] | 6.16 | 72.1 | 3.67 | 8.12% | 29.13% | 46.43% | 7.48%, 13.71%, 21.59% (88) | 1.31% | 0.79% |  |
| c6__otcB1_W0__R100 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 6.89 | 119.1 | 5.49 | 0.01% | 0.62% | 4.95% | 0.00%, 0.00%, 0.56% (180) | 2.25% | 0.28% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_1_with_destination | 4.95 | 31.3 | 3.87 | 8.18% | 30.63% | 52.33% | 7.89%, 13.14%, 20.19% (104) | 1.22% | 0.70% |  |
| c6__otcB1_W0__R100 | issuer_2 [share 20%, all records] | 4.24 | 19.3 | 3.09 | 2.34% | 8.23% | 13.23% | 2.03%, 4.03%, 7.95% (302) | 9.82% | 0.53% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_2 [share 20%, its own devices] | 4.29 | 19.9 | 3.13 | 12.12% | 42.54% | 68.42% | 11.70%, 18.87%, 33.33% (30) | 0.70% | 1.25% |  |
| c6__otcB1_W0__R100 | issuer_2 [share 20%, other issuers' devices] | 4.23 | 19.1 | 3.08 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (209) | 12.25% | 0.60% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_2_with_observer [share 20%, all records] | 6.73 | 106.5 | 4.80 | 2.23% | 9.24% | 18.22% | 1.99%, 3.91%, 6.43% (311) | 1.50% | 0.29% |  |
| c6__otcB1_W0__R100 | issuer_2_with_observer [share 20%, its own devices] | 6.26 | 77.6 | 3.73 | 11.33% | 38.40% | 53.47% | 10.86%, 18.72%, 27.08% (48) | 3.16% | 0.95% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_2_with_observer [share 20%, other issuers' devices] | 6.73 | 106.7 | 4.81 | 0.05% | 2.25% | 9.77% | 0.00%, 0.00%, 1.10% (273) | 3.66% | 0.34% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_2_with_first_relay [share 20%, all records] | 6.73 | 106.3 | 4.80 | 2.21% | 9.25% | 18.29% | 2.05%, 3.93%, 6.43% (311) | 1.52% | 0.30% |  |
| c6__otcB1_W0__R100 | issuer_2_with_first_relay [share 20%, its own devices] | 6.26 | 77.4 | 3.72 | 11.26% | 38.35% | 53.45% | 10.89%, 18.35%, 27.08% (48) | 3.08% | 0.94% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 6.73 | 106.4 | 4.81 | 0.04% | 2.27% | 9.86% | 0.00%, 0.00%, 1.10% (273) | 3.67% | 0.32% | badly miscalibrated |
| c6__otcB1_W0__R100 | issuer_2_with_destination | 4.31 | 20.3 | 3.32 | 11.97% | 42.78% | 69.12% | 11.11%, 19.46%, 33.33% (30) | 1.74% | 1.13% |  |
| c6__otcB20_W0__R1 | observer | 5.63 | 49.8 | 4.24 | 5.25% | 21.15% | 36.12% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.67% |  |
| c6__otcB20_W0__R1 | first_hop | 5.63 | 49.7 | 4.24 | 5.27% | 21.13% | 36.06% | 5.37%, 7.88%, 9.77% (4380) | 0.35% | 0.14% |  |
| c6__otcB20_W0__R1 | destination | 5.52 | 46.0 | 4.13 | 5.41% | 21.49% | 36.36% | 5.50%, 7.94%, 9.59% (219) | 0.49% | 0.67% |  |
| c6__otcB20_W0__R1 | destination_keyed | 4.10 | 18.4 | 2.98 | 12.63% | 46.02% | 71.53% | 12.00%, 17.57%, 21.39% (187) | 1.01% | 0.94% |  |
| c6__otcB20_W0__R1 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c6__otcB20_W0__R1 | issuer_0 [share 50%, all records] | 5.59 | 48.5 | 4.50 | 2.51% | 11.97% | 23.11% | 2.20%, 5.88%, 14.86% (222) | 2.24% | 0.61% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_0 [share 50%, its own devices] | 5.64 | 50.1 | 4.52 | 4.93% | 23.50% | 45.34% | 4.35%, 6.34%, 14.86% (222) | 0.44% | 0.82% |  |
| c6__otcB20_W0__R1 | issuer_0 [share 50%, other issuers' devices] | 5.54 | 46.9 | 4.47 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (223) | 4.77% | 0.82% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_0_with_observer [share 50%, all records] | 5.57 | 47.7 | 3.87 | 4.60% | 20.39% | 35.51% | 4.63%, 6.70%, 8.96% (212) | 2.72% | 0.70% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_0_with_observer [share 50%, its own devices] | 5.56 | 47.5 | 3.85 | 5.82% | 21.44% | 35.37% | 5.98%, 7.87%, 8.96% (212) | 1.61% | 1.06% |  |
| c6__otcB20_W0__R1 | issuer_0_with_observer [share 50%, other issuers' devices] | 5.57 | 47.8 | 3.89 | 3.33% | 19.30% | 35.65% | 3.45%, 5.06%, 7.14% (210) | 4.01% | 0.98% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_0_with_first_relay [share 50%, all records] | 5.56 | 47.5 | 3.87 | 4.63% | 20.34% | 35.49% | 4.41%, 6.86%, 8.96% (212) | 2.79% | 0.77% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_0_with_first_relay [share 50%, its own devices] | 5.56 | 47.4 | 3.84 | 5.82% | 21.39% | 35.33% | 5.85%, 7.87%, 8.96% (212) | 1.63% | 1.07% |  |
| c6__otcB20_W0__R1 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 5.57 | 47.7 | 3.89 | 3.39% | 19.25% | 35.66% | 3.27%, 5.31%, 7.62% (210) | 4.09% | 0.93% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_0_with_destination | 4.72 | 26.7 | 3.54 | 8.23% | 34.55% | 58.45% | 7.96%, 10.14%, 14.08% (426) | 1.39% | 1.17% |  |
| c6__otcB20_W0__R1 | issuer_1 [share 30%, all records] | 4.83 | 28.9 | 3.77 | 2.69% | 13.74% | 16.39% | 0.00%, 6.16%, 16.91% (627) | 6.14% | 0.73% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1 [share 30%, its own devices] | 4.85 | 29.3 | 3.75 | 8.96% | 45.74% | 54.58% | 5.71%, 8.96%, 46.09% (230) | 3.75% | 1.43% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1 [share 30%, other issuers' devices] | 4.86 | 29.5 | 4.02 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 6.63% | 0.78% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1_with_observer [share 30%, all records] | 5.59 | 48.4 | 3.99 | 4.61% | 20.38% | 35.48% | 4.45%, 7.28%, 11.42% (219) | 2.16% | 0.68% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1_with_observer [share 30%, its own devices] | 5.58 | 48.2 | 3.96 | 6.87% | 21.89% | 35.33% | 6.74%, 9.69%, 11.65% (206) | 1.34% | 1.20% |  |
| c6__otcB20_W0__R1 | issuer_1_with_observer [share 30%, other issuers' devices] | 5.59 | 48.5 | 4.00 | 3.64% | 19.72% | 35.55% | 3.34%, 5.83%, 7.54% (411) | 3.10% | 0.84% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1_with_first_relay [share 30%, all records] | 5.59 | 48.3 | 3.99 | 4.68% | 20.37% | 35.40% | 4.47%, 7.28%, 11.42% (219) | 2.21% | 0.66% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1_with_first_relay [share 30%, its own devices] | 5.58 | 48.1 | 3.96 | 6.82% | 21.70% | 35.28% | 6.67%, 9.48%, 11.65% (206) | 1.41% | 1.17% |  |
| c6__otcB20_W0__R1 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 5.59 | 48.4 | 4.00 | 3.76% | 19.79% | 35.45% | 3.51%, 5.99%, 7.30% (411) | 3.13% | 0.80% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_1_with_destination | 3.98 | 16.2 | 2.97 | 12.82% | 51.07% | 79.76% | 12.38%, 17.34%, 18.18% (187) | 1.23% | 1.79% |  |
| c6__otcB20_W0__R1 | issuer_2 [share 20%, all records] | 4.31 | 20.2 | 3.63 | 2.44% | 8.37% | 13.94% | 0.00%, 4.03%, 45.30% (234) | 6.96% | 0.78% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_2 [share 20%, its own devices] | 4.37 | 21.0 | 3.65 | 12.85% | 44.06% | 73.36% | 6.95%, 9.12%, 45.30% (234) | 3.98% | 1.83% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_2 [share 20%, other issuers' devices] | 4.29 | 20.0 | 3.63 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 8.71% | 0.83% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_2_with_observer [share 20%, all records] | 5.61 | 48.9 | 4.06 | 4.82% | 20.88% | 35.70% | 4.81%, 7.04%, 8.68% (219) | 1.54% | 0.67% |  |
| c6__otcB20_W0__R1 | issuer_2_with_observer [share 20%, its own devices] | 5.60 | 48.8 | 4.03 | 7.47% | 22.25% | 34.94% | 7.14%, 9.58%, 11.28% (195) | 1.90% | 1.53% |  |
| c6__otcB20_W0__R1 | issuer_2_with_observer [share 20%, other issuers' devices] | 5.61 | 48.9 | 4.07 | 4.20% | 20.55% | 35.88% | 4.27%, 6.33%, 8.84% (215) | 2.17% | 0.79% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_2_with_first_relay [share 20%, all records] | 5.60 | 48.7 | 4.06 | 4.90% | 20.86% | 35.76% | 4.81%, 6.98%, 8.68% (219) | 1.50% | 0.69% |  |
| c6__otcB20_W0__R1 | issuer_2_with_first_relay [share 20%, its own devices] | 5.60 | 48.7 | 4.03 | 7.31% | 22.33% | 34.79% | 7.21%, 9.20%, 11.28% (195) | 1.80% | 1.53% |  |
| c6__otcB20_W0__R1 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 5.60 | 48.8 | 4.07 | 4.33% | 20.52% | 35.99% | 4.27%, 6.79%, 8.84% (215) | 2.11% | 0.71% | badly miscalibrated |
| c6__otcB20_W0__R1 | issuer_2_with_destination | 3.49 | 11.6 | 2.61 | 16.69% | 63.36% | 91.69% | 17.11%, 20.78%, 24.34% (189) | 1.87% | 2.33% |  |
| c6__otcB20_W0__R100 | observer | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.54% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.27% |  |
| c6__otcB20_W0__R100 | first_hop | 6.63 | 99.2 | 5.08 | 3.16% | 12.40% | 21.52% | 3.04%, 4.81%, 9.50% (6200) | 0.18% | 0.06% |  |
| c6__otcB20_W0__R100 | destination | 6.52 | 91.7 | 4.98 | 3.12% | 12.43% | 21.54% | 3.00%, 4.86%, 7.46% (362) | 0.23% | 0.29% |  |
| c6__otcB20_W0__R100 | destination_keyed | 5.06 | 35.9 | 3.76 | 7.69% | 28.19% | 47.31% | 7.52%, 10.47%, 16.02% (362) | 0.36% | 0.40% |  |
| c6__otcB20_W0__R100 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (254) | 0.00% | 0.00% |  |
| c6__otcB20_W0__R100 | issuer_0 [share 50%, all records] | 5.68 | 51.8 | 4.32 | 1.47% | 12.40% | 26.90% | 1.24%, 2.40%, 4.01% (274) | 3.79% | 0.37% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_0 [share 50%, its own devices] | 5.69 | 52.1 | 4.33 | 2.89% | 24.46% | 53.05% | 2.48%, 4.53%, 8.40% (131) | 2.44% | 0.47% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_0 [share 50%, other issuers' devices] | 5.72 | 53.1 | 4.83 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (154) | 3.58% | 0.40% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_0_with_observer [share 50%, all records] | 6.60 | 97.5 | 4.86 | 2.72% | 11.81% | 21.08% | 2.56%, 4.56%, 6.91% (362) | 0.87% | 0.30% |  |
| c6__otcB20_W0__R100 | issuer_0_with_observer [share 50%, its own devices] | 6.60 | 97.5 | 4.85 | 3.61% | 13.05% | 22.40% | 3.34%, 6.30%, 11.45% (131) | 0.31% | 0.40% |  |
| c6__otcB20_W0__R100 | issuer_0_with_observer [share 50%, other issuers' devices] | 6.60 | 97.5 | 4.86 | 1.81% | 10.53% | 19.72% | 1.37%, 4.05%, 6.25% (192) | 1.76% | 0.44% |  |
| c6__otcB20_W0__R100 | issuer_0_with_first_relay [share 50%, all records] | 6.60 | 97.2 | 4.85 | 2.72% | 11.79% | 21.08% | 2.59%, 4.49%, 6.91% (362) | 0.88% | 0.31% |  |
| c6__otcB20_W0__R100 | issuer_0_with_first_relay [share 50%, its own devices] | 6.60 | 97.2 | 4.85 | 3.62% | 13.08% | 22.36% | 3.32%, 6.16%, 12.00% (100) | 0.32% | 0.41% |  |
| c6__otcB20_W0__R100 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 6.60 | 97.2 | 4.85 | 1.79% | 10.46% | 19.76% | 1.36%, 4.07%, 6.25% (192) | 1.83% | 0.40% |  |
| c6__otcB20_W0__R100 | issuer_0_with_destination | 5.74 | 53.8 | 4.53 | 4.89% | 20.66% | 35.66% | 4.60%, 7.55%, 12.21% (131) | 0.57% | 0.45% |  |
| c6__otcB20_W0__R100 | issuer_1 [share 30%, all records] | 4.93 | 30.8 | 3.80 | 1.80% | 13.54% | 17.04% | 1.17%, 2.36%, 4.30% (256) | 6.32% | 0.42% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_1 [share 30%, its own devices] | 4.94 | 31.1 | 3.81 | 6.02% | 45.21% | 56.88% | 3.91%, 7.69%, 12.70% (63) | 3.29% | 0.76% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_1 [share 30%, other issuers' devices] | 4.96 | 31.6 | 4.22 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (145) | 5.52% | 0.44% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_1_with_observer [share 30%, all records] | 6.62 | 98.3 | 4.95 | 2.85% | 12.06% | 21.18% | 2.66%, 4.66%, 6.94% (346) | 0.54% | 0.26% |  |
| c6__otcB20_W0__R100 | issuer_1_with_observer [share 30%, its own devices] | 6.62 | 98.3 | 4.94 | 4.19% | 13.22% | 21.81% | 3.90%, 8.28%, 15.91% (88) | 1.00% | 0.53% |  |
| c6__otcB20_W0__R100 | issuer_1_with_observer [share 30%, other issuers' devices] | 6.62 | 98.3 | 4.95 | 2.28% | 11.56% | 20.91% | 2.00%, 4.03%, 8.07% (161) | 1.09% | 0.34% |  |
| c6__otcB20_W0__R100 | issuer_1_with_first_relay [share 30%, all records] | 6.61 | 98.0 | 4.95 | 2.86% | 12.03% | 21.22% | 2.67%, 4.72%, 6.94% (346) | 0.56% | 0.27% |  |
| c6__otcB20_W0__R100 | issuer_1_with_first_relay [share 30%, its own devices] | 6.61 | 98.0 | 4.94 | 4.18% | 13.24% | 21.95% | 3.61%, 8.30%, 15.91% (88) | 0.88% | 0.56% |  |
| c6__otcB20_W0__R100 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 6.61 | 98.1 | 4.95 | 2.30% | 11.51% | 20.91% | 2.05%, 4.21%, 8.07% (161) | 1.11% | 0.34% |  |
| c6__otcB20_W0__R100 | issuer_1_with_destination | 5.00 | 32.3 | 3.91 | 7.54% | 30.17% | 52.09% | 7.14%, 12.12%, 21.59% (88) | 0.79% | 0.71% |  |
| c6__otcB20_W0__R100 | issuer_2 [share 20%, all records] | 4.25 | 19.6 | 3.39 | 2.16% | 10.55% | 11.16% | 0.93%, 2.08%, 7.14% (336) | 9.34% | 0.47% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_2 [share 20%, its own devices] | 4.29 | 20.0 | 3.39 | 11.16% | 54.57% | 57.74% | 4.76%, 10.96%, 22.86% (35) | 4.90% | 1.15% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_2 [share 20%, other issuers' devices] | 4.29 | 20.0 | 3.71 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (209) | 8.03% | 0.51% | badly miscalibrated |
| c6__otcB20_W0__R100 | issuer_2_with_observer [share 20%, all records] | 6.62 | 98.7 | 4.99 | 2.97% | 12.07% | 21.30% | 2.73%, 4.70%, 9.35% (310) | 0.38% | 0.27% |  |
| c6__otcB20_W0__R100 | issuer_2_with_observer [share 20%, its own devices] | 6.62 | 98.6 | 4.98 | 4.47% | 13.68% | 22.51% | 4.11%, 8.86%, 16.67% (48) | 1.50% | 0.63% |  |
| c6__otcB20_W0__R100 | issuer_2_with_observer [share 20%, other issuers' devices] | 6.62 | 98.7 | 4.99 | 2.62% | 11.69% | 21.01% | 2.39%, 4.45%, 8.02% (262) | 0.70% | 0.31% |  |
| c6__otcB20_W0__R100 | issuer_2_with_first_relay [share 20%, all records] | 6.62 | 98.4 | 4.99 | 2.95% | 12.07% | 21.34% | 2.79%, 4.56%, 9.35% (310) | 0.33% | 0.27% |  |
| c6__otcB20_W0__R100 | issuer_2_with_first_relay [share 20%, its own devices] | 6.62 | 98.3 | 4.97 | 4.44% | 13.71% | 22.59% | 4.08%, 8.86%, 16.67% (48) | 1.57% | 0.60% |  |
| c6__otcB20_W0__R100 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 6.62 | 98.5 | 4.99 | 2.59% | 11.68% | 21.04% | 2.40%, 4.24%, 8.02% (262) | 0.66% | 0.31% |  |
| c6__otcB20_W0__R100 | issuer_2_with_destination | 4.36 | 20.9 | 3.38 | 11.29% | 41.83% | 68.87% | 10.56%, 17.97%, 28.57% (56) | 1.39% | 1.12% |  |
| c6__otcB5_W0__R1 | observer | 5.63 | 49.8 | 4.24 | 5.25% | 21.15% | 36.12% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.67% |  |
| c6__otcB5_W0__R1 | first_hop | 5.63 | 49.7 | 4.24 | 5.27% | 21.13% | 36.06% | 5.37%, 7.88%, 9.77% (4380) | 0.35% | 0.14% |  |
| c6__otcB5_W0__R1 | destination | 5.52 | 46.0 | 4.13 | 5.41% | 21.49% | 36.36% | 5.50%, 7.94%, 9.59% (219) | 0.49% | 0.67% |  |
| c6__otcB5_W0__R1 | destination_keyed | 4.10 | 18.4 | 2.98 | 12.63% | 46.02% | 71.53% | 12.00%, 17.57%, 21.39% (187) | 1.01% | 0.94% |  |
| c6__otcB5_W0__R1 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c6__otcB5_W0__R1 | issuer_0 [share 50%, all records] | 5.50 | 45.4 | 4.09 | 3.16% | 12.30% | 19.73% | 2.70%, 7.34%, 11.59% (207) | 2.79% | 0.64% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_0 [share 50%, its own devices] | 5.54 | 46.9 | 4.13 | 6.20% | 24.15% | 38.71% | 5.56%, 8.49%, 11.59% (207) | 0.72% | 0.93% |  |
| c6__otcB5_W0__R1 | issuer_0 [share 50%, other issuers' devices] | 5.45 | 43.9 | 4.04 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (223) | 6.13% | 0.95% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_0_with_observer [share 50%, all records] | 5.78 | 54.9 | 4.26 | 4.19% | 18.53% | 34.09% | 3.41%, 9.99%, 14.15% (212) | 1.24% | 0.64% |  |
| c6__otcB5_W0__R1 | issuer_0_with_observer [share 50%, its own devices] | 5.77 | 54.8 | 4.25 | 7.52% | 24.46% | 36.76% | 7.18%, 11.57%, 14.15% (212) | 2.13% | 0.87% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_0_with_observer [share 50%, other issuers' devices] | 5.78 | 55.1 | 4.28 | 0.74% | 12.37% | 31.31% | 0.50%, 1.81%, 3.20% (219) | 4.57% | 0.80% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_0_with_first_relay [share 50%, all records] | 5.77 | 54.8 | 4.26 | 4.19% | 18.51% | 34.01% | 3.62%, 10.26%, 14.62% (212) | 1.24% | 0.62% |  |
| c6__otcB5_W0__R1 | issuer_0_with_first_relay [share 50%, its own devices] | 5.77 | 54.6 | 4.24 | 7.54% | 24.39% | 36.69% | 7.03%, 11.57%, 14.62% (212) | 2.13% | 0.88% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 5.78 | 55.0 | 4.27 | 0.71% | 12.41% | 31.23% | 0.50%, 1.70%, 3.20% (219) | 4.58% | 0.88% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_0_with_destination | 4.62 | 24.8 | 3.24 | 8.09% | 32.17% | 57.64% | 7.78%, 11.22%, 14.59% (185) | 2.77% | 1.16% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_1 [share 30%, all records] | 4.78 | 27.9 | 3.49 | 2.85% | 10.53% | 16.54% | 0.00%, 8.70%, 15.07% (219) | 6.24% | 0.78% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_1 [share 30%, its own devices] | 4.80 | 28.3 | 3.51 | 9.50% | 35.05% | 55.07% | 9.05%, 12.89%, 15.07% (219) | 0.86% | 1.39% |  |
| c6__otcB5_W0__R1 | issuer_1 [share 30%, other issuers' devices] | 4.77 | 27.7 | 3.49 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 9.12% | 0.93% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_1_with_observer [share 30%, all records] | 5.80 | 56.1 | 4.38 | 3.96% | 18.98% | 34.76% | 2.43%, 10.13%, 17.35% (219) | 1.09% | 0.59% |  |
| c6__otcB5_W0__R1 | issuer_1_with_observer [share 30%, its own devices] | 5.48 | 44.9 | 3.58 | 10.62% | 26.80% | 38.15% | 10.14%, 13.10%, 17.35% (219) | 2.01% | 1.36% |  |
| c6__otcB5_W0__R1 | issuer_1_with_observer [share 30%, other issuers' devices] | 5.81 | 56.1 | 4.39 | 1.10% | 15.62% | 33.31% | 0.86%, 2.46%, 4.19% (215) | 3.91% | 0.69% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_1_with_first_relay [share 30%, all records] | 5.80 | 55.9 | 4.38 | 4.02% | 18.99% | 34.72% | 2.19%, 9.82%, 17.35% (219) | 1.14% | 0.60% |  |
| c6__otcB5_W0__R1 | issuer_1_with_first_relay [share 30%, its own devices] | 5.47 | 44.7 | 3.58 | 10.67% | 26.65% | 38.09% | 10.14%, 13.57%, 17.35% (219) | 1.98% | 1.36% |  |
| c6__otcB5_W0__R1 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 5.80 | 56.0 | 4.39 | 1.16% | 15.70% | 33.28% | 0.98%, 2.24%, 4.19% (215) | 3.92% | 0.72% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_1_with_destination | 3.88 | 15.2 | 2.69 | 12.84% | 49.32% | 79.53% | 12.56%, 16.72%, 21.46% (219) | 3.31% | 1.84% |  |
| c6__otcB5_W0__R1 | issuer_2 [share 20%, all records] | 4.22 | 19.0 | 3.07 | 2.52% | 8.03% | 12.14% | 0.00%, 6.73%, 20.51% (234) | 9.80% | 0.92% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2 [share 20%, its own devices] | 4.28 | 19.7 | 3.10 | 13.24% | 42.26% | 63.88% | 12.95%, 17.18%, 20.51% (234) | 1.39% | 2.06% |  |
| c6__otcB5_W0__R1 | issuer_2 [share 20%, other issuers' devices] | 4.21 | 18.8 | 3.07 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 12.39% | 0.94% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_observer [share 20%, all records] | 5.53 | 46.6 | 3.75 | 4.06% | 19.71% | 35.10% | 2.36%, 8.09%, 14.42% (215) | 3.85% | 0.71% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_observer [share 20%, its own devices] | 5.52 | 46.2 | 3.68 | 13.35% | 28.73% | 38.47% | 13.85%, 15.91%, 16.67% (198) | 5.10% | 1.78% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_observer [share 20%, other issuers' devices] | 5.68 | 51.8 | 4.14 | 1.88% | 17.59% | 34.31% | 1.52%, 3.27%, 5.16% (213) | 4.28% | 0.78% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_first_relay [share 20%, all records] | 5.53 | 46.4 | 3.75 | 4.07% | 19.67% | 35.21% | 2.36%, 8.09%, 14.42% (215) | 3.86% | 0.71% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_first_relay [share 20%, its own devices] | 5.52 | 46.1 | 3.67 | 13.32% | 28.81% | 38.94% | 13.96%, 16.11%, 16.67% (198) | 4.97% | 1.78% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 5.68 | 51.7 | 4.13 | 1.89% | 17.52% | 34.34% | 1.63%, 3.58%, 4.69% (213) | 4.28% | 0.75% | badly miscalibrated |
| c6__otcB5_W0__R1 | issuer_2_with_destination | 3.39 | 10.8 | 2.33 | 16.82% | 62.78% | 91.07% | 17.12%, 20.04%, 20.95% (210) | 3.91% | 2.54% |  |
| c6__otcB5_W0__R100 | observer | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.54% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.27% |  |
| c6__otcB5_W0__R100 | first_hop | 6.63 | 99.2 | 5.08 | 3.16% | 12.40% | 21.52% | 3.04%, 4.81%, 9.50% (6200) | 0.18% | 0.06% |  |
| c6__otcB5_W0__R100 | destination | 6.52 | 91.7 | 4.98 | 3.12% | 12.43% | 21.54% | 3.00%, 4.86%, 7.46% (362) | 0.23% | 0.29% |  |
| c6__otcB5_W0__R100 | destination_keyed | 5.06 | 35.9 | 3.76 | 7.69% | 28.19% | 47.31% | 7.52%, 10.47%, 16.02% (362) | 0.36% | 0.40% |  |
| c6__otcB5_W0__R100 | first_relay_with_destination | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (254) | 0.00% | 0.00% |  |
| c6__otcB5_W0__R100 | issuer_0 [share 50%, all records] | 6.48 | 89.6 | 4.94 | 1.72% | 7.40% | 12.58% | 1.65%, 2.88%, 4.61% (217) | 1.56% | 0.30% |  |
| c6__otcB5_W0__R100 | issuer_0 [share 50%, its own devices] | 6.49 | 90.0 | 4.95 | 3.38% | 14.59% | 24.82% | 3.33%, 5.52%, 7.44% (121) | 0.17% | 0.38% |  |
| c6__otcB5_W0__R100 | issuer_0 [share 50%, other issuers' devices] | 6.48 | 89.3 | 4.93 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (154) | 3.29% | 0.41% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_0_with_observer [share 50%, all records] | 6.77 | 109.3 | 5.02 | 2.21% | 9.33% | 18.35% | 2.06%, 3.45%, 5.90% (322) | 0.94% | 0.29% |  |
| c6__otcB5_W0__R100 | issuer_0_with_observer [share 50%, its own devices] | 6.77 | 109.2 | 5.01 | 4.30% | 15.77% | 24.67% | 4.01%, 6.65%, 11.76% (170) | 1.15% | 0.39% |  |
| c6__otcB5_W0__R100 | issuer_0_with_observer [share 50%, other issuers' devices] | 6.77 | 109.4 | 5.02 | 0.05% | 2.71% | 11.86% | 0.00%, 0.00%, 2.27% (88) | 3.09% | 0.38% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_0_with_first_relay [share 50%, all records] | 6.77 | 109.0 | 5.01 | 2.19% | 9.36% | 18.35% | 2.04%, 3.43%, 5.59% (322) | 0.97% | 0.29% |  |
| c6__otcB5_W0__R100 | issuer_0_with_first_relay [share 50%, its own devices] | 6.76 | 108.9 | 5.01 | 4.26% | 15.80% | 24.63% | 4.03%, 6.75%, 11.76% (170) | 1.10% | 0.40% |  |
| c6__otcB5_W0__R100 | issuer_0_with_first_relay [share 50%, other issuers' devices] | 6.77 | 109.1 | 5.02 | 0.05% | 2.73% | 11.88% | 0.00%, 0.00%, 2.27% (88) | 3.10% | 0.40% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_0_with_destination | 5.60 | 48.9 | 4.00 | 4.41% | 17.84% | 32.23% | 4.24%, 6.85%, 10.00% (170) | 1.98% | 0.54% |  |
| c6__otcB5_W0__R100 | issuer_1 [share 30%, all records] | 5.71 | 52.8 | 4.26 | 1.61% | 6.41% | 11.32% | 1.46%, 2.84%, 4.40% (318) | 3.67% | 0.35% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_1 [share 30%, its own devices] | 5.73 | 53.3 | 4.27 | 5.38% | 21.39% | 37.78% | 4.76%, 8.67%, 17.05% (88) | 0.53% | 0.62% |  |
| c6__otcB5_W0__R100 | issuer_1 [share 30%, other issuers' devices] | 5.71 | 52.6 | 4.25 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (145) | 5.30% | 0.45% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_1_with_observer [share 30%, all records] | 6.80 | 112.0 | 5.14 | 2.04% | 9.99% | 19.68% | 1.89%, 3.51%, 6.05% (347) | 0.86% | 0.26% |  |
| c6__otcB5_W0__R100 | issuer_1_with_observer [share 30%, its own devices] | 6.47 | 89.2 | 4.22 | 6.21% | 19.50% | 26.98% | 5.77%, 10.67%, 17.81% (73) | 0.68% | 0.64% |  |
| c6__otcB5_W0__R100 | issuer_1_with_observer [share 30%, other issuers' devices] | 6.81 | 112.0 | 5.15 | 0.26% | 5.92% | 16.56% | 0.00%, 0.88%, 2.56% (156) | 2.63% | 0.33% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_1_with_first_relay [share 30%, all records] | 6.80 | 111.6 | 5.14 | 2.06% | 9.99% | 19.71% | 1.91%, 3.51%, 5.93% (236) | 0.88% | 0.26% |  |
| c6__otcB5_W0__R100 | issuer_1_with_first_relay [share 30%, its own devices] | 6.47 | 89.0 | 4.22 | 6.27% | 19.46% | 27.02% | 5.77%, 10.77%, 17.81% (73) | 0.71% | 0.72% |  |
| c6__otcB5_W0__R100 | issuer_1_with_first_relay [share 30%, other issuers' devices] | 6.80 | 111.7 | 5.14 | 0.26% | 5.94% | 16.58% | 0.00%, 0.87%, 2.56% (156) | 2.64% | 0.35% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_1_with_destination | 4.86 | 29.5 | 3.41 | 6.54% | 27.61% | 49.50% | 6.35%, 10.71%, 19.18% (73) | 3.14% | 0.89% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2 [share 20%, all records] | 5.07 | 34.1 | 3.71 | 1.48% | 6.03% | 10.42% | 1.30%, 2.78%, 5.33% (244) | 6.32% | 0.43% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2 [share 20%, its own devices] | 5.11 | 34.8 | 3.74 | 7.66% | 31.18% | 53.91% | 7.14%, 12.60%, 17.17% (99) | 0.50% | 0.97% |  |
| c6__otcB5_W0__R100 | issuer_2 [share 20%, other issuers' devices] | 5.07 | 34.0 | 3.70 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (209) | 7.83% | 0.46% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_observer [share 20%, all records] | 6.53 | 92.6 | 4.39 | 2.12% | 10.90% | 20.35% | 2.00%, 3.53%, 6.35% (362) | 2.97% | 0.34% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_observer [share 20%, its own devices] | 6.52 | 92.0 | 4.35 | 8.54% | 22.00% | 28.61% | 7.74%, 14.29%, 23.33% (30) | 3.29% | 0.83% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_observer [share 20%, other issuers' devices] | 6.82 | 113.4 | 5.25 | 0.59% | 8.24% | 18.37% | 0.43%, 1.45%, 3.65% (219) | 2.21% | 0.28% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_first_relay [share 20%, all records] | 6.52 | 92.3 | 4.39 | 2.13% | 10.92% | 20.38% | 2.06%, 3.55%, 6.35% (362) | 2.98% | 0.36% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_first_relay [share 20%, its own devices] | 6.51 | 91.7 | 4.35 | 8.58% | 22.06% | 28.52% | 8.11%, 14.29%, 23.33% (30) | 3.32% | 0.78% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_first_relay [share 20%, other issuers' devices] | 6.82 | 113.1 | 5.25 | 0.58% | 8.25% | 18.43% | 0.42%, 1.43%, 4.11% (219) | 2.18% | 0.29% | badly miscalibrated |
| c6__otcB5_W0__R100 | issuer_2_with_destination | 4.23 | 19.1 | 2.91 | 9.84% | 40.37% | 67.40% | 9.43%, 15.33%, 24.14% (29) | 3.92% | 1.28% | badly miscalibrated |
| c6__otcB100_W0__R1 | K records, K = 1 | 5.63 | 49.8 | 4.24 | 5.25% | 21.16% | 36.15% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.72% |  |
| c6__otcB100_W0__R1 | K records, K = 2 | 4.79 | 28.0 | 3.08 | 7.30% | 31.30% | 54.84% | 7.48%, 10.51%, 13.64% (88) | 5.11% | 1.37% | badly miscalibrated |
| c6__otcB100_W0__R1 | K records, K = 3 | 3.97 | 16.2 | 2.30 | 11.31% | 48.38% | 72.14% | 11.43%, 16.05%, 26.03% (73) | 10.46% | 2.00% | badly miscalibrated |
| c6__otcB100_W0__R1 | K records, K = 5 | 2.58 | 6.5 | 1.34 | 29.46% | 79.43% | 95.97% | 29.73%, 41.41%, 47.62% (42) | 12.87% | 2.91% | badly miscalibrated |
| c6__otcB100_W0__R1 | K records, K = 10 | 0.62 | 1.7 | 0.30 | 81.25% | 99.90% | 100.00% | 81.58%, 90.74%, 100.00% (20) | 2.51% | 2.46% |  |
| c6__otcB100_W0__R1 | K records, K = 20 | 0.01 | 1.0 | 0.00 | 99.69% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (10) | 0.10% | 0.31% |  |
| c6__otcB100_W0__R100 | K records, K = 1 | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.55% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.29% |  |
| c6__otcB100_W0__R100 | K records, K = 2 | 5.77 | 55.2 | 3.78 | 4.39% | 18.52% | 33.26% | 4.18%, 6.77%, 10.49% (162) | 3.19% | 0.63% | badly miscalibrated |
| c6__otcB100_W0__R100 | K records, K = 3 | 4.91 | 30.8 | 2.88 | 7.01% | 30.71% | 51.53% | 6.96%, 10.73%, 15.56% (90) | 7.49% | 1.09% | badly miscalibrated |
| c6__otcB100_W0__R100 | K records, K = 5 | 3.41 | 11.4 | 1.77 | 21.02% | 64.40% | 84.67% | 20.48%, 30.09%, 45.71% (35) | 11.11% | 1.86% | badly miscalibrated |
| c6__otcB1_W0__R1 | K records, K = 1 | 5.63 | 49.8 | 4.24 | 5.25% | 21.16% | 36.15% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.72% |  |
| c6__otcB1_W0__R1 | K records, K = 2 | 4.79 | 28.0 | 3.08 | 7.30% | 31.30% | 54.84% | 7.48%, 10.51%, 13.64% (88) | 5.11% | 1.37% | badly miscalibrated |
| c6__otcB1_W0__R1 | K records, K = 3 | 3.97 | 16.2 | 2.30 | 11.31% | 48.38% | 72.14% | 11.43%, 16.05%, 26.03% (73) | 10.46% | 2.00% | badly miscalibrated |
| c6__otcB1_W0__R1 | K records, K = 5 | 2.58 | 6.5 | 1.34 | 29.46% | 79.43% | 95.97% | 29.73%, 41.41%, 47.62% (42) | 12.87% | 2.91% | badly miscalibrated |
| c6__otcB1_W0__R1 | K records, K = 10 | 0.62 | 1.7 | 0.30 | 81.25% | 99.90% | 100.00% | 81.58%, 90.74%, 100.00% (20) | 2.51% | 2.46% |  |
| c6__otcB1_W0__R1 | K records, K = 20 | 0.01 | 1.0 | 0.00 | 99.69% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (10) | 0.10% | 0.31% |  |
| c6__otcB1_W0__R100 | K records, K = 1 | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.55% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.29% |  |
| c6__otcB1_W0__R100 | K records, K = 2 | 5.77 | 55.2 | 3.78 | 4.39% | 18.52% | 33.26% | 4.18%, 6.77%, 10.49% (162) | 3.19% | 0.63% | badly miscalibrated |
| c6__otcB1_W0__R100 | K records, K = 3 | 4.91 | 30.8 | 2.88 | 7.01% | 30.71% | 51.53% | 6.96%, 10.73%, 15.56% (90) | 7.49% | 1.09% | badly miscalibrated |
| c6__otcB1_W0__R100 | K records, K = 5 | 3.41 | 11.4 | 1.77 | 21.02% | 64.40% | 84.67% | 20.48%, 30.09%, 45.71% (35) | 11.11% | 1.86% | badly miscalibrated |
| c6__otcB20_W0__R1 | K records, K = 1 | 5.63 | 49.8 | 4.24 | 5.25% | 21.16% | 36.15% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.72% |  |
| c6__otcB20_W0__R1 | K records, K = 2 | 4.79 | 28.0 | 3.08 | 7.30% | 31.30% | 54.84% | 7.48%, 10.51%, 13.64% (88) | 5.11% | 1.37% | badly miscalibrated |
| c6__otcB20_W0__R1 | K records, K = 3 | 3.97 | 16.2 | 2.30 | 11.31% | 48.38% | 72.14% | 11.43%, 16.05%, 26.03% (73) | 10.46% | 2.00% | badly miscalibrated |
| c6__otcB20_W0__R1 | K records, K = 5 | 2.58 | 6.5 | 1.34 | 29.46% | 79.43% | 95.97% | 29.73%, 41.41%, 47.62% (42) | 12.87% | 2.91% | badly miscalibrated |
| c6__otcB20_W0__R1 | K records, K = 10 | 0.62 | 1.7 | 0.30 | 81.25% | 99.90% | 100.00% | 81.58%, 90.74%, 100.00% (20) | 2.51% | 2.46% |  |
| c6__otcB20_W0__R1 | K records, K = 20 | 0.01 | 1.0 | 0.00 | 99.69% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (10) | 0.10% | 0.31% |  |
| c6__otcB20_W0__R100 | K records, K = 1 | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.55% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.29% |  |
| c6__otcB20_W0__R100 | K records, K = 2 | 5.77 | 55.2 | 3.78 | 4.39% | 18.52% | 33.26% | 4.18%, 6.77%, 10.49% (162) | 3.19% | 0.63% | badly miscalibrated |
| c6__otcB20_W0__R100 | K records, K = 3 | 4.91 | 30.8 | 2.88 | 7.01% | 30.71% | 51.53% | 6.96%, 10.73%, 15.56% (90) | 7.49% | 1.09% | badly miscalibrated |
| c6__otcB20_W0__R100 | K records, K = 5 | 3.41 | 11.4 | 1.77 | 21.02% | 64.40% | 84.67% | 20.48%, 30.09%, 45.71% (35) | 11.11% | 1.86% | badly miscalibrated |
| c6__otcB5_W0__R1 | K records, K = 1 | 5.63 | 49.8 | 4.24 | 5.25% | 21.16% | 36.15% | 5.35%, 8.01%, 9.59% (219) | 0.38% | 0.72% |  |
| c6__otcB5_W0__R1 | K records, K = 2 | 4.79 | 28.0 | 3.08 | 7.30% | 31.30% | 54.84% | 7.48%, 10.51%, 13.64% (88) | 5.11% | 1.37% | badly miscalibrated |
| c6__otcB5_W0__R1 | K records, K = 3 | 3.97 | 16.2 | 2.30 | 11.31% | 48.38% | 72.14% | 11.43%, 16.05%, 26.03% (73) | 10.46% | 2.00% | badly miscalibrated |
| c6__otcB5_W0__R1 | K records, K = 5 | 2.58 | 6.5 | 1.34 | 29.46% | 79.43% | 95.97% | 29.73%, 41.41%, 47.62% (42) | 12.87% | 2.91% | badly miscalibrated |
| c6__otcB5_W0__R1 | K records, K = 10 | 0.62 | 1.7 | 0.30 | 81.25% | 99.90% | 100.00% | 81.58%, 90.74%, 100.00% (20) | 2.51% | 2.46% |  |
| c6__otcB5_W0__R1 | K records, K = 20 | 0.01 | 1.0 | 0.00 | 99.69% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (10) | 0.10% | 0.31% |  |
| c6__otcB5_W0__R100 | K records, K = 1 | 6.63 | 99.5 | 5.09 | 3.17% | 12.41% | 21.55% | 3.03%, 4.88%, 9.68% (310) | 0.20% | 0.29% |  |
| c6__otcB5_W0__R100 | K records, K = 2 | 5.77 | 55.2 | 3.78 | 4.39% | 18.52% | 33.26% | 4.18%, 6.77%, 10.49% (162) | 3.19% | 0.63% | badly miscalibrated |
| c6__otcB5_W0__R100 | K records, K = 3 | 4.91 | 30.8 | 2.88 | 7.01% | 30.71% | 51.53% | 6.96%, 10.73%, 15.56% (90) | 7.49% | 1.09% | badly miscalibrated |
| c6__otcB5_W0__R100 | K records, K = 5 | 3.41 | 11.4 | 1.77 | 21.02% | 64.40% | 84.67% | 20.48%, 30.09%, 45.71% (35) | 11.11% | 1.86% | badly miscalibrated |
| c6_dest__cp_delay1800__R1 | observer [all records] | 6.05 | 66.7 | 4.86 | 4.31% | 16.91% | 29.49% | 4.02%, 6.69%, 9.05% (221) | 0.86% | 0.51% |  |
| c6_dest__cp_delay1800__R1 | observer [records the node delayed] | 6.46 | 88.0 | 6.19 | 1.12% | 4.74% | 9.36% | 0.00%, 3.70%, 10.00% (20) | 0.53% | 1.01% |  |
| c6_dest__cp_delay1800__R1 | observer [other records] | 5.95 | 61.9 | 4.58 | 4.72% | 18.51% | 32.13% | 4.46%, 7.55%, 10.17% (177) | 0.63% | 0.58% |  |
| c6_dest__cp_delay1800__R1 | delaying_destination | 5.68 | 51.9 | 4.12 | 5.41% | 20.79% | 35.30% | 4.65%, 12.44%, 25.00% (20) | 1.54% | 2.08% |  |
| c6_dest__cp_delay1800__R100 | observer [all records] | 7.17 | 144.0 | 6.05 | 2.30% | 9.60% | 17.06% | 2.30%, 2.64%, 2.90% (10415) | 0.79% | 0.04% |  |
| c6_dest__cp_delay1800__R100 | observer [records the node delayed] | 7.48 | 178.2 | 7.20 | 0.49% | 2.44% | 4.89% | 0.49%, 0.75%, 1.21% (1156) | 0.20% | 0.06% |  |
| c6_dest__cp_delay1800__R100 | observer [other records] | 6.95 | 124.0 | 5.45 | 2.55% | 10.56% | 18.69% | 2.54%, 2.92%, 3.23% (7178) | 0.23% | 0.05% |  |
| c6_dest__cp_delay1800__R100 | delaying_destination | 6.87 | 117.1 | 5.33 | 2.78% | 11.45% | 20.29% | 2.75%, 3.45%, 4.53% (1149) | 0.27% | 0.13% |  |
| c6_dest__cp_delay600__R1 | observer [all records] | 5.95 | 61.8 | 4.58 | 4.48% | 17.85% | 30.92% | 4.07%, 6.89%, 10.24% (205) | 0.49% | 0.57% |  |
| c6_dest__cp_delay600__R1 | observer [records the node delayed] | 6.30 | 78.6 | 5.54 | 2.58% | 12.85% | 21.70% | 2.22%, 7.93%, 11.11% (18) | 0.69% | 1.28% |  |
| c6_dest__cp_delay600__R1 | observer [other records] | 5.95 | 61.9 | 4.58 | 4.72% | 18.51% | 32.13% | 4.46%, 7.55%, 10.17% (177) | 0.63% | 0.58% |  |
| c6_dest__cp_delay600__R1 | delaying_destination | 5.67 | 51.8 | 4.11 | 5.53% | 21.29% | 35.63% | 4.76%, 12.44%, 25.00% (20) | 1.58% | 1.98% |  |
| c6_dest__cp_delay600__R100 | observer [all records] | 6.95 | 124.0 | 5.45 | 2.41% | 10.04% | 17.86% | 2.40%, 2.78%, 3.08% (10415) | 0.10% | 0.04% |  |
| c6_dest__cp_delay600__R100 | observer [records the node delayed] | 7.31 | 158.6 | 6.49 | 1.38% | 6.16% | 11.64% | 1.36%, 1.88%, 2.27% (1143) | 0.27% | 0.09% |  |
| c6_dest__cp_delay600__R100 | observer [other records] | 6.95 | 124.0 | 5.45 | 2.55% | 10.56% | 18.69% | 2.54%, 2.92%, 3.23% (7178) | 0.23% | 0.05% |  |
| c6_dest__cp_delay600__R100 | delaying_destination | 6.86 | 116.8 | 5.33 | 2.82% | 11.61% | 20.53% | 2.81%, 3.49%, 4.53% (1149) | 0.30% | 0.12% |  |
| c6_dest__cp_drop_m1800__R1 | observer [all records] | 6.03 | 65.3 | 4.67 | 4.44% | 17.33% | 30.48% | 4.47%, 6.46%, 9.76% (205) | 0.64% | 0.53% |  |
| c6_dest__cp_drop_m1800__R1 | observer [other records] | 6.03 | 65.3 | 4.67 | 4.44% | 17.33% | 30.48% | 4.47%, 6.46%, 9.76% (205) | 0.64% | 0.53% |  |
| c6_dest__cp_drop_m1800__R1 | drop_link | 5.42 | 42.9 | 3.64 | 9.17% | 32.71% | 50.62% | 9.09%, 17.38%, 26.09% (23) | 1.86% | 2.22% |  |
| c6_dest__cp_drop_m1800__R100 | observer [all records] | 7.03 | 131.1 | 5.54 | 2.39% | 9.97% | 17.76% | 2.38%, 2.69%, 3.15% (9558) | 0.21% | 0.04% |  |
| c6_dest__cp_drop_m1800__R100 | observer [other records] | 7.03 | 131.1 | 5.54 | 2.39% | 9.97% | 17.76% | 2.38%, 2.69%, 3.15% (9558) | 0.21% | 0.04% |  |
| c6_dest__cp_drop_m1800__R100 | drop_link | 6.40 | 84.6 | 4.39 | 5.43% | 19.78% | 32.38% | 5.39%, 6.38%, 7.19% (1099) | 0.52% | 0.17% |  |
| c6_dest__cp_drop_m21600__R1 | observer [all records] | 6.02 | 65.0 | 4.66 | 4.58% | 17.31% | 30.46% | 4.55%, 6.90%, 12.04% (216) | 0.74% | 0.55% |  |
| c6_dest__cp_drop_m21600__R1 | observer [other records] | 6.02 | 65.0 | 4.66 | 4.58% | 17.31% | 30.46% | 4.55%, 6.90%, 12.04% (216) | 0.74% | 0.55% |  |
| c6_dest__cp_drop_m21600__R1 | drop_link | 5.41 | 42.7 | 3.65 | 9.55% | 32.69% | 51.78% | 8.62%, 17.54%, 28.57% (28) | 2.33% | 2.25% |  |
| c6_dest__cp_drop_m21600__R100 | observer [all records] | 7.03 | 130.4 | 5.53 | 2.40% | 10.00% | 17.84% | 2.38%, 2.68%, 3.05% (9408) | 0.21% | 0.04% |  |
| c6_dest__cp_drop_m21600__R100 | observer [other records] | 7.03 | 130.4 | 5.53 | 2.40% | 10.00% | 17.84% | 2.38%, 2.68%, 3.05% (9408) | 0.21% | 0.04% |  |
| c6_dest__cp_drop_m21600__R100 | drop_link | 6.39 | 84.1 | 4.40 | 5.81% | 20.64% | 33.54% | 5.76%, 6.86%, 7.90% (1126) | 0.91% | 0.17% |  |
| c6_dest__cp_drop_m3600__R1 | observer [all records] | 6.03 | 65.2 | 4.66 | 4.21% | 17.63% | 30.65% | 3.89%, 6.97%, 10.90% (211) | 0.44% | 0.55% |  |
| c6_dest__cp_drop_m3600__R1 | observer [other records] | 6.03 | 65.2 | 4.66 | 4.21% | 17.63% | 30.65% | 3.89%, 6.97%, 10.90% (211) | 0.44% | 0.55% |  |
| c6_dest__cp_drop_m3600__R1 | drop_link | 5.06 | 34.7 | 3.20 | 9.77% | 32.35% | 50.25% | 9.09%, 16.67%, 34.62% (26) | 3.53% | 2.59% | badly miscalibrated |
| c6_dest__cp_drop_m3600__R100 | observer [all records] | 7.03 | 131.0 | 5.54 | 2.39% | 9.96% | 17.73% | 2.37%, 2.73%, 3.09% (9407) | 0.21% | 0.04% |  |
| c6_dest__cp_drop_m3600__R100 | observer [other records] | 7.03 | 131.0 | 5.54 | 2.39% | 9.96% | 17.73% | 2.37%, 2.73%, 3.09% (9407) | 0.21% | 0.04% |  |
| c6_dest__cp_drop_m3600__R100 | drop_link | 6.40 | 84.7 | 4.40 | 5.55% | 20.18% | 32.97% | 5.51%, 6.50%, 7.69% (1053) | 0.66% | 0.18% |  |
| c6_dest__cp_drop_m7200__R1 | observer [all records] | 6.03 | 65.2 | 4.67 | 4.17% | 16.85% | 30.29% | 3.95%, 6.51%, 10.60% (217) | 0.34% | 0.58% |  |
| c6_dest__cp_drop_m7200__R1 | observer [other records] | 6.03 | 65.2 | 4.67 | 4.17% | 16.85% | 30.29% | 3.95%, 6.51%, 10.60% (217) | 0.34% | 0.58% |  |
| c6_dest__cp_drop_m7200__R1 | drop_link | 5.08 | 35.2 | 3.22 | 9.72% | 33.26% | 52.39% | 9.57%, 17.10%, 23.81% (21) | 3.72% | 2.88% | badly miscalibrated |
| c6_dest__cp_drop_m7200__R100 | observer [all records] | 7.03 | 130.9 | 5.53 | 2.38% | 9.93% | 17.75% | 2.38%, 2.75%, 3.10% (10392) | 0.19% | 0.04% |  |
| c6_dest__cp_drop_m7200__R100 | observer [other records] | 7.03 | 130.9 | 5.53 | 2.38% | 9.93% | 17.75% | 2.38%, 2.75%, 3.10% (10392) | 0.19% | 0.04% |  |
| c6_dest__cp_drop_m7200__R100 | drop_link | 6.40 | 84.6 | 4.40 | 5.64% | 20.25% | 33.05% | 5.64%, 6.57%, 8.25% (1006) | 0.75% | 0.18% |  |
| c6_dest__otcL_delay1800__R1 | observer [all records] | 5.63 | 49.6 | 4.24 | 5.28% | 20.88% | 35.56% | 5.09%, 7.42%, 8.38% (394) | 0.34% | 0.64% |  |
| c6_dest__otcL_delay1800__R1 | observer [records the node delayed] | 6.07 | 67.1 | 5.83 | 0.28% | 3.71% | 9.66% | 0.00%, 0.00%, 8.33% (12) | 1.48% | 1.58% |  |
| c6_dest__otcL_delay1800__R1 | observer [other records] | 5.63 | 49.6 | 4.24 | 5.55% | 21.82% | 36.97% | 5.29%, 7.93%, 8.85% (192) | 0.36% | 0.58% |  |
| c6_dest__otcL_delay1800__R1 | delaying_destination | 5.62 | 49.7 | 4.43 | 4.74% | 21.36% | 34.54% | 4.67%, 10.47%, 20.00% (10) | 1.75% | 2.64% |  |
| c6_dest__otcL_delay1800__R100 | observer [all records] | 6.63 | 99.0 | 5.08 | 2.84% | 11.70% | 20.59% | 2.84%, 3.13%, 3.32% (9244) | 0.16% | 0.05% |  |
| c6_dest__otcL_delay1800__R100 | observer [records the node delayed] | 7.07 | 134.7 | 6.82 | 0.49% | 2.46% | 4.88% | 0.43%, 0.92%, 1.89% (530) | 0.40% | 0.11% |  |
| c6_dest__otcL_delay1800__R100 | observer [other records] | 6.63 | 99.0 | 5.08 | 2.96% | 12.19% | 21.42% | 2.96%, 3.26%, 3.48% (9464) | 0.04% | 0.05% |  |
| c6_dest__otcL_delay1800__R100 | delaying_destination | 6.51 | 91.3 | 4.97 | 2.92% | 12.00% | 21.31% | 2.87%, 3.90%, 5.62% (445) | 0.33% | 0.21% |  |
| c6_dest__otcL_delay600__R1 | observer [all records] | 5.63 | 49.6 | 4.23 | 5.34% | 21.04% | 35.80% | 5.10%, 7.61%, 8.38% (394) | 0.25% | 0.66% |  |
| c6_dest__otcL_delay600__R1 | observer [records the node delayed] | 6.07 | 67.5 | 5.84 | 1.39% | 6.87% | 14.30% | 0.00%, 5.66%, 8.33% (12) | 1.00% | 1.66% |  |
| c6_dest__otcL_delay600__R1 | observer [other records] | 5.63 | 49.6 | 4.24 | 5.55% | 21.82% | 36.97% | 5.29%, 7.93%, 8.85% (192) | 0.36% | 0.58% |  |
| c6_dest__otcL_delay600__R1 | delaying_destination | 5.62 | 49.7 | 4.43 | 4.74% | 21.36% | 34.54% | 4.67%, 10.47%, 20.00% (10) | 1.75% | 2.64% |  |
| c6_dest__otcL_delay600__R100 | observer [all records] | 6.63 | 99.0 | 5.08 | 2.85% | 11.75% | 20.68% | 2.86%, 3.12%, 3.39% (9951) | 0.14% | 0.05% |  |
| c6_dest__otcL_delay600__R100 | observer [records the node delayed] | 7.07 | 134.9 | 6.82 | 0.74% | 3.38% | 6.71% | 0.70%, 1.27%, 2.26% (442) | 0.15% | 0.12% |  |
| c6_dest__otcL_delay600__R100 | observer [other records] | 6.63 | 99.0 | 5.08 | 2.96% | 12.19% | 21.42% | 2.96%, 3.26%, 3.48% (9464) | 0.04% | 0.05% |  |
| c6_dest__otcL_delay600__R100 | delaying_destination | 6.51 | 91.3 | 4.97 | 2.92% | 12.00% | 21.31% | 2.87%, 3.90%, 5.62% (445) | 0.33% | 0.21% |  |
| c6_dest__otcL_drop_m1800__R1 | observer [all records] | 5.67 | 51.1 | 4.27 | 5.32% | 20.95% | 36.13% | 5.05%, 7.51%, 10.00% (200) | 0.49% | 0.59% |  |
| c6_dest__otcL_drop_m1800__R1 | observer [other records] | 5.67 | 51.1 | 4.27 | 5.32% | 20.95% | 36.13% | 5.05%, 7.51%, 10.00% (200) | 0.49% | 0.59% |  |
| c6_dest__otcL_drop_m1800__R1 | drop_link | 4.63 | 25.1 | 3.02 | 12.18% | 40.46% | 63.76% | 9.09%, 23.82%, 35.29% (17) | 2.77% | 4.11% |  |
| c6_dest__otcL_drop_m1800__R100 | observer [all records] | 6.67 | 101.9 | 5.12 | 2.88% | 11.87% | 20.94% | 2.88%, 3.15%, 3.36% (7471) | 0.05% | 0.05% |  |
| c6_dest__otcL_drop_m1800__R100 | observer [other records] | 6.67 | 101.9 | 5.12 | 2.88% | 11.87% | 20.94% | 2.88%, 3.15%, 3.36% (7471) | 0.05% | 0.05% |  |
| c6_dest__otcL_drop_m1800__R100 | drop_link | 5.59 | 48.6 | 3.71 | 7.79% | 26.82% | 42.57% | 7.80%, 9.56%, 11.68% (471) | 0.19% | 0.36% |  |
| c6_dest__otcL_drop_m21600__R1 | observer [all records] | 5.67 | 50.9 | 4.27 | 5.31% | 20.92% | 35.55% | 5.30%, 7.22%, 8.72% (218) | 0.30% | 0.64% |  |
| c6_dest__otcL_drop_m21600__R1 | observer [other records] | 5.67 | 50.9 | 4.27 | 5.31% | 20.92% | 35.55% | 5.30%, 7.22%, 8.72% (218) | 0.30% | 0.64% |  |
| c6_dest__otcL_drop_m21600__R1 | drop_link | 4.62 | 24.9 | 2.99 | 12.94% | 44.49% | 65.32% | 10.00%, 20.00%, 46.15% (13) | 2.35% | 4.21% |  |
| c6_dest__otcL_drop_m21600__R100 | observer [all records] | 6.66 | 101.6 | 5.12 | 2.91% | 11.92% | 20.98% | 2.90%, 3.16%, 3.41% (10543) | 0.03% | 0.05% |  |
| c6_dest__otcL_drop_m21600__R100 | observer [other records] | 6.66 | 101.6 | 5.12 | 2.91% | 11.92% | 20.98% | 2.90%, 3.16%, 3.41% (10543) | 0.03% | 0.05% |  |
| c6_dest__otcL_drop_m21600__R100 | drop_link | 5.58 | 48.3 | 3.71 | 7.82% | 26.98% | 42.88% | 7.68%, 9.59%, 11.63% (430) | 0.24% | 0.37% |  |
| c6_dest__otcL_drop_m3600__R1 | observer [all records] | 5.67 | 51.0 | 4.27 | 5.29% | 20.75% | 36.01% | 4.90%, 8.16%, 11.89% (227) | 0.20% | 0.60% |  |
| c6_dest__otcL_drop_m3600__R1 | observer [other records] | 5.67 | 51.0 | 4.27 | 5.29% | 20.75% | 36.01% | 4.90%, 8.16%, 11.89% (227) | 0.20% | 0.60% |  |
| c6_dest__otcL_drop_m3600__R1 | drop_link | 4.61 | 24.8 | 2.98 | 12.12% | 41.32% | 63.17% | 11.76%, 26.67%, 31.25% (16) | 3.07% | 4.03% |  |
| c6_dest__otcL_drop_m3600__R100 | observer [all records] | 6.67 | 101.9 | 5.12 | 2.89% | 11.84% | 20.93% | 2.89%, 3.19%, 3.55% (8710) | 0.04% | 0.05% |  |
| c6_dest__otcL_drop_m3600__R100 | observer [other records] | 6.67 | 101.9 | 5.12 | 2.89% | 11.84% | 20.93% | 2.89%, 3.19%, 3.55% (8710) | 0.04% | 0.05% |  |
| c6_dest__otcL_drop_m3600__R100 | drop_link | 5.59 | 48.5 | 3.71 | 7.76% | 26.87% | 42.82% | 7.74%, 9.19%, 12.32% (495) | 0.32% | 0.34% |  |
| c6_dest__otcL_drop_m7200__R1 | observer [all records] | 5.67 | 51.0 | 4.27 | 4.94% | 20.43% | 35.35% | 4.72%, 6.71%, 9.09% (209) | 0.56% | 0.61% |  |
| c6_dest__otcL_drop_m7200__R1 | observer [other records] | 5.67 | 51.0 | 4.27 | 4.94% | 20.43% | 35.35% | 4.72%, 6.71%, 9.09% (209) | 0.56% | 0.61% |  |
| c6_dest__otcL_drop_m7200__R1 | drop_link | 4.62 | 24.9 | 3.00 | 13.09% | 44.49% | 65.75% | 11.76%, 27.82%, 40.00% (10) | 1.55% | 3.99% |  |
| c6_dest__otcL_drop_m7200__R100 | observer [all records] | 6.67 | 101.9 | 5.12 | 2.92% | 11.90% | 21.00% | 2.91%, 3.23%, 3.77% (10506) | 0.02% | 0.05% |  |
| c6_dest__otcL_drop_m7200__R100 | observer [other records] | 6.67 | 101.9 | 5.12 | 2.92% | 11.90% | 21.00% | 2.91%, 3.23%, 3.77% (10506) | 0.02% | 0.05% |  |
| c6_dest__otcL_drop_m7200__R100 | drop_link | 5.59 | 48.5 | 3.71 | 7.97% | 27.12% | 42.78% | 7.85%, 9.84%, 11.93% (352) | 0.26% | 0.32% |  |
| c6_dest__otc_delay1800__R1 | observer [all records] | 5.63 | 49.8 | 4.24 | 5.39% | 20.25% | 34.51% | 5.53%, 7.62%, 9.74% (195) | 0.43% | 0.63% |  |
| c6_dest__otc_delay1800__R1 | observer [records the node delayed] | 6.07 | 67.4 | 5.83 | 1.12% | 5.03% | 9.60% | 0.00%, 4.35%, 10.00% (10) | 0.74% | 1.64% |  |
| c6_dest__otc_delay1800__R1 | observer [other records] | 5.63 | 49.8 | 4.24 | 5.62% | 21.08% | 35.87% | 5.77%, 8.12%, 10.16% (187) | 0.47% | 0.65% |  |
| c6_dest__otc_delay1800__R1 | delaying_destination | 5.52 | 46.1 | 4.14 | 6.15% | 20.78% | 36.07% | 6.25%, 13.04%, 20.00% (10) | 1.67% | 2.77% |  |
| c6_dest__otc_delay1800__R100 | observer [all records] | 6.63 | 99.4 | 5.09 | 2.86% | 11.68% | 20.59% | 2.86%, 3.13%, 3.52% (10426) | 0.12% | 0.05% |  |
| c6_dest__otc_delay1800__R100 | observer [records the node delayed] | 7.08 | 135.1 | 6.83 | 0.53% | 2.54% | 4.94% | 0.50%, 0.95%, 1.52% (462) | 0.36% | 0.12% |  |
| c6_dest__otc_delay1800__R100 | observer [other records] | 6.63 | 99.4 | 5.09 | 2.98% | 12.17% | 21.42% | 2.97%, 3.27%, 3.67% (9914) | 0.04% | 0.05% |  |
| c6_dest__otc_delay1800__R100 | delaying_destination | 6.51 | 91.7 | 4.98 | 2.92% | 12.17% | 21.43% | 2.89%, 3.91%, 5.01% (419) | 0.30% | 0.23% |  |
| c6_dest__otc_delay600__R1 | observer [all records] | 5.63 | 49.8 | 4.24 | 5.43% | 20.32% | 34.72% | 5.53%, 7.91%, 10.26% (195) | 0.45% | 0.61% |  |
| c6_dest__otc_delay600__R1 | observer [records the node delayed] | 6.07 | 67.6 | 5.84 | 1.96% | 6.43% | 13.61% | 0.00%, 7.14%, 9.09% (11) | 0.69% | 1.69% |  |
| c6_dest__otc_delay600__R1 | observer [other records] | 5.63 | 49.8 | 4.24 | 5.62% | 21.08% | 35.87% | 5.77%, 8.12%, 10.16% (187) | 0.47% | 0.65% |  |
| c6_dest__otc_delay600__R1 | delaying_destination | 5.52 | 46.1 | 4.14 | 6.15% | 20.78% | 36.07% | 6.25%, 13.04%, 20.00% (10) | 1.67% | 2.77% |  |
| c6_dest__otc_delay600__R100 | observer [all records] | 6.63 | 99.4 | 5.09 | 2.87% | 11.73% | 20.69% | 2.87%, 3.15%, 3.52% (8178) | 0.11% | 0.05% |  |
| c6_dest__otc_delay600__R100 | observer [records the node delayed] | 7.08 | 135.4 | 6.83 | 0.74% | 3.42% | 6.77% | 0.71%, 1.25%, 2.06% (485) | 0.15% | 0.12% |  |
| c6_dest__otc_delay600__R100 | observer [other records] | 6.63 | 99.4 | 5.09 | 2.98% | 12.17% | 21.42% | 2.97%, 3.27%, 3.67% (9914) | 0.04% | 0.05% |  |
| c6_dest__otc_delay600__R100 | delaying_destination | 6.51 | 91.7 | 4.98 | 2.92% | 12.17% | 21.43% | 2.89%, 3.91%, 5.01% (419) | 0.30% | 0.23% |  |
| c6_dest__otc_drop_m1800__R1 | observer [all records] | 5.68 | 51.3 | 4.28 | 5.70% | 20.89% | 35.03% | 5.61%, 8.19%, 11.61% (224) | 0.64% | 0.60% |  |
| c6_dest__otc_drop_m1800__R1 | observer [other records] | 5.68 | 51.3 | 4.28 | 5.70% | 20.89% | 35.03% | 5.61%, 8.19%, 11.61% (224) | 0.64% | 0.60% |  |
| c6_dest__otc_drop_m1800__R1 | drop_link | 4.65 | 25.4 | 3.03 | 12.82% | 42.45% | 64.48% | 11.76%, 23.79%, 37.50% (16) | 1.08% | 3.95% |  |
| c6_dest__otc_drop_m1800__R100 | observer [all records] | 6.68 | 102.4 | 5.13 | 2.90% | 11.86% | 20.92% | 2.89%, 3.17%, 3.72% (8173) | 0.04% | 0.05% |  |
| c6_dest__otc_drop_m1800__R100 | observer [other records] | 6.68 | 102.4 | 5.13 | 2.90% | 11.86% | 20.92% | 2.89%, 3.17%, 3.72% (8173) | 0.04% | 0.05% |  |
| c6_dest__otc_drop_m1800__R100 | drop_link | 5.60 | 49.0 | 3.72 | 7.74% | 26.58% | 42.19% | 7.67%, 9.40%, 11.16% (457) | 0.22% | 0.32% |  |
| c6_dest__otc_drop_m21600__R1 | observer [all records] | 5.67 | 51.2 | 4.28 | 5.45% | 20.78% | 35.58% | 5.29%, 7.71%, 9.59% (219) | 0.56% | 0.61% |  |
| c6_dest__otc_drop_m21600__R1 | observer [other records] | 5.67 | 51.2 | 4.28 | 5.45% | 20.78% | 35.58% | 5.29%, 7.71%, 9.59% (219) | 0.56% | 0.61% |  |
| c6_dest__otc_drop_m21600__R1 | drop_link | 4.63 | 25.1 | 3.01 | 13.04% | 44.03% | 64.29% | 12.50%, 27.66%, 40.00% (10) | 3.46% | 4.19% |  |
| c6_dest__otc_drop_m21600__R100 | observer [all records] | 6.67 | 102.1 | 5.13 | 2.89% | 11.89% | 20.96% | 2.87%, 3.19%, 3.66% (9508) | 0.05% | 0.05% |  |
| c6_dest__otc_drop_m21600__R100 | observer [other records] | 6.67 | 102.1 | 5.13 | 2.89% | 11.89% | 20.96% | 2.87%, 3.19%, 3.66% (9508) | 0.05% | 0.05% |  |
| c6_dest__otc_drop_m21600__R100 | drop_link | 5.59 | 48.6 | 3.72 | 7.80% | 27.02% | 42.72% | 7.75%, 9.35%, 11.21% (464) | 0.23% | 0.33% |  |
| c6_dest__otc_drop_m3600__R1 | observer [all records] | 5.67 | 51.2 | 4.28 | 5.34% | 20.84% | 35.25% | 4.98%, 7.79%, 11.16% (224) | 0.56% | 0.59% |  |
| c6_dest__otc_drop_m3600__R1 | observer [other records] | 5.67 | 51.2 | 4.28 | 5.34% | 20.84% | 35.25% | 4.98%, 7.79%, 11.16% (224) | 0.56% | 0.59% |  |
| c6_dest__otc_drop_m3600__R1 | drop_link | 4.64 | 25.2 | 3.01 | 12.86% | 42.00% | 62.19% | 13.33%, 23.65%, 33.33% (15) | 2.21% | 3.74% |  |
| c6_dest__otc_drop_m3600__R100 | observer [all records] | 6.67 | 102.3 | 5.13 | 2.89% | 11.83% | 20.89% | 2.88%, 3.21%, 3.61% (10454) | 0.02% | 0.04% |  |
| c6_dest__otc_drop_m3600__R100 | observer [other records] | 6.67 | 102.3 | 5.13 | 2.89% | 11.83% | 20.89% | 2.88%, 3.21%, 3.61% (10454) | 0.02% | 0.04% |  |
| c6_dest__otc_drop_m3600__R100 | drop_link | 5.60 | 48.9 | 3.73 | 7.66% | 26.98% | 42.74% | 7.60%, 9.26%, 12.13% (445) | 0.34% | 0.33% |  |
| c6_dest__otc_drop_m7200__R1 | observer [all records] | 5.67 | 51.2 | 4.28 | 5.10% | 21.00% | 35.48% | 4.86%, 7.03%, 8.58% (443) | 0.45% | 0.60% |  |
| c6_dest__otc_drop_m7200__R1 | observer [other records] | 5.67 | 51.2 | 4.28 | 5.10% | 21.00% | 35.48% | 4.86%, 7.03%, 8.58% (443) | 0.45% | 0.60% |  |
| c6_dest__otc_drop_m7200__R1 | drop_link | 4.63 | 25.1 | 3.00 | 13.20% | 41.54% | 62.85% | 12.90%, 26.39%, 37.50% (16) | 1.83% | 4.02% |  |
| c6_dest__otc_drop_m7200__R100 | observer [all records] | 6.67 | 102.3 | 5.13 | 2.89% | 11.87% | 20.96% | 2.90%, 3.19%, 3.50% (9713) | 0.03% | 0.05% |  |
| c6_dest__otc_drop_m7200__R100 | observer [other records] | 6.67 | 102.3 | 5.13 | 2.89% | 11.87% | 20.96% | 2.90%, 3.19%, 3.50% (9713) | 0.03% | 0.05% |  |
| c6_dest__otc_drop_m7200__R100 | drop_link | 5.60 | 48.8 | 3.72 | 7.89% | 27.11% | 43.01% | 7.89%, 9.48%, 11.00% (482) | 0.28% | 0.35% |  |
| c6_issuer__iwh_delay_L1440__R1 | iwh_delay_L1440 | 6.33 | 81.3 | 5.46 | 25.28% | 26.00% | 34.64% | 0.00%, 10.00%, 10.00% (10) | 0.82% | 1.88% |  |
| c6_issuer__iwh_delay_L1440__R100 | iwh_delay_L1440 | 7.42 | 172.1 | 6.61 | 22.59% | 22.59% | 22.80% | 0.00%, 9.36%, 10.00% (10) | 0.69% | 1.39% |  |
| c6_issuer__iwh_delay_L360__R1 | iwh_delay_L360 | 6.34 | 81.4 | 5.46 | 25.23% | 25.74% | 34.11% | 0.00%, 13.00%, 20.00% (10) | 1.31% | 2.11% |  |
| c6_issuer__iwh_delay_L360__R100 | iwh_delay_L360 | 7.43 | 173.3 | 6.62 | 21.99% | 21.99% | 22.12% | 0.00%, 7.00%, 10.00% (10) | 0.82% | 1.46% |  |
| c6_issuer__iwh_delay_L720__R1 | iwh_delay_L720 | 6.34 | 81.7 | 5.46 | 25.11% | 25.22% | 34.10% | 0.00%, 9.91%, 20.00% (10) | 1.26% | 2.04% |  |
| c6_issuer__iwh_delay_L720__R100 | iwh_delay_L720 | 7.32 | 160.2 | 6.43 | 22.31% | 22.31% | 22.42% | 0.00%, 0.00%, 9.09% (11) | 0.90% | 1.58% |  |
| c6_issuer__iwh_none_L1440__R1 | iwh_none_L1440 | 6.35 | 82.0 | 5.47 | 25.28% | 26.00% | 34.22% | 0.00%, 10.00%, 10.00% (10) | 0.70% | 1.90% |  |
| c6_issuer__iwh_none_L1440__R100 | iwh_none_L1440 | 7.44 | 174.4 | 6.64 | 22.59% | 22.59% | 22.80% | 0.00%, 8.56%, 10.00% (10) | 0.80% | 1.40% |  |
| c6_issuer__iwh_none_L360__R1 | iwh_none_L360 | 6.35 | 81.9 | 5.47 | 25.23% | 25.74% | 33.85% | 0.00%, 13.00%, 20.00% (10) | 1.33% | 2.22% |  |
| c6_issuer__iwh_none_L360__R100 | iwh_none_L360 | 7.44 | 174.1 | 6.63 | 21.99% | 21.99% | 22.12% | 0.00%, 7.00%, 10.00% (10) | 0.82% | 1.48% |  |
| c6_issuer__iwh_none_L720__R1 | iwh_none_L720 | 6.35 | 81.9 | 5.47 | 25.11% | 25.22% | 33.66% | 0.00%, 9.91%, 20.00% (10) | 0.91% | 2.05% |  |
| c6_issuer__iwh_none_L720__R100 | iwh_none_L720 | 7.32 | 160.7 | 6.44 | 22.31% | 22.31% | 22.42% | 0.00%, 3.64%, 10.00% (10) | 1.06% | 1.66% |  |
| c6_issuer__iwh_withhold_L1440__R1 | iwh_withhold_L1440 | 6.33 | 81.3 | 5.46 | 25.28% | 26.00% | 34.64% | 0.00%, 10.00%, 10.00% (10) | 0.82% | 1.88% |  |
| c6_issuer__iwh_withhold_L1440__R100 | iwh_withhold_L1440 | 7.42 | 172.1 | 6.61 | 22.59% | 22.59% | 22.80% | 0.00%, 9.36%, 10.00% (10) | 0.69% | 1.39% |  |
| c6_issuer__iwh_withhold_L360__R1 | iwh_withhold_L360 | 6.34 | 81.4 | 5.46 | 25.23% | 25.74% | 34.11% | 0.00%, 13.00%, 20.00% (10) | 1.31% | 2.11% |  |
| c6_issuer__iwh_withhold_L360__R100 | iwh_withhold_L360 | 7.43 | 173.3 | 6.62 | 21.99% | 21.99% | 22.12% | 0.00%, 7.00%, 10.00% (10) | 0.82% | 1.46% |  |
| c6_issuer__iwh_withhold_L720__R1 | iwh_withhold_L720 | 6.34 | 81.7 | 5.46 | 25.11% | 25.22% | 34.10% | 0.00%, 9.91%, 20.00% (10) | 1.26% | 2.04% |  |
| c6_issuer__iwh_withhold_L720__R100 | iwh_withhold_L720 | 7.32 | 160.2 | 6.43 | 22.31% | 22.31% | 22.42% | 0.00%, 0.00%, 9.09% (11) | 0.90% | 1.58% |  |

## Reliability

Per row, the confidence deciles: mean confidence → hit rate.

- c6__otcB100_W0__R1, observer: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.2; 4.9 → 4.9; 5.1 → 4.7; 5.3 → 4.5; 5.6 → 5.4; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB100_W0__R1, first_hop: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 4.9; 5.1 → 4.7; 5.4 → 4.7; 5.6 → 5.2; 6.0 → 6.1; 6.5 → 5.9; 7.6 → 7.8
- c6__otcB100_W0__R1, destination: 4.2 → 3.8; 4.7 → 4.5; 5.0 → 4.9; 5.2 → 4.7; 5.5 → 4.4; 5.8 → 6.1; 6.1 → 6.2; 6.5 → 4.8; 7.0 → 6.9; 8.3 → 8.1
- c6__otcB100_W0__R1, destination_keyed: 7.3 → 7.4; 8.6 → 8.0; 9.5 → 9.2; 10.5 → 10.0; 11.6 → 11.1; 12.8 → 12.0; 14.4 → 13.3; 16.3 → 15.6; 19.2 → 15.5; 25.9 → 24.2
- c6__otcB100_W0__R1, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB100_W0__R1, issuer_0 [share 50%, all records]: 1.9 → 0.4; 2.0 → 0.8; 2.1 → 1.2; 2.2 → 0.6; 2.4 → 7.6; 2.7 → 6.8; 2.8 → 0.1; 3.1 → 0.1; 3.5 → 0.7; 5.3 → 2.6
- c6__otcB100_W0__R1, issuer_0 [share 50%, its own devices]: 1.8 → 0.8; 2.0 → 0.7; 2.0 → 1.5; 2.1 → 2.8; 2.4 → 14.5; 2.5 → 14.1; 2.7 → 0.1; 2.8 → 0.3; 3.2 → 1.2; 5.0 → 5.7
- c6__otcB100_W0__R1, issuer_0 [share 50%, other issuers' devices]: 2.6 → 0.0; 2.8 → 0.0; 3.0 → 0.0; 3.0 → 0.0; 3.1 → 0.0; 3.2 → 0.0; 3.4 → 0.0; 3.7 → 0.0; 4.5 → 0.0; 6.3 → 0.0
- c6__otcB100_W0__R1, issuer_0_with_observer [share 50%, all records]: 4.0 → 4.8; 4.4 → 4.8; 4.7 → 3.4; 5.0 → 5.1; 5.3 → 4.1; 5.5 → 4.4; 5.9 → 6.3; 6.3 → 5.3; 7.1 → 6.1; 10.2 → 6.5
- c6__otcB100_W0__R1, issuer_0_with_observer [share 50%, its own devices]: 4.0 → 4.5; 4.5 → 4.7; 4.7 → 3.0; 5.0 → 4.5; 5.3 → 4.2; 5.6 → 4.4; 5.9 → 6.3; 6.4 → 5.7; 7.2 → 5.8; 10.6 → 7.8
- c6__otcB100_W0__R1, issuer_0_with_observer [share 50%, other issuers' devices]: 4.0 → 4.7; 4.4 → 5.4; 4.7 → 3.5; 5.0 → 6.0; 5.2 → 3.6; 5.5 → 4.6; 5.8 → 6.7; 6.3 → 4.6; 7.0 → 6.3; 9.7 → 5.1
- c6__otcB100_W0__R1, issuer_0_with_first_relay [share 50%, all records]: 4.0 → 4.8; 4.5 → 5.1; 4.7 → 3.4; 5.0 → 5.7; 5.3 → 4.1; 5.6 → 4.4; 5.9 → 6.2; 6.3 → 5.5; 7.1 → 6.2; 10.2 → 6.4
- c6__otcB100_W0__R1, issuer_0_with_first_relay [share 50%, its own devices]: 4.0 → 4.1; 4.5 → 5.0; 4.7 → 3.4; 5.0 → 5.3; 5.3 → 3.8; 5.6 → 4.9; 5.9 → 6.2; 6.4 → 6.2; 7.2 → 5.8; 10.6 → 7.8
- c6__otcB100_W0__R1, issuer_0_with_first_relay [share 50%, other issuers' devices]: 4.0 → 5.4; 4.5 → 5.4; 4.7 → 3.6; 5.0 → 6.1; 5.3 → 4.3; 5.5 → 4.1; 5.9 → 6.5; 6.3 → 5.0; 7.0 → 6.4; 9.7 → 4.6
- c6__otcB100_W0__R1, issuer_0_with_destination: 5.6 → 5.8; 6.4 → 8.6; 7.0 → 9.2; 7.5 → 8.4; 8.1 → 8.2; 8.8 → 9.0; 9.5 → 10.7; 10.5 → 10.4; 12.0 → 9.5; 17.3 → 10.4
- c6__otcB100_W0__R1, issuer_1 [share 30%, all records]: 2.8 → 0.3; 3.3 → 0.1; 3.6 → 1.0; 3.9 → 0.4; 4.2 → 0.5; 4.8 → 0.2; 5.4 → 0.5; 6.0 → 0.0; 6.9 → 0.3; 11.9 → 1.6
- c6__otcB100_W0__R1, issuer_1 [share 30%, its own devices]: 2.8 → 1.0; 3.4 → 1.0; 3.6 → 2.8; 3.9 → 1.2; 4.2 → 1.0; 4.9 → 1.5; 5.4 → 1.7; 5.7 → 0.0; 6.4 → 0.5; 11.2 → 6.0
- c6__otcB100_W0__R1, issuer_1 [share 30%, other issuers' devices]: 3.5 → 0.0; 4.1 → 0.0; 4.4 → 0.0; 4.7 → 0.0; 5.0 → 0.0; 5.3 → 0.0; 5.5 → 0.0; 5.9 → 0.0; 6.5 → 0.0; 9.3 → 0.0
- c6__otcB100_W0__R1, issuer_1_with_observer [share 30%, all records]: 4.0 → 4.7; 4.4 → 4.5; 4.7 → 4.1; 4.9 → 5.3; 5.2 → 4.0; 5.5 → 4.7; 5.8 → 6.3; 6.2 → 4.8; 6.8 → 5.8; 9.3 → 7.0
- c6__otcB100_W0__R1, issuer_1_with_observer [share 30%, its own devices]: 4.0 → 5.1; 4.4 → 3.5; 4.7 → 3.1; 5.0 → 6.1; 5.2 → 2.6; 5.5 → 4.0; 5.8 → 7.1; 6.2 → 5.0; 6.9 → 7.6; 9.6 → 12.1
- c6__otcB100_W0__R1, issuer_1_with_observer [share 30%, other issuers' devices]: 4.0 → 4.4; 4.4 → 5.0; 4.7 → 4.5; 4.9 → 5.0; 5.2 → 4.5; 5.5 → 4.8; 5.8 → 6.0; 6.2 → 4.9; 6.8 → 5.0; 9.2 → 4.6
- c6__otcB100_W0__R1, issuer_1_with_first_relay [share 30%, all records]: 4.0 → 4.9; 4.4 → 4.4; 4.7 → 4.1; 5.0 → 6.0; 5.2 → 3.7; 5.5 → 4.7; 5.8 → 5.6; 6.2 → 5.1; 6.8 → 6.2; 9.4 → 6.9
- c6__otcB100_W0__R1, issuer_1_with_first_relay [share 30%, its own devices]: 4.0 → 4.8; 4.4 → 4.1; 4.7 → 3.0; 5.0 → 5.6; 5.2 → 3.6; 5.5 → 4.1; 5.8 → 5.8; 6.2 → 6.1; 6.9 → 6.4; 9.7 → 12.4
- c6__otcB100_W0__R1, issuer_1_with_first_relay [share 30%, other issuers' devices]: 4.0 → 4.9; 4.4 → 4.6; 4.7 → 4.5; 5.0 → 6.1; 5.2 → 3.8; 5.5 → 5.1; 5.8 → 5.3; 6.2 → 4.6; 6.8 → 5.9; 9.2 → 4.8
- c6__otcB100_W0__R1, issuer_1_with_destination: 7.7 → 9.6; 9.2 → 14.2; 10.3 → 11.9; 11.3 → 11.7; 12.3 → 13.7; 13.5 → 11.4; 14.8 → 15.5; 16.5 → 18.3; 19.0 → 17.4; 27.0 → 17.5
- c6__otcB100_W0__R1, issuer_2 [share 20%, all records]: 4.0 → 0.1; 4.6 → 0.0; 5.1 → 8.9; 5.8 → 0.8; 6.3 → 0.1; 7.7 → 0.2; 9.7 → 0.0; 11.1 → 0.0; 13.2 → 0.2; 25.2 → 0.9
- c6__otcB100_W0__R1, issuer_2 [share 20%, its own devices]: 4.2 → 1.0; 5.0 → 14.4; 5.4 → 32.4; 5.6 → 2.9; 7.4 → 3.1; 9.6 → 0.0; 10.4 → 0.3; 11.7 → 0.8; 12.9 → 1.0; 26.3 → 4.7
- c6__otcB100_W0__R1, issuer_2 [share 20%, other issuers' devices]: 4.9 → 0.0; 5.7 → 0.0; 6.1 → 0.0; 6.4 → 0.0; 6.8 → 0.0; 7.1 → 0.0; 7.7 → 0.0; 8.6 → 0.0; 9.4 → 0.0; 12.5 → 0.0
- c6__otcB100_W0__R1, issuer_2_with_observer [share 20%, all records]: 4.0 → 4.6; 4.4 → 4.6; 4.7 → 4.4; 4.9 → 5.3; 5.2 → 4.1; 5.4 → 4.5; 5.7 → 5.5; 6.1 → 5.9; 6.7 → 5.3; 8.6 → 6.7
- c6__otcB100_W0__R1, issuer_2_with_observer [share 20%, its own devices]: 4.0 → 5.0; 4.4 → 6.0; 4.7 → 4.4; 4.9 → 6.0; 5.2 → 4.2; 5.4 → 6.0; 5.7 → 5.5; 6.1 → 4.2; 6.7 → 6.5; 8.8 → 12.6
- c6__otcB100_W0__R1, issuer_2_with_observer [share 20%, other issuers' devices]: 4.0 → 4.5; 4.4 → 4.2; 4.7 → 4.5; 4.9 → 5.2; 5.2 → 3.9; 5.4 → 4.2; 5.7 → 5.5; 6.1 → 6.3; 6.7 → 5.2; 8.6 → 5.2
- c6__otcB100_W0__R1, issuer_2_with_first_relay [share 20%, all records]: 4.0 → 4.8; 4.4 → 4.4; 4.7 → 4.8; 4.9 → 5.3; 5.2 → 4.2; 5.5 → 4.6; 5.7 → 5.8; 6.1 → 5.7; 6.7 → 5.4; 8.7 → 6.9
- c6__otcB100_W0__R1, issuer_2_with_first_relay [share 20%, its own devices]: 4.0 → 5.2; 4.4 → 5.2; 4.7 → 5.5; 5.0 → 4.7; 5.2 → 5.0; 5.5 → 6.3; 5.8 → 4.4; 6.1 → 2.9; 6.7 → 6.3; 8.9 → 13.9
- c6__otcB100_W0__R1, issuer_2_with_first_relay [share 20%, other issuers' devices]: 4.0 → 4.7; 4.4 → 4.2; 4.7 → 4.8; 4.9 → 5.1; 5.2 → 4.2; 5.4 → 4.3; 5.7 → 6.1; 6.1 → 6.1; 6.7 → 5.4; 8.6 → 5.2
- c6__otcB100_W0__R1, issuer_2_with_destination: 9.9 → 13.8; 11.5 → 13.1; 12.5 → 14.4; 13.4 → 17.0; 14.2 → 12.0; 15.2 → 18.8; 16.3 → 14.6; 17.7 → 22.7; 19.7 → 23.5; 25.4 → 30.6
- c6__otcB100_W0__R100, observer: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB100_W0__R100, first_hop: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.7; 2.7 → 3.1; 2.9 → 3.1; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.3; 3.5 → 3.7; 4.1 → 4.3
- c6__otcB100_W0__R100, destination: 2.4 → 2.3; 2.7 → 2.4; 2.8 → 2.8; 2.9 → 3.3; 3.1 → 2.6; 3.2 → 3.2; 3.4 → 3.1; 3.5 → 3.5; 3.8 → 4.1; 4.4 → 4.1
- c6__otcB100_W0__R100, destination_keyed: 4.3 → 4.1; 5.0 → 5.1; 5.5 → 5.1; 6.0 → 5.8; 6.7 → 6.6; 7.5 → 7.0; 8.4 → 7.9; 9.6 → 8.8; 11.4 → 11.6; 15.4 → 15.0
- c6__otcB100_W0__R100, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB100_W0__R100, issuer_0 [share 50%, all records]: 7.4 → 0.6; 8.9 → 0.7; 10.6 → 0.9; 12.1 → 0.6; 13.5 → 0.9; 15.1 → 0.9; 17.6 → 1.1; 20.8 → 1.2; 25.0 → 1.3; 37.7 → 1.0
- c6__otcB100_W0__R100, issuer_0 [share 50%, its own devices]: 7.4 → 1.2; 8.8 → 1.3; 10.5 → 1.7; 12.0 → 1.2; 13.4 → 1.7; 15.1 → 1.8; 17.6 → 2.2; 20.6 → 2.4; 24.9 → 2.5; 37.6 → 1.9
- c6__otcB100_W0__R100, issuer_0 [share 50%, other issuers' devices]: 6.8 → 0.0; 7.8 → 0.0; 8.4 → 0.0; 8.9 → 0.0; 9.7 → 0.0; 10.8 → 0.0; 12.3 → 0.0; 13.6 → 0.0; 15.3 → 0.0; 25.8 → 0.0
- c6__otcB100_W0__R100, issuer_0_with_observer [share 50%, all records]: 2.3 → 2.5; 2.5 → 2.4; 2.6 → 2.7; 2.7 → 3.1; 2.8 → 3.1; 3.0 → 3.1; 3.1 → 3.4; 3.3 → 3.1; 3.5 → 3.7; 4.1 → 4.3
- c6__otcB100_W0__R100, issuer_0_with_observer [share 50%, its own devices]: 2.3 → 2.3; 2.5 → 2.3; 2.6 → 2.7; 2.7 → 2.9; 2.8 → 3.5; 3.0 → 3.5; 3.1 → 3.7; 3.3 → 2.9; 3.5 → 3.8; 4.1 → 4.9
- c6__otcB100_W0__R100, issuer_0_with_observer [share 50%, other issuers' devices]: 2.3 → 2.7; 2.5 → 2.5; 2.6 → 2.8; 2.7 → 3.4; 2.9 → 2.7; 3.0 → 2.8; 3.1 → 3.2; 3.3 → 3.2; 3.5 → 3.6; 4.1 → 3.7
- c6__otcB100_W0__R100, issuer_0_with_first_relay [share 50%, all records]: 2.3 → 2.7; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.0; 2.9 → 3.0; 3.0 → 3.3; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.6; 4.1 → 4.4
- c6__otcB100_W0__R100, issuer_0_with_first_relay [share 50%, its own devices]: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.8; 2.7 → 2.9; 2.9 → 3.4; 3.0 → 3.4; 3.1 → 3.6; 3.3 → 3.1; 3.5 → 3.8; 4.1 → 4.9
- c6__otcB100_W0__R100, issuer_0_with_first_relay [share 50%, other issuers' devices]: 2.3 → 3.1; 2.5 → 2.4; 2.6 → 2.5; 2.7 → 3.0; 2.9 → 2.6; 3.0 → 3.1; 3.1 → 3.2; 3.3 → 3.4; 3.5 → 3.4; 4.1 → 3.8
- c6__otcB100_W0__R100, issuer_0_with_destination: 4.1 → 3.9; 4.6 → 4.0; 4.9 → 5.0; 5.1 → 4.8; 5.4 → 4.7; 5.7 → 5.9; 6.0 → 5.9; 6.4 → 6.4; 7.0 → 6.7; 8.4 → 8.2
- c6__otcB100_W0__R100, issuer_1 [share 30%, all records]: 9.9 → 0.7; 12.6 → 0.6; 14.4 → 0.5; 16.5 → 0.6; 18.1 → 0.8; 20.4 → 0.4; 24.1 → 1.0; 27.5 → 1.0; 33.2 → 0.4; 42.8 → 1.2
- c6__otcB100_W0__R100, issuer_1 [share 30%, its own devices]: 9.8 → 2.2; 12.6 → 2.1; 14.3 → 1.7; 16.4 → 2.2; 17.7 → 2.5; 20.2 → 1.3; 23.7 → 3.6; 27.3 → 3.5; 33.2 → 1.3; 43.0 → 3.8
- c6__otcB100_W0__R100, issuer_1 [share 30%, other issuers' devices]: 9.2 → 0.0; 11.8 → 0.0; 12.8 → 0.0; 14.2 → 0.0; 16.0 → 0.0; 16.9 → 0.0; 19.4 → 0.0; 22.3 → 0.0; 29.1 → 0.0; 35.8 → 0.0
- c6__otcB100_W0__R100, issuer_1_with_observer [share 30%, all records]: 2.3 → 2.5; 2.5 → 2.6; 2.6 → 2.6; 2.7 → 3.1; 2.8 → 3.1; 3.0 → 3.2; 3.1 → 3.3; 3.3 → 3.2; 3.5 → 3.7; 4.1 → 4.2
- c6__otcB100_W0__R100, issuer_1_with_observer [share 30%, its own devices]: 2.3 → 2.4; 2.5 → 2.8; 2.6 → 2.7; 2.7 → 3.2; 2.8 → 2.3; 3.0 → 3.1; 3.1 → 3.2; 3.3 → 3.3; 3.5 → 4.4; 4.1 → 4.0
- c6__otcB100_W0__R100, issuer_1_with_observer [share 30%, other issuers' devices]: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.5; 2.7 → 3.1; 2.8 → 3.5; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.5; 4.0 → 4.2
- c6__otcB100_W0__R100, issuer_1_with_first_relay [share 30%, all records]: 2.3 → 2.6; 2.5 → 2.4; 2.6 → 2.6; 2.7 → 3.0; 2.9 → 3.1; 3.0 → 3.1; 3.1 → 3.3; 3.3 → 3.4; 3.5 → 3.6; 4.1 → 4.3
- c6__otcB100_W0__R100, issuer_1_with_first_relay [share 30%, its own devices]: 2.3 → 2.7; 2.5 → 2.4; 2.6 → 2.8; 2.7 → 2.8; 2.9 → 2.5; 3.0 → 2.8; 3.1 → 2.9; 3.3 → 3.6; 3.5 → 4.2; 4.1 → 4.1
- c6__otcB100_W0__R100, issuer_1_with_first_relay [share 30%, other issuers' devices]: 2.3 → 2.6; 2.5 → 2.4; 2.6 → 2.7; 2.7 → 2.9; 2.9 → 3.3; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.4; 3.5 → 3.5; 4.1 → 4.3
- c6__otcB100_W0__R100, issuer_1_with_destination: 5.9 → 4.9; 6.8 → 6.8; 7.3 → 6.9; 7.8 → 6.5; 8.2 → 7.5; 8.7 → 8.1; 9.3 → 9.1; 10.0 → 8.0; 11.0 → 10.7; 13.4 → 13.5
- c6__otcB100_W0__R100, issuer_2 [share 20%, all records]: 13.2 → 0.6; 19.2 → 0.4; 22.1 → 0.6; 25.0 → 0.7; 29.1 → 0.9; 33.3 → 0.4; 37.2 → 1.0; 49.0 → 0.6; 50.2 → 0.7; 81.5 → 1.0
- c6__otcB100_W0__R100, issuer_2 [share 20%, its own devices]: 12.9 → 2.3; 18.8 → 2.3; 21.7 → 2.8; 25.0 → 3.9; 27.9 → 4.4; 33.3 → 2.8; 35.6 → 4.0; 47.5 → 4.2; 50.0 → 3.0; 77.2 → 5.5
- c6__otcB100_W0__R100, issuer_2 [share 20%, other issuers' devices]: 12.0 → 0.0; 17.1 → 0.0; 20.0 → 0.0; 22.0 → 0.0; 25.0 → 0.0; 27.6 → 0.0; 33.3 → 0.0; 41.9 → 0.0; 50.0 → 0.0; 77.3 → 0.0
- c6__otcB100_W0__R100, issuer_2_with_observer [share 20%, all records]: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.5; 2.7 → 3.2; 2.8 → 3.1; 3.0 → 3.2; 3.1 → 3.3; 3.3 → 3.2; 3.5 → 3.8; 4.1 → 4.2
- c6__otcB100_W0__R100, issuer_2_with_observer [share 20%, its own devices]: 2.3 → 2.3; 2.5 → 2.3; 2.6 → 2.8; 2.7 → 4.1; 2.9 → 3.4; 3.0 → 2.9; 3.1 → 3.5; 3.3 → 3.7; 3.5 → 2.7; 4.1 → 3.6
- c6__otcB100_W0__R100, issuer_2_with_observer [share 20%, other issuers' devices]: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.5; 2.7 → 3.0; 2.8 → 2.9; 3.0 → 3.4; 3.1 → 3.4; 3.3 → 3.0; 3.5 → 4.0; 4.1 → 4.4
- c6__otcB100_W0__R100, issuer_2_with_first_relay [share 20%, all records]: 2.3 → 2.6; 2.5 → 2.4; 2.6 → 2.7; 2.7 → 3.0; 2.9 → 3.0; 3.0 → 3.1; 3.1 → 3.4; 3.3 → 3.3; 3.5 → 3.7; 4.1 → 4.3
- c6__otcB100_W0__R100, issuer_2_with_first_relay [share 20%, its own devices]: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.5; 2.8 → 3.4; 2.9 → 3.0; 3.0 → 3.5; 3.1 → 3.9; 3.3 → 3.5; 3.5 → 2.7; 4.1 → 3.9
- c6__otcB100_W0__R100, issuer_2_with_first_relay [share 20%, other issuers' devices]: 2.3 → 2.6; 2.5 → 2.3; 2.6 → 2.7; 2.7 → 3.0; 2.9 → 2.9; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.9; 4.1 → 4.4
- c6__otcB100_W0__R100, issuer_2_with_destination: 8.1 → 7.2; 9.4 → 8.4; 10.2 → 9.6; 10.9 → 11.1; 11.7 → 11.8; 12.4 → 11.7; 13.3 → 14.6; 14.4 → 15.4; 16.0 → 13.7; 20.1 → 19.1
- c6__otcB1_W0__R1, observer: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.2; 4.9 → 4.9; 5.1 → 4.7; 5.3 → 4.5; 5.6 → 5.4; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB1_W0__R1, first_hop: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 4.9; 5.1 → 4.7; 5.4 → 4.7; 5.6 → 5.2; 6.0 → 6.1; 6.5 → 5.9; 7.6 → 7.8
- c6__otcB1_W0__R1, destination: 4.2 → 3.8; 4.7 → 4.5; 5.0 → 4.9; 5.2 → 4.7; 5.5 → 4.4; 5.8 → 6.1; 6.1 → 6.2; 6.5 → 4.8; 7.0 → 6.9; 8.3 → 8.1
- c6__otcB1_W0__R1, destination_keyed: 7.3 → 7.4; 8.6 → 8.0; 9.5 → 9.2; 10.5 → 10.0; 11.6 → 11.1; 12.8 → 12.0; 14.4 → 13.3; 16.3 → 15.6; 19.2 → 15.5; 25.9 → 24.2
- c6__otcB1_W0__R1, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB1_W0__R1, issuer_0 [share 50%, all records]: 6.6 → 3.5; 7.6 → 4.7; 8.1 → 5.7; 8.7 → 5.4; 9.2 → 4.9; 9.7 → 5.4; 10.3 → 3.8; 11.1 → 5.1; 12.1 → 4.6; 14.9 → 5.6
- c6__otcB1_W0__R1, issuer_0 [share 50%, its own devices]: 6.4 → 5.6; 7.4 → 7.6; 7.9 → 8.0; 8.4 → 10.9; 8.9 → 9.5; 9.4 → 9.6; 9.9 → 9.2; 10.6 → 9.7; 11.6 → 10.1; 14.2 → 15.1
- c6__otcB1_W0__R1, issuer_0 [share 50%, other issuers' devices]: 6.8 → 0.0; 7.8 → 0.0; 8.4 → 0.0; 9.0 → 0.0; 9.5 → 0.0; 10.1 → 0.0; 10.7 → 0.0; 11.5 → 0.0; 12.6 → 0.0; 15.4 → 0.0
- c6__otcB1_W0__R1, issuer_0_with_observer [share 50%, all records]: 4.6 → 3.1; 5.4 → 3.8; 5.8 → 4.6; 6.2 → 5.4; 6.6 → 4.5; 7.1 → 4.8; 7.5 → 4.6; 8.1 → 4.8; 9.0 → 6.6; 11.1 → 6.6
- c6__otcB1_W0__R1, issuer_0_with_observer [share 50%, its own devices]: 5.0 → 6.5; 6.0 → 8.8; 6.7 → 9.3; 7.4 → 7.8; 8.3 → 9.0; 9.4 → 11.0; 10.8 → 10.6; 12.5 → 10.1; 14.9 → 9.9; 20.9 → 12.5
- c6__otcB1_W0__R1, issuer_0_with_observer [share 50%, other issuers' devices]: 3.2 → 0.1; 3.5 → 0.0; 3.8 → 0.0; 3.9 → 0.0; 4.1 → 0.0; 4.3 → 0.0; 4.5 → 0.0; 4.8 → 0.0; 5.1 → 0.0; 5.9 → 0.0
- c6__otcB1_W0__R1, issuer_0_with_first_relay [share 50%, all records]: 4.6 → 3.1; 5.4 → 3.5; 5.9 → 5.0; 6.3 → 5.1; 6.6 → 4.6; 7.1 → 4.8; 7.5 → 4.6; 8.1 → 4.8; 9.0 → 6.4; 11.2 → 6.9
- c6__otcB1_W0__R1, issuer_0_with_first_relay [share 50%, its own devices]: 5.0 → 6.5; 6.0 → 9.3; 6.7 → 8.7; 7.4 → 8.1; 8.3 → 9.5; 9.5 → 10.0; 10.8 → 10.9; 12.5 → 9.6; 14.9 → 10.0; 21.0 → 12.4
- c6__otcB1_W0__R1, issuer_0_with_first_relay [share 50%, other issuers' devices]: 3.2 → 0.2; 3.6 → 0.0; 3.8 → 0.0; 3.9 → 0.0; 4.1 → 0.0; 4.3 → 0.0; 4.5 → 0.0; 4.8 → 0.0; 5.1 → 0.0; 5.9 → 0.0
- c6__otcB1_W0__R1, issuer_0_with_destination: 5.8 → 7.9; 6.6 → 9.3; 7.0 → 8.8; 7.4 → 9.0; 7.8 → 7.8; 8.2 → 11.1; 8.7 → 9.3; 9.2 → 10.0; 10.0 → 11.6; 12.0 → 14.0
- c6__otcB1_W0__R1, issuer_1 [share 30%, all records]: 9.2 → 3.4; 10.8 → 3.2; 11.8 → 3.8; 12.7 → 4.2; 13.6 → 3.5; 14.5 → 4.0; 15.6 → 4.9; 17.0 → 4.1; 18.9 → 5.0; 23.7 → 6.3
- c6__otcB1_W0__R1, issuer_1 [share 30%, its own devices]: 8.9 → 9.1; 10.5 → 9.9; 11.5 → 12.4; 12.3 → 10.7; 13.2 → 13.7; 14.1 → 12.2; 15.2 → 15.9; 16.5 → 16.0; 18.3 → 16.2; 22.9 → 24.8
- c6__otcB1_W0__R1, issuer_1 [share 30%, other issuers' devices]: 9.3 → 0.0; 10.9 → 0.0; 11.9 → 0.0; 12.8 → 0.0; 13.8 → 0.0; 14.7 → 0.0; 15.8 → 0.0; 17.2 → 0.0; 19.1 → 0.0; 24.0 → 0.0
- c6__otcB1_W0__R1, issuer_1_with_observer [share 30%, all records]: 4.0 → 2.8; 4.9 → 3.4; 5.4 → 4.0; 5.9 → 3.9; 6.3 → 3.7; 6.8 → 4.1; 7.3 → 4.3; 7.9 → 4.6; 8.9 → 4.1; 11.1 → 7.0
- c6__otcB1_W0__R1, issuer_1_with_observer [share 30%, its own devices]: 6.4 → 9.4; 8.3 → 13.2; 9.7 → 12.2; 10.9 → 12.2; 12.0 → 13.9; 13.1 → 11.6; 14.4 → 15.0; 16.2 → 14.7; 19.1 → 14.2; 26.0 → 20.3
- c6__otcB1_W0__R1, issuer_1_with_observer [share 30%, other issuers' devices]: 2.9 → 0.6; 3.3 → 0.3; 3.5 → 0.0; 3.7 → 0.0; 3.9 → 0.0; 4.1 → 0.0; 4.3 → 0.1; 4.6 → 0.0; 5.0 → 0.0; 5.8 → 0.0
- c6__otcB1_W0__R1, issuer_1_with_first_relay [share 30%, all records]: 4.1 → 2.9; 4.9 → 3.2; 5.4 → 3.7; 5.9 → 3.7; 6.3 → 4.2; 6.8 → 4.0; 7.3 → 4.6; 7.9 → 4.4; 8.9 → 4.3; 11.2 → 7.0
- c6__otcB1_W0__R1, issuer_1_with_first_relay [share 30%, its own devices]: 6.4 → 9.1; 8.3 → 12.0; 9.7 → 10.9; 10.9 → 12.6; 12.0 → 14.4; 13.1 → 12.4; 14.5 → 16.0; 16.2 → 14.2; 19.1 → 15.2; 26.1 → 19.5
- c6__otcB1_W0__R1, issuer_1_with_first_relay [share 30%, other issuers' devices]: 2.9 → 0.6; 3.3 → 0.6; 3.5 → 0.0; 3.7 → 0.0; 3.9 → 0.0; 4.1 → 0.0; 4.4 → 0.1; 4.6 → 0.0; 5.0 → 0.0; 5.8 → 0.0
- c6__otcB1_W0__R1, issuer_1_with_destination: 8.1 → 7.3; 9.5 → 12.5; 10.4 → 11.6; 11.1 → 12.4; 11.9 → 12.7; 12.7 → 11.2; 13.5 → 16.2; 14.6 → 14.4; 16.1 → 18.8; 20.2 → 23.5
- c6__otcB1_W0__R1, issuer_2 [share 20%, all records]: 12.0 → 3.4; 14.3 → 3.0; 15.7 → 3.3; 17.0 → 3.3; 18.3 → 3.1; 19.7 → 3.9; 21.4 → 3.4; 23.4 → 4.5; 26.4 → 4.3; 34.0 → 3.2
- c6__otcB1_W0__R1, issuer_2 [share 20%, its own devices]: 11.7 → 14.9; 13.7 → 11.2; 15.0 → 14.6; 16.1 → 14.9; 17.3 → 15.4; 18.6 → 16.4; 20.0 → 20.1; 21.7 → 18.0; 24.1 → 28.5; 30.1 → 31.4
- c6__otcB1_W0__R1, issuer_2 [share 20%, other issuers' devices]: 12.1 → 0.0; 14.4 → 0.0; 15.9 → 0.0; 17.2 → 0.0; 18.6 → 0.0; 20.0 → 0.0; 21.7 → 0.0; 23.8 → 0.0; 27.0 → 0.0; 34.7 → 0.0
- c6__otcB1_W0__R1, issuer_2_with_observer [share 20%, all records]: 3.7 → 3.1; 4.3 → 2.9; 4.8 → 3.2; 5.4 → 3.3; 5.9 → 3.3; 6.4 → 4.1; 6.9 → 2.9; 7.6 → 4.0; 8.5 → 5.1; 10.9 → 5.8
- c6__otcB1_W0__R1, issuer_2_with_observer [share 20%, its own devices]: 5.8 → 12.8; 7.5 → 13.6; 8.9 → 17.0; 10.2 → 14.6; 11.4 → 16.2; 12.7 → 20.4; 14.3 → 15.1; 16.1 → 20.6; 19.0 → 24.3; 26.2 → 25.7
- c6__otcB1_W0__R1, issuer_2_with_observer [share 20%, other issuers' devices]: 3.6 → 2.1; 4.3 → 0.9; 4.8 → 0.7; 5.3 → 0.2; 5.8 → 0.2; 6.3 → 0.0; 6.9 → 0.0; 7.5 → 0.0; 8.5 → 0.0; 10.8 → 0.0
- c6__otcB1_W0__R1, issuer_2_with_first_relay [share 20%, all records]: 3.7 → 3.2; 4.3 → 3.1; 4.9 → 3.2; 5.4 → 3.1; 5.9 → 3.4; 6.4 → 4.2; 7.0 → 3.0; 7.6 → 3.9; 8.6 → 5.0; 10.9 → 5.7
- c6__otcB1_W0__R1, issuer_2_with_first_relay [share 20%, its own devices]: 5.8 → 12.0; 7.5 → 14.6; 9.0 → 16.4; 10.2 → 15.4; 11.5 → 17.5; 12.8 → 18.5; 14.3 → 16.2; 16.2 → 20.4; 19.0 → 23.5; 26.3 → 26.4
- c6__otcB1_W0__R1, issuer_2_with_first_relay [share 20%, other issuers' devices]: 2.8 → 1.3; 3.3 → 1.3; 3.7 → 0.4; 4.0 → 0.5; 4.3 → 0.4; 4.7 → 0.3; 5.3 → 0.0; 6.1 → 0.0; 7.2 → 0.0; 9.6 → 0.0
- c6__otcB1_W0__R1, issuer_2_with_destination: 10.8 → 13.3; 12.5 → 16.2; 13.7 → 15.4; 14.6 → 15.4; 15.6 → 14.4; 16.8 → 17.2; 17.9 → 14.1; 19.4 → 21.9; 21.5 → 28.5; 26.9 → 33.8
- c6__otcB1_W0__R100, observer: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB1_W0__R100, first_hop: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.7; 2.7 → 3.1; 2.9 → 3.1; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.3; 3.5 → 3.7; 4.1 → 4.3
- c6__otcB1_W0__R100, destination: 2.4 → 2.3; 2.7 → 2.4; 2.8 → 2.8; 2.9 → 3.3; 3.1 → 2.6; 3.2 → 3.2; 3.4 → 3.1; 3.5 → 3.5; 3.8 → 4.1; 4.4 → 4.1
- c6__otcB1_W0__R100, destination_keyed: 4.3 → 4.1; 5.0 → 5.1; 5.5 → 5.1; 6.0 → 5.8; 6.7 → 6.6; 7.5 → 7.0; 8.4 → 7.9; 9.6 → 8.8; 11.4 → 11.6; 15.4 → 15.0
- c6__otcB1_W0__R100, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB1_W0__R100, issuer_0 [share 50%, all records]: 3.8 → 2.0; 4.3 → 2.2; 4.6 → 2.2; 4.8 → 2.8; 5.0 → 2.5; 5.3 → 3.0; 5.6 → 3.1; 5.9 → 2.9; 6.5 → 3.2; 7.7 → 4.4
- c6__otcB1_W0__R100, issuer_0 [share 50%, its own devices]: 3.8 → 3.7; 4.3 → 4.4; 4.5 → 4.0; 4.8 → 5.2; 5.0 → 4.9; 5.2 → 5.8; 5.5 → 6.0; 5.9 → 5.9; 6.4 → 6.6; 7.6 → 9.3
- c6__otcB1_W0__R100, issuer_0 [share 50%, other issuers' devices]: 3.9 → 0.0; 4.3 → 0.0; 4.6 → 0.0; 4.8 → 0.0; 5.1 → 0.0; 5.4 → 0.0; 5.7 → 0.0; 6.0 → 0.0; 6.5 → 0.0; 7.8 → 0.0
- c6__otcB1_W0__R100, issuer_0_with_observer [share 50%, all records]: 2.8 → 2.2; 3.2 → 2.3; 3.4 → 2.4; 3.6 → 2.6; 3.8 → 2.8; 4.0 → 2.4; 4.2 → 3.1; 4.5 → 3.0; 4.9 → 3.4; 6.0 → 3.6
- c6__otcB1_W0__R100, issuer_0_with_observer [share 50%, its own devices]: 2.8 → 4.6; 3.2 → 4.6; 3.4 → 4.5; 3.6 → 5.2; 3.8 → 5.7; 4.0 → 4.3; 4.2 → 5.9; 4.5 → 6.0; 4.9 → 6.6; 5.9 → 7.4
- c6__otcB1_W0__R100, issuer_0_with_observer [share 50%, other issuers' devices]: 1.8 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.2 → 0.0; 2.3 → 0.0; 2.3 → 0.0; 2.4 → 0.0; 2.5 → 0.0; 2.7 → 0.0; 3.1 → 0.0
- c6__otcB1_W0__R100, issuer_0_with_first_relay [share 50%, all records]: 2.8 → 2.1; 3.2 → 2.2; 3.4 → 2.4; 3.6 → 2.7; 3.8 → 2.7; 4.0 → 2.4; 4.2 → 2.9; 4.5 → 2.9; 5.0 → 3.6; 6.0 → 3.7
- c6__otcB1_W0__R100, issuer_0_with_first_relay [share 50%, its own devices]: 2.8 → 4.4; 3.2 → 4.2; 3.4 → 4.7; 3.6 → 5.4; 3.8 → 5.7; 4.0 → 4.5; 4.2 → 5.6; 4.5 → 5.7; 4.9 → 6.8; 6.0 → 7.5
- c6__otcB1_W0__R100, issuer_0_with_first_relay [share 50%, other issuers' devices]: 1.8 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.2 → 0.0; 2.3 → 0.0; 2.3 → 0.0; 2.4 → 0.0; 2.5 → 0.0; 2.7 → 0.0; 3.1 → 0.0
- c6__otcB1_W0__R100, issuer_0_with_destination: 3.3 → 3.5; 3.7 → 4.8; 3.9 → 4.9; 4.1 → 6.0; 4.3 → 5.8; 4.4 → 5.4; 4.6 → 6.1; 4.9 → 6.0; 5.3 → 6.6; 6.1 → 8.1
- c6__otcB1_W0__R100, issuer_1 [share 30%, all records]: 5.7 → 2.0; 6.4 → 2.2; 7.0 → 2.3; 7.4 → 2.2; 7.8 → 2.2; 8.2 → 2.3; 8.7 → 2.6; 9.4 → 2.5; 10.2 → 2.8; 12.4 → 3.6
- c6__otcB1_W0__R100, issuer_1 [share 30%, its own devices]: 5.6 → 6.0; 6.3 → 6.7; 6.8 → 7.0; 7.3 → 7.7; 7.7 → 7.1; 8.1 → 7.9; 8.6 → 8.7; 9.2 → 8.7; 10.1 → 10.1; 12.1 → 13.0
- c6__otcB1_W0__R100, issuer_1 [share 30%, other issuers' devices]: 5.7 → 0.0; 6.5 → 0.0; 7.0 → 0.0; 7.4 → 0.0; 7.9 → 0.0; 8.3 → 0.0; 8.8 → 0.0; 9.4 → 0.0; 10.3 → 0.0; 12.5 → 0.0
- c6__otcB1_W0__R100, issuer_1_with_observer [share 30%, all records]: 2.5 → 1.9; 3.0 → 2.0; 3.2 → 2.0; 3.4 → 1.9; 3.6 → 2.4; 3.9 → 2.3; 4.1 → 2.4; 4.4 → 2.6; 4.9 → 2.9; 6.0 → 3.7
- c6__otcB1_W0__R100, issuer_1_with_observer [share 30%, its own devices]: 4.5 → 6.8; 5.5 → 7.6; 6.2 → 6.3; 6.8 → 6.7; 7.4 → 7.7; 8.0 → 7.6; 8.8 → 7.7; 9.7 → 8.8; 11.2 → 9.9; 15.2 → 11.6
- c6__otcB1_W0__R100, issuer_1_with_observer [share 30%, other issuers' devices]: 1.7 → 0.1; 1.9 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.2 → 0.0; 2.2 → 0.0; 2.3 → 0.0; 2.5 → 0.0; 2.6 → 0.0; 3.0 → 0.0
- c6__otcB1_W0__R100, issuer_1_with_first_relay [share 30%, all records]: 2.5 → 2.0; 3.0 → 2.1; 3.2 → 1.9; 3.5 → 2.0; 3.7 → 2.5; 3.9 → 2.2; 4.1 → 2.4; 4.4 → 2.8; 4.9 → 2.9; 6.0 → 3.6
- c6__otcB1_W0__R100, issuer_1_with_first_relay [share 30%, its own devices]: 4.5 → 7.0; 5.5 → 7.7; 6.2 → 6.2; 6.8 → 7.0; 7.4 → 7.8; 8.1 → 7.4; 8.8 → 7.6; 9.7 → 9.1; 11.2 → 9.6; 15.3 → 11.7
- c6__otcB1_W0__R100, issuer_1_with_first_relay [share 30%, other issuers' devices]: 1.7 → 0.1; 1.9 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.2 → 0.0; 2.3 → 0.0; 2.4 → 0.0; 2.5 → 0.0; 2.6 → 0.0; 3.0 → 0.0
- c6__otcB1_W0__R100, issuer_1_with_destination: 4.9 → 4.9; 5.5 → 6.8; 5.9 → 6.8; 6.3 → 6.9; 6.6 → 7.2; 6.9 → 8.4; 7.3 → 9.0; 7.8 → 9.3; 8.4 → 9.4; 10.0 → 13.0
- c6__otcB1_W0__R100, issuer_2 [share 20%, all records]: 7.8 → 1.5; 9.0 → 2.2; 9.8 → 2.2; 10.5 → 2.3; 11.2 → 2.3; 11.9 → 2.3; 12.8 → 2.5; 13.8 → 2.4; 15.3 → 2.7; 19.3 → 3.1
- c6__otcB1_W0__R100, issuer_2 [share 20%, its own devices]: 7.7 → 6.5; 8.8 → 9.6; 9.6 → 9.6; 10.3 → 11.4; 10.9 → 11.1; 11.6 → 12.1; 12.3 → 12.6; 13.4 → 14.1; 14.8 → 14.0; 18.5 → 20.0
- c6__otcB1_W0__R100, issuer_2 [share 20%, other issuers' devices]: 7.9 → 0.0; 9.1 → 0.0; 9.9 → 0.0; 10.6 → 0.0; 11.3 → 0.0; 12.0 → 0.0; 12.9 → 0.0; 13.9 → 0.0; 15.4 → 0.0; 19.5 → 0.0
- c6__otcB1_W0__R100, issuer_2_with_observer [share 20%, all records]: 2.3 → 1.6; 2.7 → 1.8; 3.0 → 1.7; 3.2 → 2.0; 3.4 → 2.0; 3.7 → 2.2; 4.0 → 2.3; 4.3 → 2.4; 4.8 → 2.7; 6.0 → 3.5
- c6__otcB1_W0__R100, issuer_2_with_observer [share 20%, its own devices]: 3.9 → 7.9; 5.0 → 10.9; 5.8 → 9.7; 6.5 → 9.7; 7.1 → 11.4; 7.9 → 10.2; 8.8 → 12.3; 9.8 → 11.9; 11.4 → 12.7; 15.5 → 16.5
- c6__otcB1_W0__R100, issuer_2_with_observer [share 20%, other issuers' devices]: 2.3 → 0.4; 2.7 → 0.0; 3.0 → 0.0; 3.2 → 0.0; 3.4 → 0.0; 3.7 → 0.0; 4.0 → 0.0; 4.3 → 0.0; 4.8 → 0.0; 5.9 → 0.0
- c6__otcB1_W0__R100, issuer_2_with_first_relay [share 20%, all records]: 2.3 → 1.5; 2.7 → 1.9; 3.0 → 1.7; 3.2 → 1.9; 3.5 → 2.0; 3.7 → 2.2; 4.0 → 2.2; 4.3 → 2.5; 4.8 → 2.7; 6.0 → 3.5
- c6__otcB1_W0__R100, issuer_2_with_first_relay [share 20%, its own devices]: 3.9 → 8.1; 5.0 → 10.4; 5.8 → 9.8; 6.5 → 9.1; 7.2 → 10.7; 7.9 → 10.7; 8.8 → 12.3; 9.8 → 12.2; 11.4 → 12.7; 15.6 → 16.7
- c6__otcB1_W0__R100, issuer_2_with_first_relay [share 20%, other issuers' devices]: 2.3 → 0.4; 2.7 → 0.1; 3.0 → 0.0; 3.2 → 0.0; 3.4 → 0.0; 3.7 → 0.0; 4.0 → 0.0; 4.3 → 0.0; 4.8 → 0.0; 6.0 → 0.0
- c6__otcB1_W0__R100, issuer_2_with_destination: 6.8 → 6.6; 7.8 → 8.9; 8.5 → 10.4; 9.0 → 11.5; 9.6 → 11.3; 10.1 → 11.3; 10.8 → 11.6; 11.6 → 12.7; 12.8 → 16.5; 15.6 → 18.9
- c6__otcB20_W0__R1, observer: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.2; 4.9 → 4.9; 5.1 → 4.7; 5.3 → 4.5; 5.6 → 5.4; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB20_W0__R1, first_hop: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 4.9; 5.1 → 4.7; 5.4 → 4.7; 5.6 → 5.2; 6.0 → 6.1; 6.5 → 5.9; 7.6 → 7.8
- c6__otcB20_W0__R1, destination: 4.2 → 3.8; 4.7 → 4.5; 5.0 → 4.9; 5.2 → 4.7; 5.5 → 4.4; 5.8 → 6.1; 6.1 → 6.2; 6.5 → 4.8; 7.0 → 6.9; 8.3 → 8.1
- c6__otcB20_W0__R1, destination_keyed: 7.3 → 7.4; 8.6 → 8.0; 9.5 → 9.2; 10.5 → 10.0; 11.6 → 11.1; 12.8 → 12.0; 14.4 → 13.3; 16.3 → 15.6; 19.2 → 15.5; 25.9 → 24.2
- c6__otcB20_W0__R1, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB20_W0__R1, issuer_0 [share 50%, all records]: 2.4 → 1.6; 2.9 → 1.3; 3.4 → 1.8; 3.9 → 2.1; 4.5 → 2.3; 5.0 → 3.3; 5.5 → 2.8; 5.9 → 3.5; 6.3 → 3.2; 7.1 → 2.3
- c6__otcB20_W0__R1, issuer_0 [share 50%, its own devices]: 2.4 → 3.2; 2.9 → 2.6; 3.4 → 3.6; 3.9 → 4.2; 4.5 → 4.2; 4.9 → 5.8; 5.4 → 4.8; 5.7 → 5.9; 6.1 → 5.9; 6.8 → 7.5
- c6__otcB20_W0__R1, issuer_0 [share 50%, other issuers' devices]: 2.4 → 0.0; 3.0 → 0.0; 3.4 → 0.0; 3.9 → 0.0; 4.5 → 0.0; 5.1 → 0.0; 5.6 → 0.0; 6.0 → 0.0; 6.5 → 0.0; 7.3 → 0.0
- c6__otcB20_W0__R1, issuer_0_with_observer [share 50%, all records]: 4.2 → 4.1; 4.8 → 4.2; 5.2 → 4.1; 5.7 → 5.0; 6.1 → 4.1; 6.7 → 4.5; 7.5 → 4.4; 8.6 → 4.8; 10.3 → 5.1; 14.0 → 5.8
- c6__otcB20_W0__R1, issuer_0_with_observer [share 50%, its own devices]: 4.2 → 3.3; 4.8 → 3.7; 5.3 → 3.4; 5.7 → 4.7; 6.2 → 5.2; 6.9 → 4.7; 7.7 → 5.9; 8.8 → 8.4; 10.5 → 8.3; 14.1 → 10.6
- c6__otcB20_W0__R1, issuer_0_with_observer [share 50%, other issuers' devices]: 4.2 → 5.0; 4.8 → 4.7; 5.2 → 4.8; 5.6 → 5.5; 6.1 → 3.3; 6.6 → 4.4; 7.3 → 2.3; 8.3 → 1.7; 10.0 → 1.5; 13.9 → 0.2
- c6__otcB20_W0__R1, issuer_0_with_first_relay [share 50%, all records]: 4.2 → 4.7; 4.8 → 4.4; 5.3 → 3.7; 5.7 → 4.8; 6.2 → 4.1; 6.7 → 4.5; 7.5 → 4.3; 8.6 → 5.0; 10.3 → 4.9; 14.1 → 6.0
- c6__otcB20_W0__R1, issuer_0_with_first_relay [share 50%, its own devices]: 4.3 → 3.7; 4.9 → 3.6; 5.3 → 3.6; 5.7 → 3.9; 6.2 → 5.0; 6.9 → 5.1; 7.7 → 6.2; 8.8 → 8.3; 10.5 → 7.7; 14.2 → 11.1
- c6__otcB20_W0__R1, issuer_0_with_first_relay [share 50%, other issuers' devices]: 4.2 → 5.6; 4.8 → 4.8; 5.2 → 4.9; 5.6 → 5.2; 6.1 → 3.6; 6.6 → 3.7; 7.3 → 2.8; 8.3 → 1.6; 10.0 → 1.5; 13.9 → 0.2
- c6__otcB20_W0__R1, issuer_0_with_destination: 5.6 → 6.4; 6.4 → 7.4; 7.0 → 7.3; 7.5 → 6.5; 8.1 → 9.4; 8.7 → 6.9; 9.4 → 8.3; 10.3 → 9.0; 11.6 → 9.1; 14.5 → 12.0
- c6__otcB20_W0__R1, issuer_1 [share 30%, all records]: 3.5 → 0.2; 4.3 → 0.6; 4.8 → 0.5; 5.6 → 6.0; 6.5 → 1.4; 7.7 → 2.1; 9.0 → 2.6; 10.7 → 3.0; 13.2 → 2.7; 17.9 → 3.5
- c6__otcB20_W0__R1, issuer_1 [share 30%, its own devices]: 3.6 → 0.7; 4.3 → 2.3; 5.0 → 2.3; 5.7 → 20.0; 6.7 → 4.3; 7.9 → 7.1; 9.2 → 8.4; 10.8 → 9.9; 13.4 → 7.6; 17.4 → 12.4
- c6__otcB20_W0__R1, issuer_1 [share 30%, other issuers' devices]: 3.4 → 0.0; 4.1 → 0.0; 4.5 → 0.0; 5.0 → 0.0; 5.7 → 0.0; 6.5 → 0.0; 7.5 → 0.0; 8.5 → 0.0; 9.6 → 0.0; 11.5 → 0.0
- c6__otcB20_W0__R1, issuer_1_with_observer [share 30%, all records]: 4.1 → 4.6; 4.6 → 4.2; 5.0 → 4.6; 5.3 → 4.1; 5.7 → 4.4; 6.1 → 4.9; 6.7 → 5.0; 7.4 → 4.2; 8.9 → 4.2; 12.9 → 6.0
- c6__otcB20_W0__R1, issuer_1_with_observer [share 30%, its own devices]: 4.1 → 4.1; 4.6 → 3.6; 5.0 → 4.0; 5.4 → 3.1; 5.8 → 3.8; 6.2 → 7.1; 6.8 → 6.8; 7.7 → 8.6; 9.3 → 9.1; 13.4 → 18.5
- c6__otcB20_W0__R1, issuer_1_with_observer [share 30%, other issuers' devices]: 4.1 → 4.8; 4.6 → 4.6; 5.0 → 4.5; 5.3 → 4.8; 5.7 → 4.4; 6.1 → 4.0; 6.6 → 4.8; 7.4 → 2.7; 8.8 → 1.5; 12.6 → 0.3
- c6__otcB20_W0__R1, issuer_1_with_first_relay [share 30%, all records]: 4.1 → 4.9; 4.6 → 3.9; 5.0 → 5.2; 5.3 → 3.9; 5.7 → 4.5; 6.1 → 4.6; 6.7 → 5.1; 7.5 → 4.6; 9.0 → 4.1; 12.9 → 6.1
- c6__otcB20_W0__R1, issuer_1_with_first_relay [share 30%, its own devices]: 4.1 → 4.6; 4.7 → 4.1; 5.0 → 4.1; 5.4 → 2.6; 5.8 → 3.3; 6.2 → 6.0; 6.8 → 6.8; 7.7 → 8.9; 9.3 → 9.1; 13.5 → 18.7
- c6__otcB20_W0__R1, issuer_1_with_first_relay [share 30%, other issuers' devices]: 4.1 → 5.0; 4.6 → 4.0; 5.0 → 5.5; 5.3 → 4.8; 5.7 → 4.5; 6.1 → 4.6; 6.6 → 3.8; 7.4 → 3.7; 8.8 → 1.3; 12.7 → 0.4
- c6__otcB20_W0__R1, issuer_1_with_destination: 7.9 → 10.2; 9.3 → 10.6; 10.3 → 9.6; 11.1 → 9.9; 12.0 → 11.9; 12.9 → 12.7; 14.0 → 13.2; 15.5 → 13.9; 17.6 → 15.4; 22.8 → 20.8
- c6__otcB20_W0__R1, issuer_2 [share 20%, all records]: 4.6 → 0.1; 5.3 → 0.3; 6.0 → 5.1; 6.6 → 0.9; 7.3 → 0.8; 8.2 → 1.0; 9.3 → 1.6; 10.9 → 1.8; 12.7 → 3.0; 15.9 → 2.6
- c6__otcB20_W0__R1, issuer_2 [share 20%, its own devices]: 4.7 → 0.5; 5.3 → 1.6; 5.8 → 1.8; 6.4 → 26.9; 7.2 → 6.8; 8.0 → 5.5; 9.3 → 8.6; 10.8 → 9.1; 12.6 → 13.3; 15.0 → 16.2
- c6__otcB20_W0__R1, issuer_2 [share 20%, other issuers' devices]: 4.6 → 0.0; 5.3 → 0.0; 6.0 → 0.0; 6.7 → 0.0; 7.3 → 0.0; 8.2 → 0.0; 9.3 → 0.0; 10.9 → 0.0; 12.8 → 0.0; 16.1 → 0.0
- c6__otcB20_W0__R1, issuer_2_with_observer [share 20%, all records]: 4.1 → 3.5; 4.5 → 4.2; 4.9 → 5.2; 5.2 → 4.4; 5.5 → 4.4; 5.8 → 5.6; 6.3 → 6.1; 6.9 → 5.2; 8.0 → 4.4; 11.9 → 5.4
- c6__otcB20_W0__R1, issuer_2_with_observer [share 20%, its own devices]: 4.1 → 2.9; 4.5 → 3.1; 4.9 → 3.9; 5.2 → 5.7; 5.5 → 6.0; 5.9 → 5.0; 6.4 → 7.8; 7.1 → 10.2; 8.5 → 9.9; 12.7 → 20.2
- c6__otcB20_W0__R1, issuer_2_with_observer [share 20%, other issuers' devices]: 4.1 → 3.6; 4.5 → 4.7; 4.8 → 5.3; 5.2 → 4.0; 5.5 → 4.3; 5.8 → 5.8; 6.2 → 5.5; 6.8 → 4.3; 7.9 → 3.4; 11.7 → 1.2
- c6__otcB20_W0__R1, issuer_2_with_first_relay [share 20%, all records]: 4.1 → 3.6; 4.5 → 4.2; 4.9 → 5.3; 5.2 → 4.1; 5.5 → 4.9; 5.8 → 5.7; 6.3 → 5.8; 6.9 → 5.7; 8.0 → 4.3; 11.9 → 5.5
- c6__otcB20_W0__R1, issuer_2_with_first_relay [share 20%, its own devices]: 4.1 → 3.1; 4.6 → 3.7; 4.9 → 4.2; 5.2 → 5.0; 5.5 → 5.2; 5.9 → 4.2; 6.4 → 7.3; 7.1 → 9.4; 8.5 → 10.7; 12.7 → 20.4
- c6__otcB20_W0__R1, issuer_2_with_first_relay [share 20%, other issuers' devices]: 4.1 → 3.6; 4.5 → 4.4; 4.9 → 5.5; 5.2 → 4.0; 5.5 → 4.7; 5.8 → 6.0; 6.2 → 5.5; 6.9 → 4.9; 8.0 → 3.4; 11.7 → 1.3
- c6__otcB20_W0__R1, issuer_2_with_destination: 10.3 → 11.0; 12.1 → 12.8; 13.2 → 14.1; 14.3 → 9.9; 15.5 → 14.4; 16.7 → 17.0; 18.1 → 22.2; 20.0 → 17.2; 22.8 → 20.4; 29.4 → 28.0
- c6__otcB20_W0__R100, observer: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB20_W0__R100, first_hop: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.7; 2.7 → 3.1; 2.9 → 3.1; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.3; 3.5 → 3.7; 4.1 → 4.3
- c6__otcB20_W0__R100, destination: 2.4 → 2.3; 2.7 → 2.4; 2.8 → 2.8; 2.9 → 3.3; 3.1 → 2.6; 3.2 → 3.2; 3.4 → 3.1; 3.5 → 3.5; 3.8 → 4.1; 4.4 → 4.1
- c6__otcB20_W0__R100, destination_keyed: 4.3 → 4.1; 5.0 → 5.1; 5.5 → 5.1; 6.0 → 5.8; 6.7 → 6.6; 7.5 → 7.0; 8.4 → 7.9; 9.6 → 8.8; 11.4 → 11.6; 15.4 → 15.0
- c6__otcB20_W0__R100, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB20_W0__R100, issuer_0 [share 50%, all records]: 2.8 → 0.8; 3.7 → 1.0; 4.3 → 1.2; 4.8 → 1.4; 5.1 → 1.5; 5.4 → 1.6; 5.7 → 1.3; 6.0 → 1.3; 6.4 → 1.7; 7.3 → 1.9
- c6__otcB20_W0__R100, issuer_0 [share 50%, its own devices]: 2.8 → 1.6; 3.7 → 2.0; 4.3 → 2.3; 4.8 → 2.8; 5.1 → 2.9; 5.4 → 3.0; 5.7 → 2.8; 6.0 → 2.5; 6.4 → 3.4; 7.3 → 4.0
- c6__otcB20_W0__R100, issuer_0 [share 50%, other issuers' devices]: 2.4 → 0.0; 2.9 → 0.0; 3.1 → 0.0; 3.3 → 0.0; 3.5 → 0.0; 3.7 → 0.0; 3.8 → 0.0; 4.0 → 0.0; 4.3 → 0.0; 4.9 → 0.0
- c6__otcB20_W0__R100, issuer_0_with_observer [share 50%, all records]: 2.4 → 2.2; 2.7 → 2.7; 2.8 → 2.4; 3.0 → 2.9; 3.2 → 3.0; 3.4 → 3.1; 3.7 → 3.0; 4.0 → 2.7; 4.6 → 2.4; 6.0 → 2.8
- c6__otcB20_W0__R100, issuer_0_with_observer [share 50%, its own devices]: 2.4 → 2.1; 2.7 → 2.8; 2.8 → 2.8; 3.0 → 3.5; 3.2 → 3.1; 3.4 → 3.6; 3.7 → 4.2; 4.1 → 4.4; 4.6 → 4.2; 6.0 → 5.4
- c6__otcB20_W0__R100, issuer_0_with_observer [share 50%, other issuers' devices]: 2.4 → 2.3; 2.7 → 2.6; 2.8 → 2.2; 3.0 → 2.2; 3.2 → 3.0; 3.4 → 2.3; 3.7 → 2.0; 4.0 → 0.9; 4.5 → 0.7; 6.0 → 0.1
- c6__otcB20_W0__R100, issuer_0_with_first_relay [share 50%, all records]: 2.4 → 2.4; 2.7 → 2.5; 2.9 → 2.4; 3.0 → 2.8; 3.2 → 3.0; 3.4 → 3.0; 3.7 → 3.0; 4.0 → 2.8; 4.6 → 2.3; 6.0 → 2.8
- c6__otcB20_W0__R100, issuer_0_with_first_relay [share 50%, its own devices]: 2.4 → 2.3; 2.7 → 2.8; 2.9 → 2.7; 3.0 → 3.4; 3.2 → 3.1; 3.4 → 3.8; 3.7 → 4.4; 4.1 → 4.2; 4.6 → 4.2; 6.0 → 5.3
- c6__otcB20_W0__R100, issuer_0_with_first_relay [share 50%, other issuers' devices]: 2.4 → 2.6; 2.7 → 2.1; 2.9 → 2.2; 3.0 → 2.2; 3.2 → 2.9; 3.4 → 2.2; 3.7 → 1.9; 4.0 → 1.2; 4.6 → 0.5; 6.0 → 0.1
- c6__otcB20_W0__R100, issuer_0_with_destination: 3.2 → 3.9; 3.5 → 4.7; 3.7 → 4.8; 3.9 → 3.7; 4.1 → 5.0; 4.3 → 4.8; 4.6 → 5.3; 4.9 → 4.8; 5.4 → 5.5; 6.6 → 6.4
- c6__otcB20_W0__R100, issuer_1 [share 30%, all records]: 3.6 → 0.6; 4.7 → 0.8; 5.6 → 1.3; 6.5 → 1.2; 7.4 → 1.4; 8.1 → 1.4; 8.7 → 1.4; 9.4 → 1.6; 10.2 → 1.5; 11.8 → 1.6
- c6__otcB20_W0__R100, issuer_1 [share 30%, its own devices]: 3.6 → 1.8; 4.7 → 2.7; 5.6 → 4.3; 6.5 → 3.6; 7.3 → 4.6; 8.0 → 4.7; 8.7 → 4.3; 9.3 → 5.7; 10.1 → 4.9; 11.8 → 5.9
- c6__otcB20_W0__R100, issuer_1 [share 30%, other issuers' devices]: 3.3 → 0.0; 4.0 → 0.0; 4.5 → 0.0; 5.0 → 0.0; 5.4 → 0.0; 5.7 → 0.0; 6.0 → 0.0; 6.4 → 0.0; 6.9 → 0.0; 8.0 → 0.0
- c6__otcB20_W0__R100, issuer_1_with_observer [share 30%, all records]: 2.3 → 2.4; 2.6 → 2.5; 2.7 → 3.0; 2.9 → 2.8; 3.0 → 3.0; 3.2 → 2.8; 3.4 → 3.1; 3.7 → 3.2; 4.1 → 2.8; 5.3 → 2.9
- c6__otcB20_W0__R100, issuer_1_with_observer [share 30%, its own devices]: 2.3 → 2.5; 2.6 → 2.9; 2.7 → 2.9; 2.9 → 2.7; 3.0 → 3.9; 3.2 → 2.7; 3.4 → 5.1; 3.7 → 5.5; 4.2 → 5.4; 5.4 → 8.6
- c6__otcB20_W0__R100, issuer_1_with_observer [share 30%, other issuers' devices]: 2.3 → 2.3; 2.6 → 2.5; 2.7 → 2.9; 2.9 → 2.8; 3.0 → 2.6; 3.2 → 2.7; 3.4 → 2.5; 3.7 → 2.3; 4.1 → 1.7; 5.3 → 0.4
- c6__otcB20_W0__R100, issuer_1_with_first_relay [share 30%, all records]: 2.3 → 2.4; 2.6 → 2.4; 2.8 → 3.0; 2.9 → 2.7; 3.0 → 3.1; 3.2 → 2.7; 3.4 → 3.2; 3.7 → 3.2; 4.1 → 3.1; 5.4 → 2.8
- c6__otcB20_W0__R100, issuer_1_with_first_relay [share 30%, its own devices]: 2.3 → 2.5; 2.6 → 2.4; 2.8 → 3.0; 2.9 → 2.9; 3.1 → 3.4; 3.2 → 3.1; 3.4 → 4.9; 3.7 → 5.5; 4.2 → 6.3; 5.5 → 7.9
- c6__otcB20_W0__R100, issuer_1_with_first_relay [share 30%, other issuers' devices]: 2.3 → 2.4; 2.6 → 2.4; 2.8 → 3.1; 2.9 → 2.6; 3.0 → 3.0; 3.2 → 2.7; 3.4 → 2.5; 3.7 → 2.3; 4.1 → 1.7; 5.3 → 0.4
- c6__otcB20_W0__R100, issuer_1_with_destination: 4.7 → 5.6; 5.3 → 6.1; 5.7 → 7.2; 6.0 → 6.3; 6.3 → 7.7; 6.7 → 6.7; 7.1 → 8.6; 7.7 → 8.6; 8.4 → 8.7; 10.3 → 10.1
- c6__otcB20_W0__R100, issuer_2 [share 20%, all records]: 4.8 → 0.5; 6.0 → 0.8; 7.0 → 0.9; 8.0 → 0.7; 9.1 → 0.9; 10.4 → 1.1; 11.8 → 1.4; 13.1 → 1.4; 14.7 → 1.2; 19.2 → 1.5
- c6__otcB20_W0__R100, issuer_2 [share 20%, its own devices]: 4.8 → 2.7; 6.0 → 3.9; 7.0 → 4.9; 8.1 → 4.1; 9.2 → 4.8; 10.5 → 5.5; 11.7 → 7.0; 13.1 → 7.3; 14.6 → 5.7; 18.4 → 8.5
- c6__otcB20_W0__R100, issuer_2 [share 20%, other issuers' devices]: 4.6 → 0.0; 5.5 → 0.0; 6.1 → 0.0; 6.7 → 0.0; 7.3 → 0.0; 7.9 → 0.0; 8.6 → 0.0; 9.3 → 0.0; 10.3 → 0.0; 14.1 → 0.0
- c6__otcB20_W0__R100, issuer_2_with_observer [share 20%, all records]: 2.3 → 2.2; 2.5 → 2.4; 2.7 → 3.0; 2.8 → 2.7; 3.0 → 3.3; 3.1 → 3.2; 3.3 → 2.9; 3.5 → 3.5; 3.9 → 3.5; 5.0 → 3.2
- c6__otcB20_W0__R100, issuer_2_with_observer [share 20%, its own devices]: 2.3 → 1.9; 2.6 → 2.1; 2.7 → 3.2; 2.9 → 2.6; 3.0 → 3.6; 3.2 → 4.4; 3.3 → 3.0; 3.6 → 4.6; 4.0 → 7.8; 5.1 → 11.4
- c6__otcB20_W0__R100, issuer_2_with_observer [share 20%, other issuers' devices]: 2.3 → 2.2; 2.5 → 2.5; 2.7 → 3.1; 2.8 → 2.6; 3.0 → 3.1; 3.1 → 3.0; 3.3 → 2.7; 3.5 → 3.3; 3.9 → 2.6; 5.0 → 1.1
- c6__otcB20_W0__R100, issuer_2_with_first_relay [share 20%, all records]: 2.3 → 2.2; 2.6 → 2.4; 2.7 → 2.7; 2.8 → 2.8; 3.0 → 3.1; 3.1 → 3.2; 3.3 → 2.9; 3.5 → 3.4; 3.9 → 3.7; 5.0 → 3.1
- c6__otcB20_W0__R100, issuer_2_with_first_relay [share 20%, its own devices]: 2.3 → 1.8; 2.6 → 1.8; 2.7 → 3.8; 2.9 → 2.3; 3.0 → 3.9; 3.2 → 3.9; 3.3 → 3.2; 3.6 → 4.1; 4.0 → 8.3; 5.1 → 11.2
- c6__otcB20_W0__R100, issuer_2_with_first_relay [share 20%, other issuers' devices]: 2.3 → 2.3; 2.5 → 2.5; 2.7 → 2.5; 2.8 → 2.9; 3.0 → 2.9; 3.1 → 3.0; 3.3 → 2.9; 3.5 → 3.2; 3.9 → 2.7; 5.0 → 1.0
- c6__otcB20_W0__R100, issuer_2_with_destination: 6.5 → 7.0; 7.5 → 9.3; 8.1 → 10.6; 8.6 → 8.9; 9.2 → 11.0; 9.7 → 11.6; 10.4 → 10.9; 11.2 → 12.2; 12.4 → 13.8; 15.4 → 17.4
- c6__otcB5_W0__R1, observer: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.2; 4.9 → 4.9; 5.1 → 4.7; 5.3 → 4.5; 5.6 → 5.4; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB5_W0__R1, first_hop: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 4.9; 5.1 → 4.7; 5.4 → 4.7; 5.6 → 5.2; 6.0 → 6.1; 6.5 → 5.9; 7.6 → 7.8
- c6__otcB5_W0__R1, destination: 4.2 → 3.8; 4.7 → 4.5; 5.0 → 4.9; 5.2 → 4.7; 5.5 → 4.4; 5.8 → 6.1; 6.1 → 6.2; 6.5 → 4.8; 7.0 → 6.9; 8.3 → 8.1
- c6__otcB5_W0__R1, destination_keyed: 7.3 → 7.4; 8.6 → 8.0; 9.5 → 9.2; 10.5 → 10.0; 11.6 → 11.1; 12.8 → 12.0; 14.4 → 13.3; 16.3 → 15.6; 19.2 → 15.5; 25.9 → 24.2
- c6__otcB5_W0__R1, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB5_W0__R1, issuer_0 [share 50%, all records]: 4.5 → 3.6; 5.1 → 3.7; 5.4 → 3.3; 5.6 → 4.0; 5.8 → 4.1; 6.0 → 2.9; 6.2 → 2.7; 6.5 → 2.0; 6.8 → 2.8; 7.6 → 2.4
- c6__otcB5_W0__R1, issuer_0 [share 50%, its own devices]: 4.4 → 5.8; 5.0 → 6.2; 5.3 → 5.2; 5.5 → 5.4; 5.6 → 6.8; 5.8 → 7.2; 6.0 → 5.8; 6.2 → 5.4; 6.5 → 6.4; 7.3 → 7.8
- c6__otcB5_W0__R1, issuer_0 [share 50%, other issuers' devices]: 4.5 → 0.0; 5.3 → 0.0; 5.6 → 0.0; 5.8 → 0.0; 6.0 → 0.0; 6.2 → 0.0; 6.4 → 0.0; 6.7 → 0.0; 7.0 → 0.0; 7.8 → 0.0
- c6__otcB5_W0__R1, issuer_0_with_observer [share 50%, all records]: 3.6 → 4.1; 4.2 → 3.3; 4.5 → 3.1; 4.8 → 4.1; 5.1 → 4.0; 5.4 → 3.9; 5.7 → 4.4; 6.1 → 4.5; 6.5 → 4.3; 7.7 → 6.4
- c6__otcB5_W0__R1, issuer_0_with_observer [share 50%, its own devices]: 3.7 → 5.2; 4.2 → 5.6; 4.5 → 6.0; 4.8 → 7.1; 5.1 → 7.6; 5.4 → 7.5; 5.7 → 8.4; 6.1 → 7.8; 6.6 → 7.9; 7.7 → 12.2
- c6__otcB5_W0__R1, issuer_0_with_observer [share 50%, other issuers' devices]: 3.6 → 3.7; 4.1 → 1.3; 4.4 → 0.4; 4.7 → 0.9; 5.0 → 0.5; 5.3 → 0.1; 5.6 → 0.4; 6.0 → 0.0; 6.5 → 0.0; 7.6 → 0.0
- c6__otcB5_W0__R1, issuer_0_with_first_relay [share 50%, all records]: 3.6 → 4.1; 4.2 → 2.9; 4.5 → 3.4; 4.8 → 4.2; 5.1 → 4.1; 5.4 → 3.5; 5.7 → 4.7; 6.1 → 4.5; 6.6 → 4.3; 7.7 → 6.4
- c6__otcB5_W0__R1, issuer_0_with_first_relay [share 50%, its own devices]: 3.7 → 5.0; 4.2 → 5.4; 4.5 → 6.5; 4.8 → 7.0; 5.1 → 7.1; 5.4 → 7.9; 5.7 → 8.6; 6.1 → 8.3; 6.6 → 7.3; 7.7 → 12.4
- c6__otcB5_W0__R1, issuer_0_with_first_relay [share 50%, other issuers' devices]: 3.6 → 3.5; 4.1 → 1.0; 4.4 → 0.8; 4.7 → 0.7; 5.0 → 0.5; 5.3 → 0.1; 5.6 → 0.4; 6.0 → 0.0; 6.5 → 0.0; 7.6 → 0.0
- c6__otcB5_W0__R1, issuer_0_with_destination: 7.2 → 5.8; 8.3 → 6.2; 9.0 → 6.2; 9.6 → 6.0; 10.2 → 8.0; 10.8 → 7.2; 11.5 → 8.0; 12.3 → 10.3; 13.5 → 10.3; 16.3 → 12.8
- c6__otcB5_W0__R1, issuer_1 [share 30%, all records]: 5.8 → 2.0; 7.1 → 2.6; 7.8 → 2.2; 8.3 → 3.3; 8.8 → 2.4; 9.2 → 3.5; 9.8 → 3.4; 10.4 → 3.2; 11.1 → 2.5; 12.6 → 3.5
- c6__otcB5_W0__R1, issuer_1 [share 30%, its own devices]: 5.8 → 6.6; 7.1 → 8.3; 7.7 → 6.4; 8.2 → 10.4; 8.7 → 8.4; 9.1 → 9.6; 9.6 → 10.7; 10.2 → 10.4; 11.0 → 11.7; 12.8 → 12.4
- c6__otcB5_W0__R1, issuer_1 [share 30%, other issuers' devices]: 5.9 → 0.0; 7.1 → 0.0; 7.8 → 0.0; 8.3 → 0.0; 8.8 → 0.0; 9.3 → 0.0; 9.9 → 0.0; 10.5 → 0.0; 11.2 → 0.0; 12.6 → 0.0
- c6__otcB5_W0__R1, issuer_1_with_observer [share 30%, all records]: 3.3 → 3.9; 3.7 → 3.4; 4.0 → 3.3; 4.3 → 3.3; 4.6 → 4.1; 4.9 → 2.9; 5.3 → 3.6; 5.7 → 4.4; 6.2 → 3.9; 7.4 → 6.9
- c6__otcB5_W0__R1, issuer_1_with_observer [share 30%, its own devices]: 4.8 → 3.6; 5.8 → 6.6; 6.5 → 8.8; 7.1 → 10.2; 7.8 → 9.1; 8.6 → 11.2; 9.5 → 10.1; 10.6 → 12.9; 12.1 → 13.4; 15.7 → 20.3
- c6__otcB5_W0__R1, issuer_1_with_observer [share 30%, other issuers' devices]: 3.3 → 3.8; 3.7 → 2.3; 4.0 → 1.5; 4.3 → 1.3; 4.6 → 0.8; 4.9 → 0.4; 5.2 → 0.6; 5.6 → 0.2; 6.2 → 0.1; 7.3 → 0.1
- c6__otcB5_W0__R1, issuer_1_with_first_relay [share 30%, all records]: 3.3 → 4.3; 3.7 → 2.9; 4.0 → 3.7; 4.3 → 3.3; 4.6 → 4.1; 4.9 → 3.0; 5.3 → 3.6; 5.7 → 4.3; 6.2 → 4.2; 7.4 → 6.8
- c6__otcB5_W0__R1, issuer_1_with_first_relay [share 30%, its own devices]: 4.8 → 4.0; 5.8 → 5.9; 6.5 → 8.3; 7.1 → 10.9; 7.8 → 8.9; 8.6 → 11.7; 9.5 → 10.6; 10.7 → 12.6; 12.2 → 14.5; 15.7 → 19.3
- c6__otcB5_W0__R1, issuer_1_with_first_relay [share 30%, other issuers' devices]: 3.3 → 4.1; 3.7 → 2.1; 4.0 → 1.9; 4.3 → 1.2; 4.6 → 0.9; 4.9 → 0.4; 5.2 → 0.6; 5.6 → 0.2; 6.2 → 0.1; 7.4 → 0.1
- c6__otcB5_W0__R1, issuer_1_with_destination: 9.7 → 8.3; 11.6 → 8.3; 12.7 → 9.6; 13.8 → 11.6; 14.9 → 11.9; 15.9 → 14.0; 17.1 → 12.2; 18.6 → 15.4; 20.8 → 16.5; 26.4 → 20.7
- c6__otcB5_W0__R1, issuer_2 [share 20%, all records]: 7.2 → 1.5; 9.0 → 1.9; 10.1 → 2.4; 11.0 → 2.0; 11.8 → 2.5; 12.5 → 3.5; 13.4 → 3.2; 14.3 → 3.3; 15.6 → 3.1; 18.4 → 1.7
- c6__otcB5_W0__R1, issuer_2 [share 20%, its own devices]: 7.4 → 8.9; 9.1 → 9.1; 10.1 → 11.0; 10.9 → 10.7; 11.7 → 12.3; 12.4 → 17.0; 13.1 → 15.7; 13.9 → 13.3; 14.8 → 15.7; 16.7 → 18.8
- c6__otcB5_W0__R1, issuer_2 [share 20%, other issuers' devices]: 7.1 → 0.0; 9.0 → 0.0; 10.1 → 0.0; 11.0 → 0.0; 11.8 → 0.0; 12.6 → 0.0; 13.4 → 0.0; 14.4 → 0.0; 15.8 → 0.0; 18.7 → 0.0
- c6__otcB5_W0__R1, issuer_2_with_observer [share 20%, all records]: 4.4 → 3.8; 5.2 → 3.8; 5.7 → 3.9; 6.2 → 3.6; 6.8 → 3.5; 7.5 → 3.9; 8.3 → 3.8; 9.5 → 4.2; 11.1 → 4.5; 14.5 → 5.7
- c6__otcB5_W0__R1, issuer_2_with_observer [share 20%, its own devices]: 4.5 → 5.0; 5.4 → 5.0; 6.0 → 6.0; 6.6 → 10.2; 7.2 → 14.6; 8.0 → 15.1; 8.9 → 14.1; 10.0 → 17.2; 11.6 → 20.6; 15.1 → 25.7
- c6__otcB5_W0__R1, issuer_2_with_observer [share 20%, other issuers' devices]: 3.3 → 3.2; 3.8 → 3.0; 4.2 → 2.2; 4.6 → 2.3; 5.1 → 2.1; 5.7 → 2.6; 6.3 → 1.8; 7.2 → 1.0; 8.8 → 0.5; 12.6 → 0.1
- c6__otcB5_W0__R1, issuer_2_with_first_relay [share 20%, all records]: 4.5 → 3.9; 5.2 → 3.9; 5.7 → 3.7; 6.2 → 3.4; 6.8 → 4.0; 7.5 → 4.0; 8.3 → 3.7; 9.5 → 3.7; 11.1 → 5.0; 14.5 → 5.5
- c6__otcB5_W0__R1, issuer_2_with_first_relay [share 20%, its own devices]: 4.6 → 4.7; 5.4 → 5.7; 6.0 → 6.0; 6.6 → 10.4; 7.2 → 14.6; 8.0 → 15.1; 8.9 → 13.3; 10.1 → 17.0; 11.6 → 20.6; 15.2 → 25.7
- c6__otcB5_W0__R1, issuer_2_with_first_relay [share 20%, other issuers' devices]: 3.3 → 3.1; 3.8 → 2.8; 4.2 → 2.6; 4.7 → 2.1; 5.1 → 2.1; 5.7 → 2.6; 6.3 → 1.9; 7.2 → 1.2; 8.8 → 0.4; 12.6 → 0.1
- c6__otcB5_W0__R1, issuer_2_with_destination: 12.4 → 9.7; 14.8 → 12.5; 16.3 → 13.3; 17.7 → 12.8; 19.1 → 15.9; 20.5 → 16.2; 22.1 → 16.7; 24.2 → 17.8; 27.0 → 23.5; 33.3 → 29.8
- c6__otcB5_W0__R100, observer: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB5_W0__R100, first_hop: 2.3 → 2.4; 2.5 → 2.5; 2.6 → 2.7; 2.7 → 3.1; 2.9 → 3.1; 3.0 → 3.2; 3.1 → 3.4; 3.3 → 3.3; 3.5 → 3.7; 4.1 → 4.3
- c6__otcB5_W0__R100, destination: 2.4 → 2.3; 2.7 → 2.4; 2.8 → 2.8; 2.9 → 3.3; 3.1 → 2.6; 3.2 → 3.2; 3.4 → 3.1; 3.5 → 3.5; 3.8 → 4.1; 4.4 → 4.1
- c6__otcB5_W0__R100, destination_keyed: 4.3 → 4.1; 5.0 → 5.1; 5.5 → 5.1; 6.0 → 5.8; 6.7 → 6.6; 7.5 → 7.0; 8.4 → 7.9; 9.6 → 8.8; 11.4 → 11.6; 15.4 → 15.0
- c6__otcB5_W0__R100, first_relay_with_destination: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB5_W0__R100, issuer_0 [share 50%, all records]: 2.7 → 1.5; 2.9 → 1.6; 3.0 → 1.6; 3.1 → 1.5; 3.2 → 1.6; 3.3 → 1.9; 3.4 → 1.8; 3.5 → 1.9; 3.6 → 1.7; 4.0 → 1.9
- c6__otcB5_W0__R100, issuer_0 [share 50%, its own devices]: 2.7 → 2.8; 2.9 → 3.1; 3.0 → 2.9; 3.1 → 3.0; 3.2 → 3.2; 3.3 → 3.8; 3.4 → 3.3; 3.5 → 4.0; 3.6 → 3.6; 4.0 → 4.0
- c6__otcB5_W0__R100, issuer_0 [share 50%, other issuers' devices]: 2.7 → 0.0; 2.9 → 0.0; 3.0 → 0.0; 3.1 → 0.0; 3.2 → 0.0; 3.3 → 0.0; 3.4 → 0.0; 3.5 → 0.0; 3.7 → 0.0; 4.0 → 0.0
- c6__otcB5_W0__R100, issuer_0_with_observer [share 50%, all records]: 2.2 → 1.9; 2.5 → 1.7; 2.7 → 2.0; 2.9 → 2.3; 3.0 → 2.1; 3.1 → 1.9; 3.3 → 2.4; 3.5 → 2.6; 3.8 → 2.6; 4.5 → 2.6
- c6__otcB5_W0__R100, issuer_0_with_observer [share 50%, its own devices]: 2.2 → 3.6; 2.5 → 3.3; 2.7 → 4.0; 2.9 → 4.2; 3.0 → 4.2; 3.1 → 4.0; 3.3 → 4.6; 3.5 → 5.0; 3.8 → 5.1; 4.4 → 5.1
- c6__otcB5_W0__R100, issuer_0_with_observer [share 50%, other issuers' devices]: 2.2 → 0.3; 2.5 → 0.2; 2.7 → 0.0; 2.8 → 0.0; 3.0 → 0.0; 3.1 → 0.0; 3.3 → 0.0; 3.5 → 0.0; 3.8 → 0.0; 4.5 → 0.0
- c6__otcB5_W0__R100, issuer_0_with_first_relay [share 50%, all records]: 2.2 → 1.9; 2.5 → 1.6; 2.7 → 2.0; 2.9 → 2.2; 3.0 → 2.1; 3.1 → 2.1; 3.3 → 2.4; 3.5 → 2.3; 3.8 → 2.7; 4.5 → 2.6
- c6__otcB5_W0__R100, issuer_0_with_first_relay [share 50%, its own devices]: 2.2 → 3.5; 2.5 → 3.1; 2.7 → 3.9; 2.9 → 4.1; 3.0 → 4.3; 3.2 → 4.0; 3.3 → 4.7; 3.5 → 4.6; 3.8 → 5.3; 4.5 → 5.1
- c6__otcB5_W0__R100, issuer_0_with_first_relay [share 50%, other issuers' devices]: 2.2 → 0.3; 2.5 → 0.2; 2.7 → 0.0; 2.9 → 0.0; 3.0 → 0.0; 3.1 → 0.0; 3.3 → 0.0; 3.5 → 0.0; 3.8 → 0.0; 4.5 → 0.0
- c6__otcB5_W0__R100, issuer_0_with_destination: 4.4 → 3.4; 5.0 → 3.8; 5.4 → 3.9; 5.7 → 4.1; 6.0 → 4.8; 6.4 → 4.2; 6.7 → 4.5; 7.2 → 4.9; 7.8 → 5.4; 9.3 → 5.3
- c6__otcB5_W0__R100, issuer_1 [share 30%, all records]: 4.0 → 1.3; 4.5 → 1.6; 4.7 → 1.5; 4.9 → 1.8; 5.1 → 1.7; 5.3 → 1.3; 5.5 → 2.0; 5.8 → 1.7; 6.1 → 1.4; 6.9 → 1.8
- c6__otcB5_W0__R100, issuer_1 [share 30%, its own devices]: 4.0 → 3.9; 4.5 → 4.8; 4.7 → 4.8; 4.9 → 5.6; 5.1 → 5.5; 5.2 → 4.3; 5.4 → 6.3; 5.7 → 6.4; 6.0 → 5.1; 6.8 → 6.9
- c6__otcB5_W0__R100, issuer_1 [share 30%, other issuers' devices]: 4.0 → 0.0; 4.5 → 0.0; 4.7 → 0.0; 4.9 → 0.0; 5.1 → 0.0; 5.3 → 0.0; 5.5 → 0.0; 5.8 → 0.0; 6.2 → 0.0; 6.9 → 0.0
- c6__otcB5_W0__R100, issuer_1_with_observer [share 30%, all records]: 2.0 → 2.0; 2.2 → 1.9; 2.4 → 1.5; 2.6 → 1.7; 2.7 → 1.8; 2.9 → 1.9; 3.1 → 1.8; 3.3 → 2.2; 3.6 → 2.7; 4.3 → 2.9
- c6__otcB5_W0__R100, issuer_1_with_observer [share 30%, its own devices]: 3.1 → 3.5; 3.8 → 5.1; 4.2 → 4.9; 4.7 → 5.8; 5.1 → 5.4; 5.6 → 6.4; 6.1 → 5.6; 6.6 → 7.5; 7.5 → 8.1; 9.9 → 9.7
- c6__otcB5_W0__R100, issuer_1_with_observer [share 30%, other issuers' devices]: 1.9 → 1.5; 2.2 → 0.7; 2.4 → 0.1; 2.6 → 0.1; 2.7 → 0.1; 2.9 → 0.1; 3.1 → 0.0; 3.3 → 0.0; 3.6 → 0.0; 4.3 → 0.0
- c6__otcB5_W0__R100, issuer_1_with_first_relay [share 30%, all records]: 2.0 → 2.1; 2.2 → 1.9; 2.4 → 1.6; 2.6 → 1.8; 2.7 → 1.6; 2.9 → 2.0; 3.1 → 1.9; 3.3 → 2.2; 3.6 → 2.6; 4.3 → 3.0
- c6__otcB5_W0__R100, issuer_1_with_first_relay [share 30%, its own devices]: 3.1 → 3.9; 3.8 → 5.3; 4.2 → 4.8; 4.7 → 6.1; 5.1 → 4.9; 5.6 → 6.3; 6.1 → 6.2; 6.6 → 7.3; 7.5 → 8.2; 10.0 → 9.6
- c6__otcB5_W0__R100, issuer_1_with_first_relay [share 30%, other issuers' devices]: 2.0 → 1.4; 2.2 → 0.7; 2.4 → 0.1; 2.6 → 0.1; 2.7 → 0.0; 2.9 → 0.1; 3.1 → 0.0; 3.3 → 0.0; 3.6 → 0.0; 4.3 → 0.0
- c6__otcB5_W0__R100, issuer_1_with_destination: 6.4 → 3.5; 7.3 → 4.9; 7.9 → 5.2; 8.5 → 5.4; 9.1 → 6.9; 9.6 → 6.1; 10.2 → 6.5; 11.0 → 7.9; 12.1 → 8.2; 14.7 → 10.9
- c6__otcB5_W0__R100, issuer_2 [share 20%, all records]: 5.4 → 1.1; 6.3 → 1.4; 6.7 → 1.3; 7.1 → 1.5; 7.5 → 1.5; 7.8 → 1.5; 8.2 → 1.7; 8.7 → 1.7; 9.3 → 1.6; 10.9 → 1.5
- c6__otcB5_W0__R100, issuer_2 [share 20%, its own devices]: 5.3 → 4.9; 6.2 → 6.0; 6.6 → 6.1; 7.0 → 7.4; 7.3 → 7.2; 7.7 → 8.1; 8.1 → 8.2; 8.5 → 8.6; 9.1 → 10.5; 10.6 → 9.1
- c6__otcB5_W0__R100, issuer_2 [share 20%, other issuers' devices]: 5.4 → 0.0; 6.3 → 0.0; 6.8 → 0.0; 7.2 → 0.0; 7.5 → 0.0; 7.9 → 0.0; 8.3 → 0.0; 8.7 → 0.0; 9.4 → 0.0; 11.0 → 0.0
- c6__otcB5_W0__R100, issuer_2_with_observer [share 20%, all records]: 2.7 → 2.5; 3.2 → 2.3; 3.6 → 2.1; 4.0 → 2.1; 4.4 → 2.0; 5.0 → 2.0; 5.5 → 1.5; 6.1 → 1.9; 7.0 → 2.4; 9.4 → 2.5
- c6__otcB5_W0__R100, issuer_2_with_observer [share 20%, its own devices]: 2.8 → 3.9; 3.3 → 7.3; 3.7 → 6.7; 4.1 → 9.4; 4.6 → 8.4; 5.1 → 9.7; 5.7 → 7.9; 6.3 → 9.6; 7.2 → 10.9; 9.6 → 11.6
- c6__otcB5_W0__R100, issuer_2_with_observer [share 20%, other issuers' devices]: 1.8 → 2.3; 2.0 → 1.2; 2.2 → 1.2; 2.3 → 0.5; 2.5 → 0.5; 2.7 → 0.2; 2.9 → 0.0; 3.1 → 0.0; 3.4 → 0.0; 4.1 → 0.0
- c6__otcB5_W0__R100, issuer_2_with_first_relay [share 20%, all records]: 2.7 → 2.5; 3.2 → 2.3; 3.6 → 2.1; 4.0 → 2.2; 4.5 → 2.0; 5.0 → 1.8; 5.5 → 1.7; 6.1 → 1.8; 7.0 → 2.3; 9.4 → 2.6
- c6__otcB5_W0__R100, issuer_2_with_first_relay [share 20%, its own devices]: 2.8 → 4.4; 3.3 → 7.5; 3.7 → 6.6; 4.2 → 8.8; 4.6 → 9.4; 5.1 → 9.1; 5.7 → 8.0; 6.3 → 9.3; 7.2 → 10.9; 9.6 → 11.9
- c6__otcB5_W0__R100, issuer_2_with_first_relay [share 20%, other issuers' devices]: 1.8 → 2.1; 2.0 → 1.4; 2.2 → 1.1; 2.3 → 0.6; 2.5 → 0.5; 2.7 → 0.2; 2.9 → 0.0; 3.1 → 0.0; 3.4 → 0.0; 4.1 → 0.0
- c6__otcB5_W0__R100, issuer_2_with_destination: 8.5 → 7.1; 10.0 → 8.5; 11.0 → 7.4; 11.9 → 8.8; 12.7 → 9.6; 13.6 → 9.1; 14.6 → 10.7; 15.9 → 10.9; 17.7 → 12.6; 21.9 → 13.8
- c6__otcB100_W0__R1, K records, K = 1: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 5.0; 5.1 → 4.6; 5.3 → 4.4; 5.6 → 5.5; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB100_W0__R1, K records, K = 2: 7.5 → 6.5; 8.8 → 6.9; 9.6 → 5.8; 10.4 → 6.2; 11.2 → 7.0; 12.0 → 7.8; 13.0 → 7.6; 14.3 → 6.8; 16.2 → 9.0; 21.1 → 9.8
- c6__otcB100_W0__R1, K records, K = 3: 11.4 → 9.3; 13.9 → 11.2; 15.6 → 11.8; 17.3 → 10.3; 19.0 → 9.9; 20.9 → 11.2; 23.0 → 13.0; 25.9 → 11.1; 30.0 → 12.1; 40.8 → 13.2
- c6__otcB100_W0__R1, K records, K = 5: 20.7 → 20.8; 26.1 → 21.5; 29.8 → 22.3; 33.4 → 25.3; 37.5 → 30.8; 41.4 → 34.1; 46.2 → 33.6; 52.2 → 34.6; 60.4 → 35.3; 75.6 → 36.3
- c6__otcB100_W0__R1, K records, K = 10: 46.9 → 46.0; 60.5 → 56.1; 71.6 → 69.7; 82.2 → 80.2; 88.8 → 86.3; 93.6 → 86.8; 96.6 → 93.4; 98.5 → 97.5; 99.5 → 98.5; 99.9 → 98.5
- c6__otcB100_W0__R1, K records, K = 20: 97.9 → 96.9; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB100_W0__R100, K records, K = 1: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.1; 3.1 → 3.5; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB100_W0__R100, K records, K = 2: 4.7 → 4.0; 5.4 → 4.9; 5.9 → 4.5; 6.4 → 4.1; 6.9 → 4.0; 7.4 → 4.1; 7.9 → 4.4; 8.7 → 4.2; 9.8 → 4.5; 12.6 → 5.2
- c6__otcB100_W0__R100, K records, K = 3: 7.8 → 6.4; 9.4 → 6.8; 10.6 → 6.8; 11.6 → 7.9; 12.7 → 6.7; 13.8 → 7.1; 15.3 → 7.9; 17.0 → 6.9; 19.8 → 6.7; 26.9 → 7.0
- c6__otcB100_W0__R100, K records, K = 5: 15.1 → 16.6; 19.1 → 16.3; 22.0 → 16.5; 24.6 → 21.1; 27.3 → 21.5; 30.6 → 21.1; 34.4 → 24.0; 39.1 → 22.4; 45.8 → 23.8; 60.3 → 27.0
- c6__otcB1_W0__R1, K records, K = 1: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 5.0; 5.1 → 4.6; 5.3 → 4.4; 5.6 → 5.5; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB1_W0__R1, K records, K = 2: 7.5 → 6.5; 8.8 → 6.9; 9.6 → 5.8; 10.4 → 6.2; 11.2 → 7.0; 12.0 → 7.8; 13.0 → 7.6; 14.3 → 6.8; 16.2 → 9.0; 21.1 → 9.8
- c6__otcB1_W0__R1, K records, K = 3: 11.4 → 9.3; 13.9 → 11.2; 15.6 → 11.8; 17.3 → 10.3; 19.0 → 9.9; 20.9 → 11.2; 23.0 → 13.0; 25.9 → 11.1; 30.0 → 12.1; 40.8 → 13.2
- c6__otcB1_W0__R1, K records, K = 5: 20.7 → 20.8; 26.1 → 21.5; 29.8 → 22.3; 33.4 → 25.3; 37.5 → 30.8; 41.4 → 34.1; 46.2 → 33.6; 52.2 → 34.6; 60.4 → 35.3; 75.6 → 36.3
- c6__otcB1_W0__R1, K records, K = 10: 46.9 → 46.0; 60.5 → 56.1; 71.6 → 69.7; 82.2 → 80.2; 88.8 → 86.3; 93.6 → 86.8; 96.6 → 93.4; 98.5 → 97.5; 99.5 → 98.5; 99.9 → 98.5
- c6__otcB1_W0__R1, K records, K = 20: 97.9 → 96.9; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB1_W0__R100, K records, K = 1: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.1; 3.1 → 3.5; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB1_W0__R100, K records, K = 2: 4.7 → 4.0; 5.4 → 4.9; 5.9 → 4.5; 6.4 → 4.1; 6.9 → 4.0; 7.4 → 4.1; 7.9 → 4.4; 8.7 → 4.2; 9.8 → 4.5; 12.6 → 5.2
- c6__otcB1_W0__R100, K records, K = 3: 7.8 → 6.4; 9.4 → 6.8; 10.6 → 6.8; 11.6 → 7.9; 12.7 → 6.7; 13.8 → 7.1; 15.3 → 7.9; 17.0 → 6.9; 19.8 → 6.7; 26.9 → 7.0
- c6__otcB1_W0__R100, K records, K = 5: 15.1 → 16.6; 19.1 → 16.3; 22.0 → 16.5; 24.6 → 21.1; 27.3 → 21.5; 30.6 → 21.1; 34.4 → 24.0; 39.1 → 22.4; 45.8 → 23.8; 60.3 → 27.0
- c6__otcB20_W0__R1, K records, K = 1: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 5.0; 5.1 → 4.6; 5.3 → 4.4; 5.6 → 5.5; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB20_W0__R1, K records, K = 2: 7.5 → 6.5; 8.8 → 6.9; 9.6 → 5.8; 10.4 → 6.2; 11.2 → 7.0; 12.0 → 7.8; 13.0 → 7.6; 14.3 → 6.8; 16.2 → 9.0; 21.1 → 9.8
- c6__otcB20_W0__R1, K records, K = 3: 11.4 → 9.3; 13.9 → 11.2; 15.6 → 11.8; 17.3 → 10.3; 19.0 → 9.9; 20.9 → 11.2; 23.0 → 13.0; 25.9 → 11.1; 30.0 → 12.1; 40.8 → 13.2
- c6__otcB20_W0__R1, K records, K = 5: 20.7 → 20.8; 26.1 → 21.5; 29.8 → 22.3; 33.4 → 25.3; 37.5 → 30.8; 41.4 → 34.1; 46.2 → 33.6; 52.2 → 34.6; 60.4 → 35.3; 75.6 → 36.3
- c6__otcB20_W0__R1, K records, K = 10: 46.9 → 46.0; 60.5 → 56.1; 71.6 → 69.7; 82.2 → 80.2; 88.8 → 86.3; 93.6 → 86.8; 96.6 → 93.4; 98.5 → 97.5; 99.5 → 98.5; 99.9 → 98.5
- c6__otcB20_W0__R1, K records, K = 20: 97.9 → 96.9; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB20_W0__R100, K records, K = 1: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.1; 3.1 → 3.5; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB20_W0__R100, K records, K = 2: 4.7 → 4.0; 5.4 → 4.9; 5.9 → 4.5; 6.4 → 4.1; 6.9 → 4.0; 7.4 → 4.1; 7.9 → 4.4; 8.7 → 4.2; 9.8 → 4.5; 12.6 → 5.2
- c6__otcB20_W0__R100, K records, K = 3: 7.8 → 6.4; 9.4 → 6.8; 10.6 → 6.8; 11.6 → 7.9; 12.7 → 6.7; 13.8 → 7.1; 15.3 → 7.9; 17.0 → 6.9; 19.8 → 6.7; 26.9 → 7.0
- c6__otcB20_W0__R100, K records, K = 5: 15.1 → 16.6; 19.1 → 16.3; 22.0 → 16.5; 24.6 → 21.1; 27.3 → 21.5; 30.6 → 21.1; 34.4 → 24.0; 39.1 → 22.4; 45.8 → 23.8; 60.3 → 27.0
- c6__otcB5_W0__R1, K records, K = 1: 4.0 → 4.3; 4.4 → 4.8; 4.6 → 4.3; 4.9 → 5.0; 5.1 → 4.6; 5.3 → 4.4; 5.6 → 5.5; 6.0 → 5.9; 6.4 → 5.9; 7.6 → 7.9
- c6__otcB5_W0__R1, K records, K = 2: 7.5 → 6.5; 8.8 → 6.9; 9.6 → 5.8; 10.4 → 6.2; 11.2 → 7.0; 12.0 → 7.8; 13.0 → 7.6; 14.3 → 6.8; 16.2 → 9.0; 21.1 → 9.8
- c6__otcB5_W0__R1, K records, K = 3: 11.4 → 9.3; 13.9 → 11.2; 15.6 → 11.8; 17.3 → 10.3; 19.0 → 9.9; 20.9 → 11.2; 23.0 → 13.0; 25.9 → 11.1; 30.0 → 12.1; 40.8 → 13.2
- c6__otcB5_W0__R1, K records, K = 5: 20.7 → 20.8; 26.1 → 21.5; 29.8 → 22.3; 33.4 → 25.3; 37.5 → 30.8; 41.4 → 34.1; 46.2 → 33.6; 52.2 → 34.6; 60.4 → 35.3; 75.6 → 36.3
- c6__otcB5_W0__R1, K records, K = 10: 46.9 → 46.0; 60.5 → 56.1; 71.6 → 69.7; 82.2 → 80.2; 88.8 → 86.3; 93.6 → 86.8; 96.6 → 93.4; 98.5 → 97.5; 99.5 → 98.5; 99.9 → 98.5
- c6__otcB5_W0__R1, K records, K = 20: 97.9 → 96.9; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c6__otcB5_W0__R100, K records, K = 1: 2.3 → 2.5; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 3.3; 2.8 → 3.0; 3.0 → 3.1; 3.1 → 3.5; 3.3 → 3.2; 3.5 → 3.8; 4.0 → 4.2
- c6__otcB5_W0__R100, K records, K = 2: 4.7 → 4.0; 5.4 → 4.9; 5.9 → 4.5; 6.4 → 4.1; 6.9 → 4.0; 7.4 → 4.1; 7.9 → 4.4; 8.7 → 4.2; 9.8 → 4.5; 12.6 → 5.2
- c6__otcB5_W0__R100, K records, K = 3: 7.8 → 6.4; 9.4 → 6.8; 10.6 → 6.8; 11.6 → 7.9; 12.7 → 6.7; 13.8 → 7.1; 15.3 → 7.9; 17.0 → 6.9; 19.8 → 6.7; 26.9 → 7.0
- c6__otcB5_W0__R100, K records, K = 5: 15.1 → 16.6; 19.1 → 16.3; 22.0 → 16.5; 24.6 → 21.1; 27.3 → 21.5; 30.6 → 21.1; 34.4 → 24.0; 39.1 → 22.4; 45.8 → 23.8; 60.3 → 27.0
- c6_dest__cp_delay1800__R1, observer [all records]: 2.5 → 3.0; 2.7 → 3.8; 2.8 → 3.7; 3.0 → 4.5; 3.2 → 4.8; 3.5 → 4.7; 3.8 → 4.7; 4.1 → 4.0; 4.5 → 4.9; 5.3 → 5.0
- c6_dest__cp_delay1800__R1, observer [records the node delayed]: 1.3 → 1.7; 1.3 → 2.1; 1.3 → 0.8; 1.3 → 0.8; 1.4 → 0.4; 1.4 → 1.7; 1.4 → 0.8; 1.4 → 0.4; 1.4 → 1.2; 1.5 → 1.2
- c6_dest__cp_delay1800__R1, observer [other records]: 3.2 → 3.0; 3.5 → 3.9; 3.7 → 3.7; 3.9 → 5.2; 4.0 → 4.3; 4.2 → 3.7; 4.4 → 5.2; 4.6 → 5.0; 5.0 → 5.7; 5.7 → 7.5
- c6_dest__cp_delay1800__R1, delaying_destination: 3.5 → 3.7; 4.0 → 4.6; 4.4 → 5.8; 4.8 → 6.6; 5.3 → 5.4; 5.9 → 5.8; 6.5 → 6.7; 7.3 → 4.2; 8.4 → 7.5; 11.0 → 3.8
- c6_dest__cp_delay1800__R100, observer [all records]: 1.3 → 1.9; 1.4 → 1.9; 1.4 → 2.0; 1.4 → 2.2; 1.5 → 2.2; 1.5 → 2.3; 1.6 → 2.4; 1.6 → 2.5; 1.7 → 2.7; 1.8 → 3.0
- c6_dest__cp_delay1800__R100, observer [records the node delayed]: 0.6 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5; 0.7 → 0.5
- c6_dest__cp_delay1800__R100, observer [other records]: 1.8 → 2.0; 2.0 → 2.2; 2.1 → 2.2; 2.1 → 2.4; 2.2 → 2.5; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.7 → 3.0; 3.1 → 3.4
- c6_dest__cp_delay1800__R100, delaying_destination: 1.9 → 1.9; 2.1 → 2.3; 2.2 → 2.2; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.6; 2.6 → 3.2; 2.8 → 3.0; 3.0 → 3.3; 3.5 → 4.2
- c6_dest__cp_delay600__R1, observer [all records]: 3.2 → 3.0; 3.5 → 3.6; 3.7 → 3.4; 3.9 → 4.9; 4.0 → 4.1; 4.2 → 3.6; 4.4 → 5.2; 4.6 → 4.7; 5.0 → 5.3; 5.7 → 7.1
- c6_dest__cp_delay600__R1, observer [records the node delayed]: 1.9 → 2.1; 2.0 → 2.1; 2.0 → 1.7; 2.1 → 2.5; 2.1 → 1.7; 2.2 → 2.5; 2.2 → 1.7; 2.3 → 5.0; 2.3 → 2.5; 2.5 → 4.2
- c6_dest__cp_delay600__R1, observer [other records]: 3.2 → 3.0; 3.5 → 3.9; 3.7 → 3.7; 3.9 → 5.2; 4.0 → 4.3; 4.2 → 3.7; 4.4 → 5.2; 4.6 → 5.0; 5.0 → 5.7; 5.7 → 7.5
- c6_dest__cp_delay600__R1, delaying_destination: 3.5 → 5.0; 4.0 → 4.1; 4.4 → 5.4; 4.8 → 7.1; 5.3 → 5.0; 5.9 → 5.4; 6.6 → 6.7; 7.3 → 4.6; 8.4 → 7.5; 11.0 → 4.6
- c6_dest__cp_delay600__R100, observer [all records]: 1.8 → 1.9; 2.0 → 2.1; 2.1 → 2.1; 2.1 → 2.2; 2.2 → 2.3; 2.3 → 2.4; 2.4 → 2.5; 2.5 → 2.6; 2.7 → 2.8; 3.1 → 3.2
- c6_dest__cp_delay600__R100, observer [records the node delayed]: 1.0 → 1.3; 1.0 → 1.2; 1.1 → 1.3; 1.1 → 1.3; 1.1 → 1.2; 1.1 → 1.5; 1.1 → 1.4; 1.2 → 1.3; 1.2 → 1.6; 1.3 → 1.7
- c6_dest__cp_delay600__R100, observer [other records]: 1.8 → 2.0; 2.0 → 2.2; 2.1 → 2.2; 2.1 → 2.4; 2.2 → 2.5; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.7 → 3.0; 3.1 → 3.4
- c6_dest__cp_delay600__R100, delaying_destination: 1.9 → 2.0; 2.1 → 2.3; 2.2 → 2.2; 2.3 → 2.5; 2.4 → 2.7; 2.5 → 2.6; 2.6 → 3.1; 2.8 → 3.1; 3.0 → 3.4; 3.5 → 4.2
- c6_dest__cp_drop_m1800__R1, observer [all records]: 3.1 → 2.8; 3.3 → 3.9; 3.5 → 3.4; 3.7 → 3.7; 3.8 → 3.7; 4.0 → 4.4; 4.1 → 3.6; 4.4 → 5.4; 4.7 → 6.0; 5.4 → 7.4
- c6_dest__cp_drop_m1800__R1, observer [other records]: 3.1 → 2.8; 3.3 → 3.9; 3.5 → 3.4; 3.7 → 3.7; 3.8 → 3.7; 4.0 → 4.4; 4.1 → 3.6; 4.4 → 5.4; 4.7 → 6.0; 5.4 → 7.4
- c6_dest__cp_drop_m1800__R1, drop_link: 5.4 → 6.8; 6.2 → 6.4; 6.7 → 7.2; 7.1 → 8.5; 7.6 → 5.1; 8.1 → 7.3; 8.7 → 11.5; 9.5 → 7.7; 10.6 → 15.8; 13.5 → 15.4
- c6_dest__cp_drop_m1800__R100, observer [all records]: 1.7 → 1.8; 1.9 → 2.0; 1.9 → 2.2; 2.0 → 2.2; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.8 → 3.1
- c6_dest__cp_drop_m1800__R100, observer [other records]: 1.7 → 1.8; 1.9 → 2.0; 1.9 → 2.2; 2.0 → 2.2; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.8 → 3.1
- c6_dest__cp_drop_m1800__R100, drop_link: 3.3 → 3.6; 3.7 → 3.9; 4.0 → 4.2; 4.3 → 4.7; 4.5 → 5.2; 4.8 → 5.6; 5.1 → 5.8; 5.5 → 6.2; 6.2 → 6.8; 7.8 → 8.5
- c6_dest__cp_drop_m21600__R1, observer [all records]: 3.1 → 4.3; 3.3 → 4.2; 3.5 → 3.9; 3.7 → 2.9; 3.8 → 3.8; 4.0 → 4.5; 4.2 → 4.3; 4.4 → 4.7; 4.7 → 6.7; 5.4 → 6.6
- c6_dest__cp_drop_m21600__R1, observer [other records]: 3.1 → 4.3; 3.3 → 4.2; 3.5 → 3.9; 3.7 → 2.9; 3.8 → 3.8; 4.0 → 4.5; 4.2 → 4.3; 4.4 → 4.7; 4.7 → 6.7; 5.4 → 6.6
- c6_dest__cp_drop_m21600__R1, drop_link: 5.3 → 2.7; 6.1 → 5.0; 6.6 → 8.1; 7.1 → 12.6; 7.6 → 9.9; 8.1 → 11.3; 8.7 → 7.2; 9.4 → 9.5; 10.5 → 13.5; 13.4 → 15.8
- c6_dest__cp_drop_m21600__R100, observer [all records]: 1.7 → 1.9; 1.9 → 2.1; 2.0 → 2.1; 2.0 → 2.3; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.7; 2.9 → 3.1
- c6_dest__cp_drop_m21600__R100, observer [other records]: 1.7 → 1.9; 1.9 → 2.1; 2.0 → 2.1; 2.0 → 2.3; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.7; 2.9 → 3.1
- c6_dest__cp_drop_m21600__R100, drop_link: 3.3 → 4.0; 3.7 → 4.3; 4.0 → 4.6; 4.2 → 5.1; 4.5 → 5.2; 4.8 → 5.5; 5.1 → 6.0; 5.5 → 6.6; 6.1 → 7.5; 7.7 → 9.4
- c6_dest__cp_drop_m3600__R1, observer [all records]: 3.1 → 2.7; 3.3 → 2.6; 3.5 → 3.8; 3.7 → 3.9; 3.8 → 4.5; 4.0 → 4.6; 4.1 → 4.2; 4.4 → 5.4; 4.7 → 4.7; 5.4 → 5.8
- c6_dest__cp_drop_m3600__R1, observer [other records]: 3.1 → 2.7; 3.3 → 2.6; 3.5 → 3.8; 3.7 → 3.9; 3.8 → 4.5; 4.0 → 4.6; 4.1 → 4.2; 4.4 → 5.4; 4.7 → 4.7; 5.4 → 5.8
- c6_dest__cp_drop_m3600__R1, drop_link: 5.7 → 8.0; 6.9 → 5.9; 7.8 → 7.6; 8.7 → 11.3; 9.8 → 11.0; 11.0 → 10.1; 12.6 → 8.0; 14.7 → 10.5; 17.6 → 10.5; 26.0 → 14.8
- c6_dest__cp_drop_m3600__R100, observer [all records]: 1.7 → 1.8; 1.9 → 2.0; 1.9 → 2.1; 2.0 → 2.3; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.9 → 3.1
- c6_dest__cp_drop_m3600__R100, observer [other records]: 1.7 → 1.8; 1.9 → 2.0; 1.9 → 2.1; 2.0 → 2.3; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.9 → 3.1
- c6_dest__cp_drop_m3600__R100, drop_link: 3.2 → 3.6; 3.7 → 4.2; 4.0 → 4.4; 4.2 → 4.7; 4.5 → 5.1; 4.8 → 5.7; 5.1 → 6.0; 5.5 → 6.2; 6.1 → 6.8; 7.7 → 8.7
- c6_dest__cp_drop_m7200__R1, observer [all records]: 3.1 → 3.4; 3.3 → 3.8; 3.5 → 3.1; 3.7 → 3.6; 3.8 → 3.5; 4.0 → 4.7; 4.1 → 4.2; 4.4 → 4.6; 4.7 → 4.8; 5.4 → 6.1
- c6_dest__cp_drop_m7200__R1, observer [other records]: 3.1 → 3.4; 3.3 → 3.8; 3.5 → 3.1; 3.7 → 3.6; 3.8 → 3.5; 4.0 → 4.7; 4.1 → 4.2; 4.4 → 4.6; 4.7 → 4.8; 5.4 → 6.1
- c6_dest__cp_drop_m7200__R1, drop_link: 5.7 → 7.9; 6.8 → 9.3; 7.7 → 8.8; 8.6 → 8.8; 9.6 → 9.7; 10.9 → 12.8; 12.4 → 8.8; 14.4 → 8.0; 17.3 → 9.3; 24.9 → 13.7
- c6_dest__cp_drop_m7200__R100, observer [all records]: 1.7 → 1.9; 1.9 → 2.0; 1.9 → 2.1; 2.0 → 2.1; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.7; 2.9 → 3.2
- c6_dest__cp_drop_m7200__R100, observer [other records]: 1.7 → 1.9; 1.9 → 2.0; 1.9 → 2.1; 2.0 → 2.1; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.7; 2.9 → 3.2
- c6_dest__cp_drop_m7200__R100, drop_link: 3.2 → 3.8; 3.7 → 4.1; 4.0 → 4.6; 4.2 → 4.8; 4.5 → 5.2; 4.8 → 5.6; 5.1 → 6.0; 5.5 → 6.3; 6.1 → 6.9; 7.7 → 9.0
- c6_dest__otcL_delay1800__R1, observer [all records]: 4.0 → 4.2; 4.4 → 4.3; 4.7 → 4.3; 4.9 → 5.3; 5.1 → 4.8; 5.3 → 5.2; 5.6 → 5.8; 6.0 → 4.7; 6.5 → 6.6; 7.6 → 7.5
- c6_dest__otcL_delay1800__R1, observer [records the node delayed]: 1.6 → 0.0; 1.6 → 0.0; 1.7 → 0.0; 1.7 → 0.0; 1.7 → 0.0; 1.8 → 0.0; 1.8 → 0.9; 1.8 → 0.0; 1.9 → 0.9; 2.0 → 0.9
- c6_dest__otcL_delay1800__R1, observer [other records]: 4.0 → 4.4; 4.4 → 4.5; 4.6 → 4.6; 4.9 → 5.6; 5.1 → 5.1; 5.3 → 5.4; 5.6 → 6.1; 6.0 → 4.9; 6.5 → 7.0; 7.6 → 7.9
- c6_dest__otcL_delay1800__R1, delaying_destination: 3.2 → 5.6; 3.6 → 3.7; 3.8 → 4.6; 4.1 → 3.7; 4.4 → 2.8; 4.7 → 4.6; 5.1 → 10.2; 5.6 → 3.7; 6.2 → 3.7; 7.5 → 4.7
- c6_dest__otcL_delay1800__R100, observer [all records]: 2.3 → 2.2; 2.5 → 2.4; 2.6 → 2.5; 2.7 → 2.6; 2.9 → 2.7; 3.0 → 2.9; 3.1 → 2.9; 3.3 → 3.1; 3.5 → 3.3; 4.1 → 3.8
- c6_dest__otcL_delay1800__R100, observer [records the node delayed]: 0.8 → 0.5; 0.8 → 0.5; 0.9 → 0.5; 0.9 → 0.5; 0.9 → 0.5; 0.9 → 0.5; 0.9 → 0.4; 0.9 → 0.5; 0.9 → 0.5; 1.0 → 0.5
- c6_dest__otcL_delay1800__R100, observer [other records]: 2.3 → 2.3; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 2.7; 2.9 → 2.9; 3.0 → 3.0; 3.1 → 3.0; 3.3 → 3.2; 3.5 → 3.5; 4.1 → 4.0
- c6_dest__otcL_delay1800__R100, delaying_destination: 2.4 → 2.0; 2.7 → 2.5; 2.8 → 2.5; 3.0 → 2.7; 3.1 → 2.8; 3.2 → 2.7; 3.4 → 3.0; 3.6 → 3.2; 3.8 → 3.5; 4.5 → 4.2
- c6_dest__otcL_delay600__R1, observer [all records]: 4.0 → 4.1; 4.4 → 4.3; 4.6 → 4.4; 4.9 → 5.3; 5.1 → 5.0; 5.3 → 5.4; 5.6 → 5.7; 6.0 → 4.9; 6.5 → 6.6; 7.6 → 7.7
- c6_dest__otcL_delay600__R1, observer [records the node delayed]: 1.6 → 1.9; 1.6 → 0.0; 1.7 → 0.0; 1.7 → 0.0; 1.7 → 0.9; 1.8 → 2.8; 1.8 → 0.9; 1.8 → 2.8; 1.9 → 2.8; 2.0 → 1.9
- c6_dest__otcL_delay600__R1, observer [other records]: 4.0 → 4.4; 4.4 → 4.5; 4.6 → 4.6; 4.9 → 5.6; 5.1 → 5.1; 5.3 → 5.4; 5.6 → 6.1; 6.0 → 4.9; 6.5 → 7.0; 7.6 → 7.9
- c6_dest__otcL_delay600__R1, delaying_destination: 3.2 → 5.6; 3.6 → 3.7; 3.8 → 4.6; 4.1 → 3.7; 4.4 → 2.8; 4.7 → 4.6; 5.1 → 10.2; 5.6 → 3.7; 6.2 → 3.7; 7.5 → 4.7
- c6_dest__otcL_delay600__R100, observer [all records]: 2.3 → 2.2; 2.5 → 2.4; 2.6 → 2.5; 2.7 → 2.6; 2.9 → 2.8; 3.0 → 2.9; 3.1 → 2.9; 3.3 → 3.1; 3.5 → 3.3; 4.1 → 3.8
- c6_dest__otcL_delay600__R100, observer [records the node delayed]: 0.8 → 0.6; 0.8 → 0.7; 0.9 → 0.7; 0.9 → 0.9; 0.9 → 0.7; 0.9 → 0.6; 0.9 → 0.9; 0.9 → 0.8; 0.9 → 0.7; 1.0 → 0.8
- c6_dest__otcL_delay600__R100, observer [other records]: 2.3 → 2.3; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 2.7; 2.9 → 2.9; 3.0 → 3.0; 3.1 → 3.0; 3.3 → 3.2; 3.5 → 3.5; 4.1 → 4.0
- c6_dest__otcL_delay600__R100, delaying_destination: 2.4 → 2.0; 2.7 → 2.5; 2.8 → 2.5; 3.0 → 2.7; 3.1 → 2.8; 3.2 → 2.7; 3.4 → 3.0; 3.6 → 3.2; 3.8 → 3.5; 4.5 → 4.2
- c6_dest__otcL_drop_m1800__R1, observer [all records]: 3.9 → 4.6; 4.3 → 4.4; 4.5 → 4.5; 4.8 → 5.5; 5.0 → 4.1; 5.2 → 5.7; 5.5 → 4.9; 5.8 → 5.3; 6.3 → 7.0; 7.4 → 7.3
- c6_dest__otcL_drop_m1800__R1, observer [other records]: 3.9 → 4.6; 4.3 → 4.4; 4.5 → 4.5; 4.8 → 5.5; 5.0 → 4.1; 5.2 → 5.7; 5.5 → 4.9; 5.8 → 5.3; 6.3 → 7.0; 7.4 → 7.3
- c6_dest__otcL_drop_m1800__R1, drop_link: 7.9 → 5.7; 9.2 → 12.4; 10.1 → 9.5; 10.9 → 6.7; 11.7 → 14.4; 12.5 → 7.7; 13.4 → 17.3; 14.8 → 9.6; 16.8 → 17.3; 21.7 → 21.2
- c6_dest__otcL_drop_m1800__R100, observer [all records]: 2.2 → 2.2; 2.4 → 2.5; 2.5 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.8; 3.0 → 2.9; 3.2 → 3.1; 3.4 → 3.3; 3.9 → 3.9
- c6_dest__otcL_drop_m1800__R100, observer [other records]: 2.2 → 2.2; 2.4 → 2.5; 2.5 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.8; 3.0 → 2.9; 3.2 → 3.1; 3.4 → 3.3; 3.9 → 3.9
- c6_dest__otcL_drop_m1800__R100, drop_link: 5.0 → 5.0; 5.7 → 5.7; 6.3 → 6.4; 6.7 → 6.6; 7.2 → 6.9; 7.7 → 7.4; 8.3 → 7.8; 9.1 → 9.0; 10.2 → 10.0; 13.2 → 13.0
- c6_dest__otcL_drop_m21600__R1, observer [all records]: 3.9 → 4.4; 4.3 → 3.9; 4.6 → 4.2; 4.8 → 4.3; 5.0 → 5.0; 5.2 → 5.2; 5.5 → 5.4; 5.8 → 6.9; 6.3 → 6.2; 7.4 → 7.4
- c6_dest__otcL_drop_m21600__R1, observer [other records]: 3.9 → 4.4; 4.3 → 3.9; 4.6 → 4.2; 4.8 → 4.3; 5.0 → 5.0; 5.2 → 5.2; 5.5 → 5.4; 5.8 → 6.9; 6.3 → 6.2; 7.4 → 7.4
- c6_dest__otcL_drop_m21600__R1, drop_link: 8.1 → 6.1; 9.5 → 11.1; 10.3 → 8.1; 11.0 → 10.1; 11.8 → 4.0; 12.7 → 13.1; 13.7 → 17.2; 15.0 → 17.2; 17.0 → 18.2; 22.9 → 24.5
- c6_dest__otcL_drop_m21600__R100, observer [all records]: 2.2 → 2.2; 2.4 → 2.5; 2.6 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 2.9; 3.2 → 3.2; 3.4 → 3.3; 4.0 → 4.0
- c6_dest__otcL_drop_m21600__R100, observer [other records]: 2.2 → 2.2; 2.4 → 2.5; 2.6 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 2.9; 3.2 → 3.2; 3.4 → 3.3; 4.0 → 4.0
- c6_dest__otcL_drop_m21600__R100, drop_link: 5.0 → 4.6; 5.8 → 5.4; 6.3 → 6.3; 6.7 → 6.2; 7.2 → 7.3; 7.7 → 7.6; 8.3 → 8.1; 9.1 → 9.4; 10.3 → 10.3; 13.2 → 12.9
- c6_dest__otcL_drop_m3600__R1, observer [all records]: 3.9 → 3.7; 4.3 → 4.3; 4.5 → 4.6; 4.8 → 4.5; 5.0 → 5.1; 5.2 → 5.3; 5.5 → 5.0; 5.8 → 6.2; 6.3 → 6.7; 7.4 → 7.5
- c6_dest__otcL_drop_m3600__R1, observer [other records]: 3.9 → 3.7; 4.3 → 4.3; 4.5 → 4.6; 4.8 → 4.5; 5.0 → 5.1; 5.2 → 5.3; 5.5 → 5.0; 5.8 → 6.2; 6.3 → 6.7; 7.4 → 7.5
- c6_dest__otcL_drop_m3600__R1, drop_link: 8.1 → 9.5; 9.3 → 7.6; 10.2 → 7.6; 11.0 → 11.4; 11.9 → 14.3; 12.7 → 16.2; 13.9 → 8.6; 15.3 → 5.7; 17.4 → 15.4; 23.2 → 25.0
- c6_dest__otcL_drop_m3600__R100, observer [all records]: 2.2 → 2.1; 2.4 → 2.4; 2.5 → 2.6; 2.7 → 2.6; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otcL_drop_m3600__R100, observer [other records]: 2.2 → 2.1; 2.4 → 2.4; 2.5 → 2.6; 2.7 → 2.6; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otcL_drop_m3600__R100, drop_link: 5.0 → 5.3; 5.7 → 5.4; 6.3 → 5.9; 6.7 → 6.5; 7.2 → 7.1; 7.7 → 7.5; 8.3 → 8.6; 9.1 → 9.1; 10.2 → 10.0; 13.2 → 12.1
- c6_dest__otcL_drop_m7200__R1, observer [all records]: 3.9 → 3.3; 4.3 → 4.0; 4.5 → 4.4; 4.8 → 5.2; 5.0 → 4.4; 5.2 → 4.1; 5.5 → 4.9; 5.8 → 6.1; 6.3 → 6.8; 7.4 → 6.3
- c6_dest__otcL_drop_m7200__R1, observer [other records]: 3.9 → 3.3; 4.3 → 4.0; 4.5 → 4.4; 4.8 → 5.2; 5.0 → 4.4; 5.2 → 4.1; 5.5 → 4.9; 5.8 → 6.1; 6.3 → 6.8; 7.4 → 6.3
- c6_dest__otcL_drop_m7200__R1, drop_link: 7.9 → 8.8; 9.3 → 9.8; 10.2 → 8.8; 11.1 → 10.8; 11.9 → 12.7; 12.8 → 10.8; 13.8 → 11.9; 15.1 → 15.8; 16.9 → 14.9; 21.9 → 26.7
- c6_dest__otcL_drop_m7200__R100, observer [all records]: 2.2 → 2.3; 2.4 → 2.4; 2.6 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otcL_drop_m7200__R100, observer [other records]: 2.2 → 2.3; 2.4 → 2.4; 2.6 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otcL_drop_m7200__R100, drop_link: 5.0 → 5.2; 5.7 → 5.7; 6.2 → 6.7; 6.7 → 6.5; 7.2 → 7.5; 7.7 → 7.4; 8.3 → 8.0; 9.1 → 9.0; 10.2 → 10.7; 13.2 → 12.9
- c6_dest__otc_delay1800__R1, observer [all records]: 3.9 → 4.2; 4.4 → 4.2; 4.6 → 4.6; 4.9 → 4.8; 5.1 → 5.6; 5.3 → 4.8; 5.6 → 4.5; 6.0 → 5.8; 6.4 → 6.8; 7.6 → 8.6
- c6_dest__otc_delay1800__R1, observer [records the node delayed]: 1.6 → 0.0; 1.6 → 1.9; 1.7 → 1.9; 1.7 → 0.9; 1.7 → 0.0; 1.8 → 0.9; 1.8 → 1.9; 1.8 → 1.9; 1.9 → 1.9; 2.0 → 0.0
- c6_dest__otc_delay1800__R1, observer [other records]: 3.9 → 4.4; 4.4 → 4.4; 4.6 → 4.8; 4.9 → 4.8; 5.1 → 6.0; 5.3 → 5.0; 5.6 → 4.7; 6.0 → 6.1; 6.4 → 6.9; 7.6 → 8.9
- c6_dest__otc_delay1800__R1, delaying_destination: 4.2 → 3.7; 4.7 → 6.5; 4.9 → 6.5; 5.2 → 3.7; 5.4 → 4.7; 5.7 → 4.7; 6.1 → 6.5; 6.4 → 3.7; 6.9 → 8.4; 8.2 → 13.1
- c6_dest__otc_delay1800__R100, observer [all records]: 2.3 → 2.1; 2.5 → 2.4; 2.6 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 3.0 → 2.9; 3.1 → 2.9; 3.3 → 3.1; 3.5 → 3.3; 4.0 → 3.9
- c6_dest__otc_delay1800__R100, observer [records the node delayed]: 0.8 → 0.6; 0.8 → 0.6; 0.8 → 0.6; 0.9 → 0.5; 0.9 → 0.5; 0.9 → 0.4; 0.9 → 0.5; 0.9 → 0.6; 0.9 → 0.5; 1.0 → 0.5
- c6_dest__otc_delay1800__R100, observer [other records]: 2.3 → 2.2; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 2.8; 2.8 → 2.9; 3.0 → 3.0; 3.1 → 3.1; 3.3 → 3.2; 3.5 → 3.5; 4.0 → 4.0
- c6_dest__otc_delay1800__R100, delaying_destination: 2.4 → 2.1; 2.7 → 2.3; 2.8 → 2.6; 2.9 → 2.7; 3.1 → 2.8; 3.2 → 3.0; 3.4 → 3.0; 3.5 → 3.4; 3.8 → 3.4; 4.5 → 4.0
- c6_dest__otc_delay600__R1, observer [all records]: 3.9 → 4.3; 4.4 → 4.2; 4.6 → 4.6; 4.9 → 4.7; 5.1 → 5.9; 5.3 → 5.0; 5.6 → 4.6; 5.9 → 5.7; 6.4 → 6.7; 7.5 → 8.6
- c6_dest__otc_delay600__R1, observer [records the node delayed]: 1.5 → 2.8; 1.6 → 0.9; 1.7 → 1.9; 1.7 → 0.9; 1.7 → 4.7; 1.8 → 0.9; 1.8 → 1.9; 1.8 → 1.9; 1.9 → 1.9; 2.0 → 1.9
- c6_dest__otc_delay600__R1, observer [other records]: 3.9 → 4.4; 4.4 → 4.4; 4.6 → 4.8; 4.9 → 4.8; 5.1 → 6.0; 5.3 → 5.0; 5.6 → 4.7; 6.0 → 6.1; 6.4 → 6.9; 7.6 → 8.9
- c6_dest__otc_delay600__R1, delaying_destination: 4.2 → 3.7; 4.7 → 6.5; 4.9 → 6.5; 5.2 → 3.7; 5.4 → 4.7; 5.7 → 4.7; 6.1 → 6.5; 6.4 → 3.7; 6.9 → 8.4; 8.2 → 13.1
- c6_dest__otc_delay600__R100, observer [all records]: 2.3 → 2.1; 2.5 → 2.4; 2.6 → 2.5; 2.7 → 2.7; 2.8 → 2.8; 3.0 → 2.9; 3.1 → 2.9; 3.3 → 3.1; 3.5 → 3.4; 4.0 → 3.9
- c6_dest__otc_delay600__R100, observer [records the node delayed]: 0.8 → 0.7; 0.8 → 0.8; 0.8 → 0.8; 0.9 → 0.6; 0.9 → 0.9; 0.9 → 0.7; 0.9 → 0.8; 0.9 → 0.8; 0.9 → 0.6; 1.0 → 0.8
- c6_dest__otc_delay600__R100, observer [other records]: 2.3 → 2.2; 2.5 → 2.5; 2.6 → 2.6; 2.7 → 2.8; 2.8 → 2.9; 3.0 → 3.0; 3.1 → 3.1; 3.3 → 3.2; 3.5 → 3.5; 4.0 → 4.0
- c6_dest__otc_delay600__R100, delaying_destination: 2.4 → 2.1; 2.7 → 2.3; 2.8 → 2.6; 2.9 → 2.7; 3.1 → 2.8; 3.2 → 3.0; 3.4 → 3.0; 3.5 → 3.4; 3.8 → 3.4; 4.5 → 4.0
- c6_dest__otc_drop_m1800__R1, observer [all records]: 3.9 → 5.1; 4.3 → 3.9; 4.5 → 4.6; 4.7 → 5.4; 5.0 → 4.9; 5.2 → 5.5; 5.5 → 5.2; 5.8 → 6.8; 6.2 → 6.2; 7.3 → 9.5
- c6_dest__otc_drop_m1800__R1, observer [other records]: 3.9 → 5.1; 4.3 → 3.9; 4.5 → 4.6; 4.7 → 5.4; 5.0 → 4.9; 5.2 → 5.5; 5.5 → 5.2; 5.8 → 6.8; 6.2 → 6.2; 7.3 → 9.5
- c6_dest__otc_drop_m1800__R1, drop_link: 7.8 → 8.5; 9.0 → 12.3; 9.9 → 10.4; 10.8 → 9.5; 11.6 → 10.5; 12.6 → 12.4; 13.6 → 13.3; 15.0 → 12.4; 16.7 → 17.1; 21.5 → 21.9
- c6_dest__otc_drop_m1800__R100, observer [all records]: 2.2 → 2.2; 2.4 → 2.4; 2.5 → 2.6; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 2.9; 3.2 → 3.1; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otc_drop_m1800__R100, observer [other records]: 2.2 → 2.2; 2.4 → 2.4; 2.5 → 2.6; 2.7 → 2.7; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 2.9; 3.2 → 3.1; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otc_drop_m1800__R100, drop_link: 5.0 → 4.7; 5.7 → 6.1; 6.2 → 6.3; 6.7 → 6.6; 7.1 → 6.8; 7.6 → 7.4; 8.2 → 8.3; 9.0 → 8.7; 10.1 → 9.7; 13.1 → 12.9
- c6_dest__otc_drop_m21600__R1, observer [all records]: 3.9 → 4.5; 4.3 → 4.6; 4.5 → 4.0; 4.7 → 4.5; 5.0 → 4.9; 5.2 → 5.2; 5.5 → 4.5; 5.8 → 6.7; 6.3 → 7.2; 7.3 → 8.4
- c6_dest__otc_drop_m21600__R1, observer [other records]: 3.9 → 4.5; 4.3 → 4.6; 4.5 → 4.0; 4.7 → 4.5; 5.0 → 4.9; 5.2 → 5.2; 5.5 → 4.5; 5.8 → 6.7; 6.3 → 7.2; 7.3 → 8.4
- c6_dest__otc_drop_m21600__R1, drop_link: 7.7 → 10.0; 9.0 → 5.0; 9.9 → 10.0; 10.8 → 13.0; 11.8 → 13.0; 12.7 → 17.0; 13.7 → 9.0; 15.1 → 8.1; 17.0 → 24.2; 22.8 → 21.2
- c6_dest__otc_drop_m21600__R100, observer [all records]: 2.2 → 2.2; 2.4 → 2.4; 2.5 → 2.6; 2.7 → 2.6; 2.8 → 2.7; 2.9 → 2.9; 3.0 → 3.1; 3.2 → 3.1; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otc_drop_m21600__R100, observer [other records]: 2.2 → 2.2; 2.4 → 2.4; 2.5 → 2.6; 2.7 → 2.6; 2.8 → 2.7; 2.9 → 2.9; 3.0 → 3.1; 3.2 → 3.1; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otc_drop_m21600__R100, drop_link: 5.0 → 4.7; 5.7 → 5.6; 6.2 → 6.3; 6.7 → 6.3; 7.2 → 6.7; 7.7 → 7.7; 8.3 → 8.2; 9.0 → 8.7; 10.2 → 10.2; 13.2 → 13.6
- c6_dest__otc_drop_m3600__R1, observer [all records]: 3.9 → 5.0; 4.3 → 4.7; 4.5 → 4.9; 4.8 → 4.8; 5.0 → 4.6; 5.2 → 4.0; 5.5 → 5.1; 5.8 → 6.3; 6.3 → 5.9; 7.4 → 8.1
- c6_dest__otc_drop_m3600__R1, observer [other records]: 3.9 → 5.0; 4.3 → 4.7; 4.5 → 4.9; 4.8 → 4.8; 5.0 → 4.6; 5.2 → 4.0; 5.5 → 5.1; 5.8 → 6.3; 6.3 → 5.9; 7.4 → 8.1
- c6_dest__otc_drop_m3600__R1, drop_link: 7.5 → 5.7; 9.1 → 8.6; 10.1 → 13.3; 10.9 → 9.5; 11.7 → 8.6; 12.5 → 10.5; 13.9 → 14.3; 15.3 → 21.9; 17.0 → 14.3; 22.1 → 21.9
- c6_dest__otc_drop_m3600__R100, observer [all records]: 2.2 → 2.2; 2.4 → 2.4; 2.5 → 2.5; 2.7 → 2.6; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otc_drop_m3600__R100, observer [other records]: 2.2 → 2.2; 2.4 → 2.4; 2.5 → 2.5; 2.7 → 2.6; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.9
- c6_dest__otc_drop_m3600__R100, drop_link: 4.9 → 4.5; 5.7 → 6.0; 6.2 → 5.9; 6.7 → 6.7; 7.1 → 6.6; 7.6 → 7.6; 8.2 → 7.9; 9.0 → 8.5; 10.1 → 10.4; 13.0 → 12.4
- c6_dest__otc_drop_m7200__R1, observer [all records]: 3.9 → 3.6; 4.3 → 4.7; 4.5 → 5.2; 4.7 → 3.9; 5.0 → 5.0; 5.2 → 4.7; 5.5 → 4.7; 5.8 → 5.4; 6.3 → 6.6; 7.3 → 7.1
- c6_dest__otc_drop_m7200__R1, observer [other records]: 3.9 → 3.6; 4.3 → 4.7; 4.5 → 5.2; 4.7 → 3.9; 5.0 → 5.0; 5.2 → 4.7; 5.5 → 4.7; 5.8 → 5.4; 6.3 → 6.6; 7.3 → 7.1
- c6_dest__otc_drop_m7200__R1, drop_link: 8.0 → 7.8; 9.3 → 8.7; 10.2 → 8.7; 10.9 → 12.7; 11.8 → 8.8; 12.7 → 9.8; 13.6 → 15.7; 15.0 → 14.7; 16.9 → 17.6; 22.1 → 27.5
- c6_dest__otc_drop_m7200__R100, observer [all records]: 2.2 → 2.3; 2.4 → 2.4; 2.5 → 2.5; 2.7 → 2.6; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.8
- c6_dest__otc_drop_m7200__R100, observer [other records]: 2.2 → 2.3; 2.4 → 2.4; 2.5 → 2.5; 2.7 → 2.6; 2.8 → 2.8; 2.9 → 2.9; 3.0 → 3.0; 3.2 → 3.2; 3.4 → 3.4; 3.9 → 3.8
- c6_dest__otc_drop_m7200__R100, drop_link: 5.0 → 5.2; 5.7 → 6.3; 6.2 → 5.9; 6.7 → 6.3; 7.1 → 7.0; 7.7 → 7.3; 8.3 → 8.2; 9.0 → 9.4; 10.1 → 10.3; 13.1 → 13.2
- c6_issuer__iwh_delay_L1440__R1, iwh_delay_L1440: 1.8 → 2.0; 2.0 → 1.0; 2.1 → 2.0; 2.2 → 4.1; 2.2 → 1.0; 2.3 → 2.1; 2.4 → 2.1; 2.5 → 2.1; 2.6 → 5.2; 2.9 → 3.1
- c6_issuer__iwh_delay_L1440__R100, iwh_delay_L1440: 0.8 → 2.1; 0.9 → 0.0; 0.9 → 1.1; 0.9 → 1.1; 1.0 → 1.1; 1.0 → 2.1; 1.1 → 1.1; 1.2 → 3.2; 1.2 → 2.1; 1.3 → 1.1
- c6_issuer__iwh_delay_L360__R1, iwh_delay_L360: 1.8 → 2.6; 2.0 → 2.6; 2.1 → 5.1; 2.1 → 0.0; 2.2 → 2.6; 2.3 → 1.3; 2.4 → 1.3; 2.5 → 1.3; 2.6 → 1.3; 2.9 → 1.3
- c6_issuer__iwh_delay_L360__R100, iwh_delay_L360: 0.8 → 0.0; 0.8 → 1.3; 0.9 → 0.0; 0.9 → 0.0; 1.0 → 0.0; 1.0 → 0.0; 1.1 → 1.3; 1.2 → 2.6; 1.2 → 1.3; 1.3 → 0.0
- c6_issuer__iwh_delay_L720__R1, iwh_delay_L720: 1.8 → 1.1; 2.0 → 2.2; 2.1 → 5.5; 2.2 → 1.1; 2.2 → 1.1; 2.3 → 4.4; 2.4 → 0.0; 2.5 → 2.2; 2.6 → 3.3; 2.9 → 2.2
- c6_issuer__iwh_delay_L720__R100, iwh_delay_L720: 0.9 → 0.0; 1.1 → 2.2; 1.1 → 0.0; 1.1 → 1.1; 1.1 → 2.3; 1.2 → 0.0; 1.2 → 1.1; 1.2 → 0.0; 1.3 → 0.0; 1.4 → 2.3
- c6_issuer__iwh_none_L1440__R1, iwh_none_L1440: 1.8 → 1.0; 2.0 → 2.0; 2.1 → 3.1; 2.1 → 4.1; 2.2 → 1.0; 2.3 → 2.1; 2.4 → 2.1; 2.5 → 3.1; 2.6 → 3.1; 2.8 → 3.1
- c6_issuer__iwh_none_L1440__R100, iwh_none_L1440: 0.8 → 2.1; 0.8 → 1.1; 0.9 → 0.0; 0.9 → 1.1; 1.0 → 0.0; 1.0 → 1.1; 1.1 → 2.1; 1.1 → 1.1; 1.2 → 3.2; 1.3 → 0.0
- c6_issuer__iwh_none_L360__R1, iwh_none_L360: 1.8 → 1.3; 2.0 → 5.1; 2.1 → 3.8; 2.1 → 1.3; 2.2 → 1.3; 2.3 → 1.3; 2.4 → 1.3; 2.5 → 1.3; 2.6 → 1.3; 2.8 → 1.3
- c6_issuer__iwh_none_L360__R100, iwh_none_L360: 0.8 → 0.0; 0.8 → 1.3; 0.9 → 0.0; 0.9 → 0.0; 1.0 → 0.0; 1.0 → 0.0; 1.1 → 1.3; 1.1 → 2.6; 1.2 → 1.3; 1.3 → 0.0
- c6_issuer__iwh_none_L720__R1, iwh_none_L720: 1.8 → 1.1; 2.0 → 2.2; 2.1 → 5.5; 2.1 → 2.2; 2.2 → 0.0; 2.3 → 3.3; 2.4 → 2.2; 2.5 → 2.2; 2.6 → 2.2; 2.8 → 2.2
- c6_issuer__iwh_none_L720__R100, iwh_none_L720: 1.0 → 0.0; 1.0 → 2.2; 1.1 → 0.0; 1.1 → 2.3; 1.1 → 2.3; 1.2 → 0.0; 1.2 → 0.0; 1.2 → 0.0; 1.3 → 1.1; 1.4 → 0.0
- c6_issuer__iwh_withhold_L1440__R1, iwh_withhold_L1440: 1.8 → 2.0; 2.0 → 1.0; 2.1 → 2.0; 2.2 → 4.1; 2.2 → 1.0; 2.3 → 2.1; 2.4 → 2.1; 2.5 → 2.1; 2.6 → 5.2; 2.9 → 3.1
- c6_issuer__iwh_withhold_L1440__R100, iwh_withhold_L1440: 0.8 → 2.1; 0.9 → 0.0; 0.9 → 1.1; 0.9 → 1.1; 1.0 → 1.1; 1.0 → 2.1; 1.1 → 1.1; 1.2 → 3.2; 1.2 → 2.1; 1.3 → 1.1
- c6_issuer__iwh_withhold_L360__R1, iwh_withhold_L360: 1.8 → 2.6; 2.0 → 2.6; 2.1 → 5.1; 2.1 → 0.0; 2.2 → 2.6; 2.3 → 1.3; 2.4 → 1.3; 2.5 → 1.3; 2.6 → 1.3; 2.9 → 1.3
- c6_issuer__iwh_withhold_L360__R100, iwh_withhold_L360: 0.8 → 0.0; 0.8 → 1.3; 0.9 → 0.0; 0.9 → 0.0; 1.0 → 0.0; 1.0 → 0.0; 1.1 → 1.3; 1.2 → 2.6; 1.2 → 1.3; 1.3 → 0.0
- c6_issuer__iwh_withhold_L720__R1, iwh_withhold_L720: 1.8 → 1.1; 2.0 → 2.2; 2.1 → 5.5; 2.2 → 1.1; 2.2 → 1.1; 2.3 → 4.4; 2.4 → 0.0; 2.5 → 2.2; 2.6 → 3.3; 2.9 → 2.2
- c6_issuer__iwh_withhold_L720__R100, iwh_withhold_L720: 0.9 → 0.0; 1.1 → 2.2; 1.1 → 0.0; 1.1 → 1.1; 1.1 → 2.3; 1.2 → 0.0; 1.2 → 1.1; 1.2 → 0.0; 1.3 → 0.0; 1.4 → 2.3


## Certificates: refills, stock and revocation delay

Stock: the mean number held just before a capture in the window. Revocation delay: how long certificates already issued to a revoked device stay usable, at the device's normal rate of use (capped at the two-week expiry), and for a device that keeps them.

| File | Runs | Refills per run in the window | Stock | Revocation delay at normal use | Worst case |
|---|---|---|---|---|---|
| c6__otcB100_W0__R1 | 100 | 201.9 | 75.5 | 24.5 h | 336 h |
| c6__otcB100_W0__R100 | 100 | 12.2 | 75.7 | 25.3 h | 336 h |
| c6__otcB1_W0__R1 | 100 | 20184.1 | 1.0 | 0.3 h | 336 h |
| c6__otcB1_W0__R100 | 100 | 1233.2 | 1.0 | 0.3 h | 336 h |
| c6__otcB20_W0__R1 | 100 | 1009.2 | 15.5 | 5.0 h | 336 h |
| c6__otcB20_W0__R100 | 100 | 62.0 | 15.5 | 5.2 h | 336 h |
| c6__otcB5_W0__R1 | 100 | 4036.9 | 4.0 | 1.3 h | 336 h |
| c6__otcB5_W0__R100 | 100 | 247.3 | 4.0 | 1.3 h | 336 h |
