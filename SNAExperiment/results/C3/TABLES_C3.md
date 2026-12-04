# Experiment C3

Chance is the expected accuracy of naming, for each decision, one candidate drawn uniformly from those the vantage finds feasible; zero when the truth is not feasible.

| File | Vantage | Runs | Decisions | Device named [95% CI] | Chance | Multiple | Lead over observer | count_p50 | coverage_p50 | AUC | Stable | Bound | Real, decoys in flight |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c3_coalition__all__R1 | validator_with_node [all records] | 100 | 402,940 | 4.94% [4.58%, 5.33%] | 1.19% | ×4.14 | +0.27 | 0 | 0.0000 | 0.559 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | validator_with_node [C] | 100 | 20,147 | 7.51% [6.25%, 8.94%] | 1.19% | ×6.31 | +2.84 | 15 | 0.0007 | 0.639 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | validator_with_node [gatekeeper] | 100 | 60,441 | 5.11% [4.72%, 5.48%] | 1.19% | ×4.29 | +0.44 | 0 | 0.0000 | 0.565 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | validator_with_node [F or I] | 100 | 40,294 | 5.12% [4.76%, 5.48%] | 1.20% | ×4.25 | +0.45 | 0 | 0.0000 | 0.560 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | validator_with_node [relay only] | 100 | 81,936 | 4.71% [4.30%, 5.12%] | 1.19% | ×3.95 | +0.05 | 0 | 0.0000 | 0.547 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | validator_with_node [no role] | 100 | 200,122 | 4.68% [4.26%, 5.12%] | 1.19% | ×3.93 | +0.01 | 0 | 0.0000 | 0.548 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relay_with_destination [credential path, A with C] | 100 | 20,147 | 90.37% [90.00%, 90.76%] | 78.11% | ×1.16 | +85.70 | 20147 | 1.0000 | 0.925 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relay_with_destination [F content path, D with F] | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +95.33 | 20147 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relay_with_destination [I content path, G with I] | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +95.33 | 20147 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_2 [all records] | 100 | 20,147 | 4.73% [4.22%, 5.24%] | 1.11% | ×4.24 | +0.05 | 5 | 0.0002 | 0.561 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_2 [none held] | 100 | 14,345 | 4.70% [4.11%, 5.24%] | 1.11% | ×4.22 | +0.03 | 3 | 0.0002 | 0.573 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_2 [one held] | 100 | 5,491 | 4.74% [4.03%, 5.46%] | 1.11% | ×4.25 | +0.09 | 1 | 0.0002 | 0.533 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_2 [two held] | 100 | 311 | 5.79% [3.02%, 9.00%] | 1.11% | ×5.20 | +0.64 | 0 | 0.0000 | 0.486 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_3 [all records] | 100 | 20,147 | 4.63% [4.14%, 5.12%] | 1.11% | ×4.16 | -0.04 | 5 | 0.0002 | 0.567 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_3 [none held] | 100 | 12,041 | 4.74% [4.20%, 5.34%] | 1.11% | ×4.26 | -0.04 | 0 | 0.0000 | 0.565 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_3 [one held] | 100 | 7,183 | 4.37% [3.70%, 5.03%] | 1.11% | ×3.93 | -0.01 | 5 | 0.0007 | 0.561 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_3 [two held] | 100 | 905 | 5.08% [3.72%, 6.55%] | 1.12% | ×4.56 | -0.33 | 0 | 0.0000 | 0.564 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_3 [three held] | 100 | 18 | 5.56% [0.00%, 18.75%] | 1.12% | ×4.98 | +0.00 | 0 | 0.0000 | 0.294 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_6 [all records] | 100 | 20,147 | 4.66% [4.20%, 5.17%] | 1.11% | ×4.19 | -0.01 | 5 | 0.0002 | 0.567 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_6 [none held] | 100 | 6,482 | 4.72% [4.13%, 5.33%] | 1.11% | ×4.24 | -0.08 | 5 | 0.0008 | 0.559 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_6 [one held] | 100 | 9,574 | 4.68% [4.11%, 5.26%] | 1.11% | ×4.20 | +0.07 | 1 | 0.0001 | 0.560 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_6 [two held] | 100 | 3,723 | 4.65% [3.87%, 5.42%] | 1.11% | ×4.17 | +0.00 | 1 | 0.0003 | 0.591 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | first_relays_6 [three held] | 100 | 368 | 3.26% [1.58%, 5.28%] | 1.11% | ×2.94 | -1.09 | 0 | 0.0000 | 0.608 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_2 [all records] | 100 | 20,147 | 4.65% [4.13%, 5.19%] | 1.11% | ×4.18 | -0.02 | 7 | 0.0003 | 0.563 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_2 [none held] | 100 | 14,673 | 4.52% [4.04%, 5.04%] | 1.11% | ×4.06 | -0.07 | 7 | 0.0005 | 0.561 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_2 [one held] | 100 | 4,919 | 5.02% [4.31%, 5.77%] | 1.11% | ×4.51 | +0.10 | 0 | 0.0000 | 0.562 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_2 [two held] | 100 | 531 | 4.90% [3.03%, 6.85%] | 1.11% | ×4.39 | +0.19 | 0 | 0.0000 | 0.538 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_2 [three held] | 100 | 24 | 4.17% [0.00%, 13.64%] | 1.11% | ×3.77 | +0.00 | 0 | 0.0000 | 0.261 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_3 [all records] | 100 | 20,147 | 4.57% [4.10%, 5.04%] | 1.11% | ×4.10 | -0.10 | 5 | 0.0002 | 0.568 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_3 [none held] | 100 | 12,432 | 4.61% [4.11%, 5.13%] | 1.11% | ×4.14 | -0.12 | 1 | 0.0001 | 0.566 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_3 [one held] | 100 | 6,531 | 4.56% [3.83%, 5.32%] | 1.11% | ×4.10 | -0.08 | 13 | 0.0020 | 0.574 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_3 [two held] | 100 | 1,123 | 4.19% [3.10%, 5.44%] | 1.11% | ×3.76 | -0.09 | 0 | 0.0000 | 0.506 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_3 [three held] | 100 | 61 | 3.28% [0.00%, 8.62%] | 1.12% | ×2.92 | +0.00 | 0 | 0.0000 | 0.758 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_6 [all records] | 100 | 20,147 | 4.64% [4.14%, 5.12%] | 1.11% | ×4.17 | -0.03 | 17 | 0.0008 | 0.561 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_6 [none held] | 100 | 6,876 | 4.54% [3.92%, 5.23%] | 1.11% | ×4.08 | +0.01 | 7 | 0.0010 | 0.566 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_6 [one held] | 100 | 8,907 | 4.75% [4.20%, 5.33%] | 1.11% | ×4.27 | +0.03 | 0 | 0.0000 | 0.523 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_6 [two held] | 100 | 3,814 | 4.54% [3.86%, 5.32%] | 1.11% | ×4.08 | -0.26 | 0 | 0.0000 | 0.554 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | second_relays_6 [three held] | 100 | 550 | 4.91% [3.09%, 6.83%] | 1.11% | ×4.41 | +0.00 | 0 | 0.0000 | 0.528 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | gatekeepers_2 | 100 | 20,147 | 4.62% [4.13%, 5.15%] | 1.11% | ×4.15 | -0.05 | 7 | 0.0003 | 0.568 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | gatekeepers_3 | 100 | 20,147 | 4.57% [4.06%, 5.09%] | 1.11% | ×4.11 | -0.10 | 7 | 0.0003 | 0.572 | yes | 10.50% | 1.01, 99.74 |
| c3_coalition__all__R1 | f_with_i | 100 | 20,147 | 5.68% [5.20%, 6.19%] | 1.12% | ×5.09 | +1.01 | 13 | 0.0006 | 0.562 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_1 [all records] | 100 | 20,147 | 4.65% [4.19%, 5.16%] | 1.11% | ×4.18 | -0.02 | 9 | 0.0004 | 0.572 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_1 [destination only] | 100 | 2,193 | 5.24% [4.36%, 6.13%] | 1.09% | ×4.82 | +0.18 | 0 | 0.0000 | 0.540 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_1 [timing roles only] | 100 | 7,521 | 4.67% [4.00%, 5.41%] | 1.11% | ×4.19 | -0.07 | 1 | 0.0001 | 0.575 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_1 [no role] | 100 | 10,433 | 4.50% [3.94%, 5.06%] | 1.11% | ×4.05 | -0.04 | 5 | 0.0005 | 0.568 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [all records] | 100 | 20,147 | 6.76% [6.22%, 7.27%] | 2.96% | ×2.28 | +2.09 | 925 | 0.0459 | 0.696 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [content path held at both ends] | 100 | 212 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +95.28 | 212 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [credential path held at both ends] | 100 | 93 | 88.17% [81.60%, 94.00%] | 77.24% | ×1.14 | +83.87 | 93 | 1.0000 | 0.926 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [destination and second relay] | 100 | 242 | 54.96% [48.27%, 61.22%] | 39.70% | ×1.38 | +49.17 | 242 | 1.0000 | 0.765 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [destination only] | 100 | 3,416 | 5.06% [4.26%, 5.86%] | 1.09% | ×4.65 | +0.85 | 0 | 0.0000 | 0.538 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [timing roles only] | 100 | 11,573 | 4.78% [4.25%, 5.30%] | 1.11% | ×4.29 | +0.00 | 0 | 0.0000 | 0.566 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_2 [no role] | 100 | 4,611 | 4.53% [3.79%, 5.34%] | 1.11% | ×4.07 | -0.15 | 0 | 0.0000 | 0.550 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [all records] | 100 | 20,147 | 10.24% [9.66%, 10.87%] | 6.31% | ×1.62 | +5.57 | 2537 | 0.1259 | 0.807 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [content path held at both ends] | 100 | 618 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +95.79 | 618 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [credential path held at both ends] | 100 | 300 | 94.00% [90.51%, 96.91%] | 78.84% | ×1.19 | +89.67 | 300 | 1.0000 | 0.901 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [destination and second relay] | 100 | 541 | 54.34% [50.10%, 58.30%] | 38.87% | ×1.40 | +50.46 | 541 | 1.0000 | 0.728 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [destination only] | 100 | 4,375 | 4.73% [4.03%, 5.47%] | 1.09% | ×4.34 | -0.05 | 0 | 0.0000 | 0.531 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [timing roles only] | 100 | 12,226 | 4.64% [4.14%, 5.16%] | 1.11% | ×4.17 | -0.04 | 0 | 0.0000 | 0.552 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_3 [no role] | 100 | 2,087 | 4.55% [3.63%, 5.55%] | 1.11% | ×4.09 | -0.24 | 0 | 0.0000 | 0.585 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [all records] | 100 | 20,147 | 16.03% [15.31%, 16.75%] | 11.38% | ×1.41 | +11.36 | 5019 | 0.2491 | 0.878 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [content path held at both ends] | 100 | 1,237 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +96.20 | 1237 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [credential path held at both ends] | 100 | 605 | 88.93% [86.36%, 91.29%] | 77.42% | ×1.15 | +85.12 | 605 | 1.0000 | 0.931 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [destination and second relay] | 100 | 1,040 | 58.17% [54.91%, 61.52%] | 38.13% | ×1.53 | +54.62 | 1040 | 1.0000 | 0.772 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [destination only] | 100 | 4,866 | 5.06% [4.33%, 5.80%] | 1.09% | ×4.64 | +0.41 | 0 | 0.0000 | 0.551 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [timing roles only] | 100 | 11,556 | 4.92% [4.30%, 5.54%] | 1.11% | ×4.42 | -0.03 | 0 | 0.0000 | 0.555 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_4 [no role] | 100 | 843 | 4.03% [2.80%, 5.28%] | 1.11% | ×3.62 | -0.24 | 1 | 0.0012 | 0.669 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [all records] | 100 | 20,147 | 23.18% [22.24%, 24.11%] | 18.54% | ×1.25 | +18.51 | 8355 | 0.4147 | 0.926 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [content path held at both ends] | 100 | 2,125 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +94.68 | 2125 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [credential path held at both ends] | 100 | 1,017 | 89.77% [87.96%, 91.52%] | 78.57% | ×1.14 | +85.35 | 1017 | 1.0000 | 0.922 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [destination and second relay] | 100 | 1,578 | 58.05% [55.45%, 60.50%] | 40.59% | ×1.43 | +52.53 | 1578 | 1.0000 | 0.767 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [destination only] | 100 | 5,073 | 4.91% [4.25%, 5.62%] | 1.09% | ×4.50 | +0.12 | 0 | 0.0000 | 0.592 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [timing roles only] | 100 | 9,965 | 4.47% [3.93%, 5.05%] | 1.11% | ×4.01 | +0.13 | 0 | 0.0000 | 0.543 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_5 [no role] | 100 | 389 | 5.66% [3.59%, 8.20%] | 1.11% | ×5.07 | +0.26 | 0 | 0.0000 | 0.596 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [all records] | 100 | 20,147 | 31.27% [30.42%, 32.13%] | 25.96% | ×1.20 | +26.60 | 11947 | 0.5930 | 0.947 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [content path held at both ends] | 100 | 3,157 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +95.91 | 3157 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [credential path held at both ends] | 100 | 1,403 | 90.31% [88.84%, 91.68%] | 77.82% | ×1.16 | +85.46 | 1403 | 1.0000 | 0.925 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [destination and second relay] | 100 | 2,073 | 59.00% [56.82%, 61.05%] | 40.14% | ×1.47 | +53.98 | 2073 | 1.0000 | 0.755 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [destination only] | 100 | 4,872 | 5.30% [4.61%, 6.08%] | 1.09% | ×4.86 | +0.33 | 0 | 0.0000 | 0.591 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [timing roles only] | 100 | 8,504 | 4.56% [3.97%, 5.18%] | 1.11% | ×4.10 | -0.04 | 0 | 0.0000 | 0.565 | yes | not applicable | 1.01, 99.74 |
| c3_coalition__all__R1 | nodes_6 [no role] | 100 | 138 | 5.07% [1.94%, 8.82%] | 1.12% | ×4.54 | +0.00 | 0 | 0.0000 | 0.481 | no | not applicable | 1.01, 99.74 |
| c3_coalition__all__R100 | validator_with_node [all records] | 100 | 617,620 | 2.85% [2.68%, 3.03%] | 0.59% | ×4.81 | +0.40 | 1 | 0.0000 | 0.523 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | validator_with_node [C] | 100 | 30,881 | 4.71% [3.78%, 5.66%] | 0.59% | ×7.96 | +2.26 | 9 | 0.0003 | 0.664 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | validator_with_node [gatekeeper] | 100 | 92,643 | 2.91% [2.76%, 3.08%] | 0.59% | ×4.92 | +0.46 | 0 | 0.0000 | 0.538 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | validator_with_node [F or I] | 100 | 61,762 | 2.91% [2.74%, 3.07%] | 0.60% | ×4.86 | +0.46 | 1 | 0.0000 | 0.526 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | validator_with_node [relay only] | 100 | 125,517 | 2.69% [2.47%, 2.92%] | 0.59% | ×4.55 | +0.23 | 0 | 0.0000 | 0.500 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | validator_with_node [no role] | 100 | 306,817 | 2.69% [2.48%, 2.90%] | 0.59% | ×4.55 | +0.25 | 0 | 0.0000 | 0.501 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relay_with_destination [credential path, A with C] | 100 | 30,881 | 82.15% [81.71%, 82.57%] | 62.49% | ×1.31 | +79.70 | 30881 | 1.0000 | 0.872 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relay_with_destination [F content path, D with F] | 100 | 30,881 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +97.55 | 30881 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relay_with_destination [I content path, G with I] | 100 | 30,881 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +97.55 | 30881 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_2 [all records] | 100 | 30,881 | 2.46% [2.25%, 2.68%] | 0.55% | ×4.46 | +0.01 | 0 | 0.0000 | 0.552 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_2 [none held] | 100 | 22,145 | 2.49% [2.25%, 2.73%] | 0.55% | ×4.52 | +0.00 | 0 | 0.0000 | 0.547 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_2 [one held] | 100 | 8,271 | 2.42% [2.05%, 2.78%] | 0.55% | ×4.39 | +0.02 | 0 | 0.0000 | 0.557 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_2 [two held] | 100 | 465 | 1.72% [0.66%, 2.94%] | 0.55% | ×3.12 | +0.00 | 0 | 0.0000 | 0.562 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_3 [all records] | 100 | 30,881 | 2.44% [2.22%, 2.67%] | 0.55% | ×4.44 | -0.00 | 0 | 0.0000 | 0.551 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_3 [none held] | 100 | 18,366 | 2.44% [2.14%, 2.74%] | 0.55% | ×4.43 | +0.01 | 0 | 0.0000 | 0.544 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_3 [one held] | 100 | 11,146 | 2.41% [2.12%, 2.71%] | 0.55% | ×4.38 | +0.01 | 0 | 0.0000 | 0.552 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_3 [two held] | 100 | 1,350 | 2.81% [1.93%, 3.72%] | 0.55% | ×5.11 | -0.22 | 0 | 0.0000 | 0.623 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_3 [three held] | 100 | 19 | 0.00% [0.00%, 0.00%] | 0.55% | ×0.00 | +0.00 | 0 | 0.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_6 [all records] | 100 | 30,881 | 2.46% [2.22%, 2.69%] | 0.55% | ×4.46 | +0.01 | 0 | 0.0000 | 0.557 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_6 [none held] | 100 | 9,764 | 2.43% [2.10%, 2.77%] | 0.55% | ×4.41 | -0.10 | 0 | 0.0000 | 0.590 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_6 [one held] | 100 | 14,894 | 2.51% [2.22%, 2.79%] | 0.55% | ×4.56 | +0.08 | 0 | 0.0000 | 0.529 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_6 [two held] | 100 | 5,702 | 2.33% [1.98%, 2.72%] | 0.55% | ×4.23 | +0.02 | 0 | 0.0000 | 0.579 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | first_relays_6 [three held] | 100 | 521 | 2.88% [1.67%, 4.21%] | 0.55% | ×5.23 | +0.00 | 0 | 0.0000 | 0.502 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_2 [all records] | 100 | 30,881 | 2.46% [2.23%, 2.67%] | 0.55% | ×4.47 | +0.01 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_2 [none held] | 100 | 22,536 | 2.47% [2.22%, 2.71%] | 0.55% | ×4.48 | +0.02 | 0 | 0.0000 | 0.550 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_2 [one held] | 100 | 7,449 | 2.47% [2.08%, 2.90%] | 0.55% | ×4.48 | -0.01 | 0 | 0.0000 | 0.517 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_2 [two held] | 100 | 863 | 2.32% [1.42%, 3.31%] | 0.55% | ×4.21 | +0.00 | 0 | 0.0000 | 0.557 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_2 [three held] | 100 | 33 | 0.00% [0.00%, 0.00%] | 0.55% | ×0.00 | +0.00 | 0 | 0.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_3 [all records] | 100 | 30,881 | 2.56% [2.32%, 2.79%] | 0.55% | ×4.64 | +0.11 | 0 | 0.0000 | 0.549 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_3 [none held] | 100 | 18,867 | 2.60% [2.33%, 2.90%] | 0.55% | ×4.72 | +0.09 | 0 | 0.0000 | 0.549 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_3 [one held] | 100 | 10,095 | 2.42% [2.10%, 2.76%] | 0.55% | ×4.39 | +0.16 | 0 | 0.0000 | 0.545 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_3 [two held] | 100 | 1,824 | 2.91% [2.21%, 3.70%] | 0.55% | ×5.28 | +0.11 | 0 | 0.0000 | 0.499 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_3 [three held] | 100 | 95 | 2.11% [0.00%, 5.44%] | 0.55% | ×3.81 | -1.05 | 0 | 0.0000 | 0.573 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_6 [all records] | 100 | 30,881 | 2.56% [2.34%, 2.80%] | 0.55% | ×4.66 | +0.12 | 0 | 0.0000 | 0.553 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_6 [none held] | 100 | 10,574 | 2.37% [2.06%, 2.72%] | 0.55% | ×4.31 | +0.04 | 0 | 0.0000 | 0.537 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_6 [one held] | 100 | 13,675 | 2.70% [2.38%, 3.02%] | 0.55% | ×4.90 | +0.12 | 0 | 0.0000 | 0.554 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_6 [two held] | 100 | 5,782 | 2.70% [2.27%, 3.15%] | 0.55% | ×4.90 | +0.24 | 0 | 0.0000 | 0.573 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | second_relays_6 [three held] | 100 | 850 | 1.88% [1.05%, 2.79%] | 0.55% | ×3.42 | +0.24 | 0 | 0.0000 | 0.564 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | gatekeepers_2 | 100 | 30,881 | 2.45% [2.22%, 2.69%] | 0.55% | ×4.46 | +0.01 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | gatekeepers_3 | 100 | 30,881 | 2.45% [2.23%, 2.70%] | 0.55% | ×4.45 | +0.00 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_coalition__all__R100 | f_with_i | 100 | 30,881 | 3.00% [2.76%, 3.24%] | 0.55% | ×5.43 | +0.55 | 0 | 0.0000 | 0.555 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_1 [all records] | 100 | 30,881 | 2.46% [2.26%, 2.68%] | 0.55% | ×4.47 | +0.01 | 0 | 0.0000 | 0.553 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_1 [destination only] | 100 | 3,003 | 2.76% [2.23%, 3.37%] | 0.54% | ×5.14 | +0.00 | 0 | 0.0000 | 0.481 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_1 [timing roles only] | 100 | 12,802 | 2.44% [2.11%, 2.80%] | 0.55% | ×4.44 | +0.08 | 0 | 0.0000 | 0.568 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_1 [no role] | 100 | 15,076 | 2.41% [2.14%, 2.71%] | 0.55% | ×4.37 | -0.05 | 0 | 0.0000 | 0.541 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [all records] | 100 | 30,881 | 4.29% [4.02%, 4.56%] | 2.07% | ×2.07 | +1.84 | 1149 | 0.0372 | 0.735 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [content path held at both ends] | 100 | 321 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +97.51 | 321 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [credential path held at both ends] | 100 | 158 | 81.01% [74.85%, 86.40%] | 57.67% | ×1.40 | +77.22 | 158 | 1.0000 | 0.843 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [destination and second relay] | 100 | 285 | 38.25% [32.89%, 43.26%] | 21.86% | ×1.75 | +35.09 | 169 | 0.5930 | 0.726 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [destination only] | 100 | 5,173 | 2.75% [2.33%, 3.20%] | 0.54% | ×5.10 | +0.41 | 0 | 0.0000 | 0.529 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [timing roles only] | 100 | 18,522 | 2.56% [2.28%, 2.86%] | 0.55% | ×4.65 | +0.09 | 0 | 0.0000 | 0.547 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_2 [no role] | 100 | 6,422 | 2.35% [1.99%, 2.72%] | 0.55% | ×4.27 | -0.06 | 0 | 0.0000 | 0.562 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [all records] | 100 | 30,881 | 8.06% [7.69%, 8.43%] | 5.43% | ×1.48 | +5.62 | 3651 | 0.1182 | 0.868 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [content path held at both ends] | 100 | 994 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.29 | 994 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [credential path held at both ends] | 100 | 500 | 81.60% [77.78%, 84.97%] | 64.10% | ×1.27 | +78.80 | 500 | 1.0000 | 0.883 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [destination and second relay] | 100 | 930 | 40.75% [37.81%, 43.81%] | 22.34% | ×1.82 | +37.31 | 499 | 0.5366 | 0.644 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [destination only] | 100 | 7,116 | 2.61% [2.24%, 3.00%] | 0.54% | ×4.86 | +0.07 | 0 | 0.0000 | 0.584 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [timing roles only] | 100 | 17,760 | 2.43% [2.17%, 2.70%] | 0.55% | ×4.41 | +0.08 | 0 | 0.0000 | 0.547 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_3 [no role] | 100 | 3,581 | 2.54% [2.07%, 3.05%] | 0.55% | ×4.61 | -0.08 | 0 | 0.0000 | 0.529 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [all records] | 100 | 30,881 | 13.00% [12.47%, 13.56%] | 9.83% | ×1.32 | +10.55 | 6791 | 0.2199 | 0.915 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [content path held at both ends] | 100 | 1,960 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +97.70 | 1960 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [credential path held at both ends] | 100 | 895 | 83.13% [80.65%, 85.57%] | 63.45% | ×1.31 | +79.78 | 895 | 1.0000 | 0.851 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [destination and second relay] | 100 | 1,608 | 38.37% [36.04%, 40.59%] | 22.67% | ×1.69 | +36.26 | 823 | 0.5118 | 0.679 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [destination only] | 100 | 7,545 | 2.78% [2.36%, 3.21%] | 0.54% | ×5.17 | +0.38 | 0 | 0.0000 | 0.559 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [timing roles only] | 100 | 17,303 | 2.54% [2.28%, 2.82%] | 0.55% | ×4.60 | +0.08 | 0 | 0.0000 | 0.544 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_4 [no role] | 100 | 1,570 | 2.74% [1.98%, 3.58%] | 0.55% | ×4.98 | +0.13 | 0 | 0.0000 | 0.475 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [all records] | 100 | 30,881 | 19.45% [18.71%, 20.16%] | 15.66% | ×1.24 | +17.00 | 11097 | 0.3593 | 0.948 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [content path held at both ends] | 100 | 3,243 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +97.44 | 3243 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [credential path held at both ends] | 100 | 1,476 | 82.59% [80.52%, 84.62%] | 61.57% | ×1.34 | +80.28 | 1476 | 1.0000 | 0.868 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [destination and second relay] | 100 | 2,447 | 38.74% [36.80%, 40.64%] | 22.70% | ×1.71 | +36.25 | 1245 | 0.5088 | 0.683 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [destination only] | 100 | 7,868 | 2.72% [2.36%, 3.09%] | 0.54% | ×5.05 | +0.22 | 0 | 0.0000 | 0.584 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [timing roles only] | 100 | 15,206 | 2.40% [2.12%, 2.69%] | 0.55% | ×4.36 | -0.01 | 0 | 0.0000 | 0.551 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_5 [no role] | 100 | 641 | 2.50% [1.41%, 3.79%] | 0.55% | ×4.54 | +0.16 | 0 | 0.0000 | 0.425 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [all records] | 100 | 30,881 | 26.82% [26.02%, 27.60%] | 22.58% | ×1.19 | +24.37 | 15851 | 0.5133 | 0.961 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [content path held at both ends] | 100 | 4,761 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +97.52 | 4761 | 1.0000 | — | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [credential path held at both ends] | 100 | 2,163 | 81.37% [79.72%, 83.04%] | 62.23% | ×1.31 | +78.59 | 2163 | 1.0000 | 0.865 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [destination and second relay] | 100 | 3,184 | 38.94% [37.27%, 40.54%] | 23.60% | ×1.65 | +36.56 | 1733 | 0.5443 | 0.695 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [destination only] | 100 | 7,372 | 2.63% [2.27%, 3.02%] | 0.54% | ×4.88 | +0.11 | 0 | 0.0000 | 0.539 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [timing roles only] | 100 | 13,138 | 2.46% [2.19%, 2.76%] | 0.55% | ×4.46 | +0.08 | 0 | 0.0000 | 0.539 | yes | not applicable | 99.87, 100.09 |
| c3_coalition__all__R100 | nodes_6 [no role] | 100 | 263 | 1.14% [0.00%, 2.56%] | 0.55% | ×2.07 | -0.38 | 0 | 0.0000 | 0.805 | no | not applicable | 99.87, 100.09 |
| c3_coalition__all__R300 | validator_with_node [all records] | 100 | 1,838,620 | 1.45% [1.39%, 1.52%] | 0.30% | ×4.90 | +0.12 | 0 | 0.0000 | 0.535 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | validator_with_node [C] | 100 | 91,931 | 2.85% [2.32%, 3.41%] | 0.30% | ×9.64 | +1.52 | 0 | 0.0000 | 0.651 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | validator_with_node [gatekeeper] | 100 | 275,793 | 1.51% [1.45%, 1.57%] | 0.30% | ×5.11 | +0.18 | 0 | 0.0000 | 0.539 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | validator_with_node [F or I] | 100 | 183,862 | 1.47% [1.40%, 1.53%] | 0.30% | ×4.90 | +0.13 | 0 | 0.0000 | 0.543 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | validator_with_node [relay only] | 100 | 373,543 | 1.33% [1.24%, 1.42%] | 0.30% | ×4.50 | +0.00 | 0 | 0.0000 | 0.516 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | validator_with_node [no role] | 100 | 913,491 | 1.34% [1.26%, 1.43%] | 0.30% | ×4.53 | +0.00 | 0 | 0.0000 | 0.515 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relay_with_destination [credential path, A with C] | 100 | 91,931 | 69.18% [68.74%, 69.62%] | 42.40% | ×1.63 | +67.85 | 91931 | 1.0000 | 0.793 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relay_with_destination [F content path, D with F] | 100 | 91,931 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.67 | 91931 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relay_with_destination [I content path, G with I] | 100 | 91,931 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.67 | 91931 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_2 [all records] | 100 | 91,931 | 1.34% [1.27%, 1.42%] | 0.28% | ×4.86 | +0.01 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_2 [none held] | 100 | 65,837 | 1.31% [1.22%, 1.41%] | 0.28% | ×4.76 | -0.02 | 0 | 0.0000 | 0.547 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_2 [one held] | 100 | 24,647 | 1.37% [1.23%, 1.51%] | 0.28% | ×4.97 | +0.05 | 0 | 0.0000 | 0.562 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_2 [two held] | 100 | 1,447 | 2.07% [1.44%, 2.77%] | 0.28% | ×7.51 | +0.28 | 0 | 0.0000 | 0.454 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_3 [all records] | 100 | 91,931 | 1.35% [1.26%, 1.43%] | 0.28% | ×4.88 | +0.01 | 0 | 0.0000 | 0.548 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_3 [none held] | 100 | 55,074 | 1.34% [1.25%, 1.44%] | 0.28% | ×4.87 | +0.00 | 0 | 0.0000 | 0.558 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_3 [one held] | 100 | 32,719 | 1.34% [1.23%, 1.47%] | 0.28% | ×4.87 | +0.04 | 0 | 0.0000 | 0.531 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_3 [two held] | 100 | 4,063 | 1.43% [1.08%, 1.79%] | 0.28% | ×5.17 | -0.07 | 0 | 0.0000 | 0.539 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_3 [three held] | 100 | 75 | 1.33% [0.00%, 4.35%] | 0.28% | ×4.83 | +0.00 | 0 | 0.0000 | 0.041 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_6 [all records] | 100 | 91,931 | 1.34% [1.25%, 1.43%] | 0.28% | ×4.87 | +0.01 | 0 | 0.0000 | 0.553 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_6 [none held] | 100 | 29,404 | 1.30% [1.16%, 1.44%] | 0.28% | ×4.70 | -0.01 | 0 | 0.0000 | 0.541 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_6 [one held] | 100 | 43,953 | 1.44% [1.33%, 1.55%] | 0.28% | ×5.20 | +0.02 | 0 | 0.0000 | 0.558 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_6 [two held] | 100 | 16,964 | 1.21% [1.03%, 1.39%] | 0.28% | ×4.38 | +0.00 | 0 | 0.0000 | 0.566 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | first_relays_6 [three held] | 100 | 1,610 | 1.12% [0.61%, 1.70%] | 0.28% | ×4.05 | +0.06 | 0 | 0.0000 | 0.474 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_2 [all records] | 100 | 91,931 | 1.34% [1.25%, 1.43%] | 0.28% | ×4.86 | +0.01 | 0 | 0.0000 | 0.553 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_2 [none held] | 100 | 66,826 | 1.37% [1.27%, 1.46%] | 0.28% | ×4.95 | +0.01 | 0 | 0.0000 | 0.560 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_2 [one held] | 100 | 22,516 | 1.26% [1.12%, 1.42%] | 0.28% | ×4.57 | -0.00 | 0 | 0.0000 | 0.531 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_2 [two held] | 100 | 2,505 | 1.28% [0.84%, 1.77%] | 0.28% | ×4.63 | -0.04 | 0 | 0.0000 | 0.505 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_2 [three held] | 100 | 84 | 3.57% [0.00%, 8.05%] | 0.28% | ×12.96 | +0.00 | 0 | 0.0000 | 0.846 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_3 [all records] | 100 | 91,931 | 1.37% [1.30%, 1.46%] | 0.28% | ×4.98 | +0.04 | 0 | 0.0000 | 0.546 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_3 [none held] | 100 | 56,528 | 1.37% [1.27%, 1.47%] | 0.28% | ×4.96 | +0.04 | 0 | 0.0000 | 0.548 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_3 [one held] | 100 | 29,757 | 1.39% [1.27%, 1.52%] | 0.28% | ×5.04 | +0.07 | 0 | 0.0000 | 0.550 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_3 [two held] | 100 | 5,348 | 1.33% [1.02%, 1.66%] | 0.28% | ×4.81 | -0.11 | 0 | 0.0000 | 0.503 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_3 [three held] | 100 | 298 | 1.34% [0.31%, 2.86%] | 0.28% | ×4.86 | +0.00 | 0 | 0.0000 | 0.406 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_6 [all records] | 100 | 91,931 | 1.34% [1.27%, 1.42%] | 0.28% | ×4.86 | +0.01 | 0 | 0.0000 | 0.554 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_6 [none held] | 100 | 31,499 | 1.36% [1.22%, 1.50%] | 0.28% | ×4.92 | +0.00 | 0 | 0.0000 | 0.563 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_6 [one held] | 100 | 40,496 | 1.38% [1.27%, 1.49%] | 0.28% | ×4.99 | +0.06 | 0 | 0.0000 | 0.547 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_6 [two held] | 100 | 17,439 | 1.18% [1.03%, 1.34%] | 0.28% | ×4.28 | -0.14 | 0 | 0.0000 | 0.563 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | second_relays_6 [three held] | 100 | 2,497 | 1.64% [1.13%, 2.16%] | 0.28% | ×5.95 | +0.20 | 0 | 0.0000 | 0.505 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | gatekeepers_2 | 100 | 91,931 | 1.35% [1.27%, 1.43%] | 0.28% | ×4.89 | +0.01 | 0 | 0.0000 | 0.549 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | gatekeepers_3 | 100 | 91,931 | 1.34% [1.25%, 1.42%] | 0.28% | ×4.86 | +0.01 | 0 | 0.0000 | 0.548 | yes | 2.67% | 298.97, 100.32 |
| c3_coalition__all__R300 | f_with_i | 100 | 91,931 | 1.61% [1.52%, 1.69%] | 0.28% | ×5.80 | +0.27 | 0 | 0.0000 | 0.546 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_1 [all records] | 100 | 91,931 | 1.34% [1.26%, 1.42%] | 0.28% | ×4.88 | +0.01 | 0 | 0.0000 | 0.542 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_1 [destination only] | 100 | 9,296 | 1.20% [0.99%, 1.43%] | 0.27% | ×4.47 | -0.04 | 0 | 0.0000 | 0.494 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_1 [timing roles only] | 100 | 37,174 | 1.45% [1.34%, 1.56%] | 0.28% | ×5.27 | +0.03 | 0 | 0.0000 | 0.567 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_1 [no role] | 100 | 45,461 | 1.28% [1.17%, 1.40%] | 0.28% | ×4.65 | +0.00 | 0 | 0.0000 | 0.526 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [all records] | 100 | 91,931 | 2.97% [2.79%, 3.14%] | 1.67% | ×1.77 | +1.63 | 3105 | 0.0338 | 0.805 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [content path held at both ends] | 100 | 1,003 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +99.00 | 1003 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [credential path held at both ends] | 100 | 447 | 71.14% [67.20%, 75.29%] | 42.39% | ×1.68 | +69.57 | 447 | 1.0000 | 0.785 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [destination and second relay] | 100 | 928 | 23.81% [21.23%, 26.16%] | 10.72% | ×2.22 | +22.74 | 0 | 0.0000 | 0.595 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [destination only] | 100 | 15,561 | 1.36% [1.19%, 1.53%] | 0.27% | ×5.05 | -0.03 | 0 | 0.0000 | 0.556 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [timing roles only] | 100 | 53,650 | 1.29% [1.19%, 1.40%] | 0.28% | ×4.69 | -0.02 | 0 | 0.0000 | 0.559 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_2 [no role] | 100 | 20,342 | 1.38% [1.23%, 1.53%] | 0.28% | ×4.98 | +0.01 | 0 | 0.0000 | 0.553 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [all records] | 100 | 91,931 | 6.17% [5.91%, 6.42%] | 4.36% | ×1.42 | +4.84 | 9073 | 0.0987 | 0.901 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [content path held at both ends] | 100 | 2,874 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.71 | 2874 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [credential path held at both ends] | 100 | 1,358 | 69.44% [67.18%, 71.72%] | 43.42% | ×1.60 | +68.04 | 1358 | 1.0000 | 0.777 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [destination and second relay] | 100 | 2,721 | 25.54% [23.79%, 27.43%] | 11.37% | ×2.25 | +24.22 | 193 | 0.0709 | 0.621 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [destination only] | 100 | 20,517 | 1.36% [1.20%, 1.52%] | 0.27% | ×5.04 | +0.13 | 0 | 0.0000 | 0.536 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [timing roles only] | 100 | 54,533 | 1.34% [1.25%, 1.45%] | 0.28% | ×4.87 | +0.01 | 0 | 0.0000 | 0.545 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_3 [no role] | 100 | 9,928 | 1.49% [1.26%, 1.73%] | 0.28% | ×5.40 | -0.06 | 0 | 0.0000 | 0.549 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [all records] | 100 | 91,931 | 10.80% [10.39%, 11.21%] | 8.39% | ×1.29 | +9.47 | 17903 | 0.1947 | 0.946 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [content path held at both ends] | 100 | 5,734 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.50 | 5734 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [credential path held at both ends] | 100 | 2,830 | 70.57% [68.79%, 72.44%] | 41.91% | ×1.68 | +69.72 | 2830 | 1.0000 | 0.797 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [destination and second relay] | 100 | 4,920 | 23.66% [22.54%, 24.79%] | 11.66% | ×2.03 | +22.38 | 405 | 0.0823 | 0.626 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [destination only] | 100 | 22,534 | 1.44% [1.31%, 1.57%] | 0.27% | ×5.33 | +0.06 | 0 | 0.0000 | 0.550 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [timing roles only] | 100 | 51,591 | 1.27% [1.16%, 1.39%] | 0.28% | ×4.59 | -0.06 | 0 | 0.0000 | 0.546 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_4 [no role] | 100 | 4,322 | 1.34% [1.03%, 1.67%] | 0.28% | ×4.86 | +0.05 | 0 | 0.0000 | 0.585 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [all records] | 100 | 91,931 | 16.61% [16.05%, 17.14%] | 13.56% | ×1.22 | +15.27 | 28925 | 0.3146 | 0.964 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [content path held at both ends] | 100 | 9,532 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.79 | 9532 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [credential path held at both ends] | 100 | 4,437 | 69.19% [67.90%, 70.59%] | 42.35% | ×1.63 | +67.73 | 4437 | 1.0000 | 0.793 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [destination and second relay] | 100 | 7,163 | 24.65% [23.57%, 25.74%] | 12.06% | ×2.04 | +23.22 | 683 | 0.0954 | 0.644 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [destination only] | 100 | 22,802 | 1.28% [1.13%, 1.43%] | 0.27% | ×4.74 | -0.04 | 1 | 0.0000 | 0.561 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [timing roles only] | 100 | 46,509 | 1.27% [1.17%, 1.38%] | 0.28% | ×4.61 | -0.08 | 0 | 0.0000 | 0.521 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_5 [no role] | 100 | 1,488 | 1.08% [0.62%, 1.64%] | 0.28% | ×3.90 | +0.07 | 0 | 0.0000 | 0.569 | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [all records] | 100 | 91,931 | 23.69% [23.08%, 24.28%] | 19.78% | ×1.20 | +22.36 | 42341 | 0.4606 | 0.972 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [content path held at both ends] | 100 | 14,040 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +98.66 | 14040 | 1.0000 | — | no | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [credential path held at both ends] | 100 | 6,443 | 69.69% [68.38%, 71.02%] | 42.23% | ×1.65 | +68.49 | 6443 | 1.0000 | 0.790 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [destination and second relay] | 100 | 9,399 | 26.10% [25.30%, 26.89%] | 13.34% | ×1.96 | +24.57 | 1525 | 0.1623 | 0.657 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [destination only] | 100 | 21,864 | 1.34% [1.17%, 1.51%] | 0.27% | ×4.95 | +0.11 | 0 | 0.0000 | 0.565 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [timing roles only] | 100 | 39,560 | 1.26% [1.14%, 1.38%] | 0.28% | ×4.56 | -0.11 | 0 | 0.0000 | 0.524 | yes | not applicable | 298.97, 100.32 |
| c3_coalition__all__R300 | nodes_6 [no role] | 100 | 625 | 1.12% [0.47%, 1.94%] | 0.28% | ×4.04 | -0.16 | 0 | 0.0000 | 0.720 | no | not applicable | 298.97, 100.32 |
| c3_concentration__f25__R1 | observer | 100 | 20,147 | 0.00% [0.00%, 0.00%] | 20.00% | ×0.00 | +0.00 | 0 | 0.0000 | — | no | 10.50% | 1.01, 99.73 |
| c3_concentration__f25__R1 | observer_discount | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +100.00 | 20147 | 1.0000 | — | no | 10.50% | 1.01, 99.73 |
| c3_concentration__f25__R100 | observer | 100 | 30,881 | 0.00% [0.00%, 0.00%] | 1.06% | ×0.00 | +0.00 | 0 | 0.0000 | — | no | 5.33% | 99.87, 100.00 |
| c3_concentration__f25__R100 | observer_discount | 100 | 30,881 | 4.47% [4.29%, 4.65%] | 1.06% | ×4.22 | +4.47 | 0 | 0.0000 | 0.551 | yes | 5.33% | 99.87, 100.00 |
| c3_concentration__f5__R1 | observer | 100 | 20,147 | 0.00% [0.00%, 0.00%] | 4.76% | ×0.00 | +0.00 | 0 | 0.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_concentration__f5__R1 | observer_discount | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 73.75% | ×1.36 | +100.00 | 20147 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_concentration__f5__R100 | observer | 100 | 30,881 | 0.00% [0.00%, 0.00%] | 0.90% | ×0.00 | +0.00 | 0 | 0.0000 | — | no | 5.33% | 99.87, 99.95 |
| c3_concentration__f5__R100 | observer_discount | 100 | 30,881 | 4.46% [4.27%, 4.64%] | 0.90% | ×4.97 | +4.46 | 0 | 0.0000 | 0.550 | yes | 5.33% | 99.87, 99.95 |
| c3_knowledge__both__R1 | observer | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R1 | observer_typed | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R1 | first_hop | 100 | 402,940 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 402940 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R1 | cred_processor [all records] | 100 | 342,499 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 342499 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_knowledge__both__R1 | gatekeeper | 100 | 60,441 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 60441 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R1 | combined | 100 | 402,940 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 402940 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R1 | content_server | 100 | 40,294 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 40294 | 1.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_knowledge__both__R1 | validator | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__both__R100 | observer | 100 | 30,881 | 4.47% [4.30%, 4.64%] | 1.11% | ×4.05 | +0.00 | 0 | 0.0000 | 0.551 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R100 | observer_typed | 100 | 30,881 | 4.52% [4.33%, 4.72%] | 1.12% | ×4.04 | +0.05 | 0 | 0.0000 | 0.550 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R100 | first_hop | 100 | 617,620 | 4.48% [4.30%, 4.66%] | 1.11% | ×4.05 | +0.01 | 0 | 0.0000 | 0.551 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R100 | cred_processor [all records] | 100 | 524,977 | 4.47% [4.29%, 4.65%] | 1.11% | ×4.05 | +0.00 | 0 | 0.0000 | 0.551 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 4.49% [4.30%, 4.67%] | 1.11% | ×4.06 | +0.02 | 0 | 0.0000 | 0.549 | yes | not applicable | 99.87, 100.09 |
| c3_knowledge__both__R100 | gatekeeper | 100 | 92,643 | 4.46% [4.28%, 4.65%] | 1.11% | ×4.04 | -0.01 | 0 | 0.0000 | 0.549 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R100 | combined | 100 | 617,620 | 4.56% [4.39%, 4.74%] | 1.11% | ×4.12 | +0.09 | 0 | 0.0000 | 0.554 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R100 | content_server | 100 | 61,762 | 5.37% [5.19%, 5.55%] | 1.13% | ×4.74 | +0.89 | 0 | 0.0000 | 0.567 | yes | not applicable | 99.87, 100.09 |
| c3_knowledge__both__R100 | validator | 100 | 30,881 | 5.04% [4.84%, 5.26%] | 1.19% | ×4.25 | +0.57 | 0 | 0.0000 | 0.560 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__both__R300 | observer | 100 | 91,931 | 1.76% [1.69%, 1.83%] | 0.37% | ×4.79 | +0.00 | 0 | 0.0000 | 0.546 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__both__R300 | observer_typed | 100 | 91,931 | 1.77% [1.70%, 1.83%] | 0.37% | ×4.74 | +0.00 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__both__R300 | first_hop | 100 | 1,838,620 | 1.76% [1.68%, 1.82%] | 0.37% | ×4.78 | -0.01 | 0 | 0.0000 | 0.547 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__both__R300 | cred_processor [all records] | 100 | 1,562,827 | 1.76% [1.69%, 1.83%] | 0.37% | ×4.78 | -0.01 | 0 | 0.0000 | 0.547 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__both__R300 | cred_processor [C's own transactions] | 100 | 91,931 | 1.75% [1.68%, 1.82%] | 0.37% | ×4.76 | -0.01 | 0 | 0.0000 | 0.547 | yes | not applicable | 298.97, 100.32 |
| c3_knowledge__both__R300 | gatekeeper | 100 | 275,793 | 1.75% [1.68%, 1.82%] | 0.37% | ×4.77 | -0.01 | 0 | 0.0000 | 0.549 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__both__R300 | combined | 100 | 1,838,620 | 1.79% [1.72%, 1.85%] | 0.37% | ×4.85 | +0.03 | 0 | 0.0000 | 0.552 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__both__R300 | content_server | 100 | 183,862 | 2.12% [2.06%, 2.18%] | 0.38% | ×5.63 | +0.36 | 0 | 0.0000 | 0.538 | yes | not applicable | 298.97, 100.32 |
| c3_knowledge__both__R300 | validator | 100 | 91,931 | 1.97% [1.88%, 2.06%] | 0.39% | ×4.99 | +0.21 | 0 | 0.0000 | 0.543 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__manufacturer__R1 | validator | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +95.33 | 20147 | 1.0000 | — | no | 10.50% | 1.01, 99.74 |
| c3_knowledge__manufacturer__R100 | validator | 100 | 30,881 | 5.04% [4.84%, 5.25%] | 1.19% | ×4.25 | +2.59 | 0 | 0.0000 | 0.560 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__manufacturer__R300 | validator | 100 | 91,931 | 1.97% [1.88%, 2.06%] | 0.39% | ×4.99 | +0.63 | 0 | 0.0000 | 0.543 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R1 | observer | 100 | 20,147 | 4.67% [4.18%, 5.18%] | 1.11% | ×4.20 | +0.00 | 5 | 0.0002 | 0.561 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R1 | observer_typed | 100 | 20,147 | 4.64% [4.17%, 5.13%] | 1.13% | ×4.12 | -0.03 | 7 | 0.0003 | 0.567 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R1 | first_hop | 100 | 402,940 | 4.64% [4.14%, 5.13%] | 1.11% | ×4.17 | -0.03 | 119 | 0.0003 | 0.565 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R1 | cred_processor [all records] | 100 | 342,499 | 4.68% [4.19%, 5.18%] | 1.11% | ×4.20 | +0.00 | 101 | 0.0003 | 0.562 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 4.68% [4.19%, 5.17%] | 1.11% | ×4.20 | +0.00 | 5 | 0.0002 | 0.563 | yes | not applicable | 1.01, 99.74 |
| c3_knowledge__none__R1 | gatekeeper | 100 | 60,441 | 4.64% [4.15%, 5.15%] | 1.11% | ×4.17 | -0.03 | 19 | 0.0003 | 0.562 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R1 | combined | 100 | 402,940 | 4.74% [4.27%, 5.21%] | 1.12% | ×4.24 | +0.07 | 0 | 0.0000 | 0.568 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R1 | content_server | 100 | 40,294 | 5.56% [5.12%, 6.01%] | 1.14% | ×4.88 | +0.89 | 0 | 0.0000 | 0.553 | yes | not applicable | 1.01, 99.74 |
| c3_knowledge__none__R1 | validator | 100 | 20,147 | 4.92% [4.51%, 5.34%] | 1.19% | ×4.14 | +0.25 | 0 | 0.0000 | 0.564 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__none__R100 | observer | 100 | 30,881 | 2.45% [2.24%, 2.68%] | 0.55% | ×4.44 | +0.00 | 0 | 0.0000 | 0.553 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R100 | observer_typed | 100 | 30,881 | 2.43% [2.20%, 2.65%] | 0.56% | ×4.36 | -0.02 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R100 | first_hop | 100 | 617,620 | 2.46% [2.23%, 2.67%] | 0.55% | ×4.46 | +0.01 | 0 | 0.0000 | 0.554 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R100 | cred_processor [all records] | 100 | 524,977 | 2.44% [2.22%, 2.65%] | 0.55% | ×4.43 | -0.01 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 2.45% [2.24%, 2.68%] | 0.55% | ×4.44 | +0.00 | 0 | 0.0000 | 0.555 | yes | not applicable | 99.87, 100.09 |
| c3_knowledge__none__R100 | gatekeeper | 100 | 92,643 | 2.46% [2.23%, 2.68%] | 0.55% | ×4.46 | +0.01 | 0 | 0.0000 | 0.552 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R100 | combined | 100 | 617,620 | 2.51% [2.31%, 2.72%] | 0.55% | ×4.55 | +0.06 | 0 | 0.0000 | 0.557 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R100 | content_server | 100 | 61,762 | 3.04% [2.85%, 3.21%] | 0.56% | ×5.39 | +0.59 | 0 | 0.0000 | 0.554 | yes | not applicable | 99.87, 100.09 |
| c3_knowledge__none__R100 | validator | 100 | 30,881 | 2.95% [2.74%, 3.16%] | 0.59% | ×4.99 | +0.50 | 0 | 0.0000 | 0.529 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__none__R300 | observer | 100 | 91,931 | 1.33% [1.25%, 1.42%] | 0.28% | ×4.84 | +0.00 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R300 | observer_typed | 100 | 91,931 | 1.35% [1.27%, 1.44%] | 0.28% | ×4.83 | +0.02 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R300 | first_hop | 100 | 1,838,620 | 1.34% [1.26%, 1.42%] | 0.28% | ×4.85 | +0.00 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R300 | cred_processor [all records] | 100 | 1,562,827 | 1.33% [1.25%, 1.42%] | 0.28% | ×4.83 | -0.00 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R300 | cred_processor [C's own transactions] | 100 | 91,931 | 1.33% [1.24%, 1.41%] | 0.28% | ×4.81 | -0.01 | 0 | 0.0000 | 0.551 | yes | not applicable | 298.97, 100.32 |
| c3_knowledge__none__R300 | gatekeeper | 100 | 275,793 | 1.34% [1.26%, 1.43%] | 0.28% | ×4.87 | +0.01 | 0 | 0.0000 | 0.549 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R300 | combined | 100 | 1,838,620 | 1.37% [1.29%, 1.44%] | 0.28% | ×4.94 | +0.03 | 0 | 0.0000 | 0.553 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__none__R300 | content_server | 100 | 183,862 | 1.61% [1.54%, 1.68%] | 0.28% | ×5.71 | +0.28 | 0 | 0.0000 | 0.561 | yes | not applicable | 298.97, 100.32 |
| c3_knowledge__none__R300 | validator | 100 | 91,931 | 1.48% [1.40%, 1.57%] | 0.30% | ×5.02 | +0.15 | 0 | 0.0000 | 0.546 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R1 | observer | 100 | 20,147 | 8.54% [7.92%, 9.18%] | 2.23% | ×3.83 | +0.00 | 0 | 0.0000 | 0.567 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R1 | observer_typed | 100 | 20,147 | 8.56% [7.89%, 9.16%] | 2.26% | ×3.79 | +0.02 | 0 | 0.0000 | 0.566 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R1 | first_hop | 100 | 402,940 | 8.54% [7.89%, 9.20%] | 2.23% | ×3.83 | -0.00 | 0 | 0.0000 | 0.567 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R1 | cred_processor [all records] | 100 | 342,499 | 8.56% [7.94%, 9.24%] | 2.23% | ×3.84 | +0.02 | 0 | 0.0000 | 0.566 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 8.55% [7.91%, 9.22%] | 2.23% | ×3.83 | +0.01 | 0 | 0.0000 | 0.567 | yes | not applicable | 1.01, 99.74 |
| c3_knowledge__one__R1 | gatekeeper | 100 | 60,441 | 8.60% [7.91%, 9.23%] | 2.23% | ×3.86 | +0.06 | 0 | 0.0000 | 0.562 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R1 | combined | 100 | 402,940 | 8.69% [8.06%, 9.34%] | 2.24% | ×3.89 | +0.15 | 0 | 0.0000 | 0.568 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R1 | content_server | 100 | 40,294 | 10.02% [9.44%, 10.63%] | 2.28% | ×4.39 | +1.48 | 0 | 0.0000 | 0.556 | yes | not applicable | 1.01, 99.74 |
| c3_knowledge__one__R1 | validator | 100 | 20,147 | 9.30% [8.75%, 9.85%] | 2.39% | ×3.90 | +0.76 | 0 | 0.0000 | 0.565 | yes | 10.50% | 1.01, 99.74 |
| c3_knowledge__one__R100 | observer | 100 | 30,881 | 3.13% [2.89%, 3.37%] | 0.74% | ×4.22 | +0.00 | 0 | 0.0000 | 0.553 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R100 | observer_typed | 100 | 30,881 | 3.17% [2.91%, 3.44%] | 0.75% | ×4.23 | +0.04 | 0 | 0.0000 | 0.552 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R100 | first_hop | 100 | 617,620 | 3.13% [2.90%, 3.37%] | 0.74% | ×4.22 | -0.00 | 0 | 0.0000 | 0.554 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R100 | cred_processor [all records] | 100 | 524,977 | 3.12% [2.90%, 3.34%] | 0.74% | ×4.20 | -0.01 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 3.13% [2.89%, 3.37%] | 0.74% | ×4.22 | +0.00 | 0 | 0.0000 | 0.552 | yes | not applicable | 99.87, 100.09 |
| c3_knowledge__one__R100 | gatekeeper | 100 | 92,643 | 3.12% [2.90%, 3.35%] | 0.74% | ×4.21 | -0.01 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R100 | combined | 100 | 617,620 | 3.20% [2.99%, 3.42%] | 0.74% | ×4.31 | +0.07 | 0 | 0.0000 | 0.558 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R100 | content_server | 100 | 61,762 | 3.88% [3.68%, 4.08%] | 0.76% | ×5.12 | +0.75 | 0 | 0.0000 | 0.561 | yes | not applicable | 99.87, 100.09 |
| c3_knowledge__one__R100 | validator | 100 | 30,881 | 3.81% [3.63%, 4.01%] | 0.80% | ×4.79 | +0.68 | 0 | 0.0000 | 0.543 | yes | 5.33% | 99.87, 100.09 |
| c3_knowledge__one__R300 | observer | 100 | 91,931 | 1.53% [1.45%, 1.61%] | 0.32% | ×4.86 | +0.00 | 0 | 0.0000 | 0.549 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R300 | observer_typed | 100 | 91,931 | 1.55% [1.47%, 1.63%] | 0.32% | ×4.85 | +0.02 | 0 | 0.0000 | 0.549 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R300 | first_hop | 100 | 1,838,620 | 1.53% [1.46%, 1.61%] | 0.32% | ×4.86 | -0.00 | 0 | 0.0000 | 0.551 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R300 | cred_processor [all records] | 100 | 1,562,827 | 1.53% [1.45%, 1.60%] | 0.32% | ×4.85 | -0.00 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R300 | cred_processor [C's own transactions] | 100 | 91,931 | 1.52% [1.45%, 1.60%] | 0.32% | ×4.82 | -0.01 | 0 | 0.0000 | 0.552 | yes | not applicable | 298.97, 100.32 |
| c3_knowledge__one__R300 | gatekeeper | 100 | 275,793 | 1.54% [1.45%, 1.61%] | 0.32% | ×4.87 | +0.00 | 0 | 0.0000 | 0.550 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R300 | combined | 100 | 1,838,620 | 1.56% [1.49%, 1.64%] | 0.32% | ×4.94 | +0.03 | 0 | 0.0000 | 0.554 | yes | 2.67% | 298.97, 100.32 |
| c3_knowledge__one__R300 | content_server | 100 | 183,862 | 1.85% [1.78%, 1.92%] | 0.32% | ×5.72 | +0.31 | 0 | 0.0000 | 0.562 | yes | not applicable | 298.97, 100.32 |
| c3_knowledge__one__R300 | validator | 100 | 91,931 | 1.69% [1.61%, 1.78%] | 0.34% | ×5.00 | +0.16 | 0 | 0.0000 | 0.547 | yes | 2.67% | 298.97, 100.32 |
| c3_validators__v3__R1 | observer | 100 | 20,147 | 4.67% [4.18%, 5.16%] | 1.11% | ×4.20 | +0.00 | 5 | 0.0002 | 0.561 | yes | 10.50% | 1.01, 99.74 |
| c3_validators__v3__R1 | cred_processor [all records] | 100 | 342,499 | 4.68% [4.21%, 5.19%] | 1.11% | ×4.20 | +0.00 | 101 | 0.0003 | 0.562 | yes | 10.50% | 1.01, 99.74 |
| c3_validators__v3__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 4.68% [4.18%, 5.18%] | 1.11% | ×4.20 | +0.00 | 5 | 0.0002 | 0.563 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | cred_processor_keyed [all records] | 100 | 342,499 | 4.65% [4.17%, 5.14%] | 1.11% | ×4.17 | -0.02 | 113 | 0.0003 | 0.563 | yes | 10.50% | 1.01, 99.74 |
| c3_validators__v3__R1 | cred_processor_keyed [C's own transactions] | 100 | 20,147 | 4.82% [4.33%, 5.30%] | 1.11% | ×4.33 | +0.15 | 0 | 0.0000 | 0.544 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator | 100 | 20,147 | 4.60% [3.75%, 5.47%] | 1.19% | ×3.86 | -0.07 | 0 | 0.0000 | 0.510 | yes | 10.50% | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_0 [share 50%, all records] | 100 | 20,147 | 4.58% [3.54%, 5.58%] | 1.20% | ×3.81 | -0.09 | 0 | 0.0000 | 0.517 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_0 [share 50%, its own devices] | 100 | 10,266 | 8.99% [8.10%, 9.91%] | 2.36% | ×3.81 | +4.43 | 0 | 0.0000 | 0.563 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_0 [other keys' devices] | 100 | 9,881 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -4.79 | 0 | 0.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_1 [share 30%, all records] | 100 | 20,147 | 4.07% [2.90%, 5.32%] | 1.20% | ×3.39 | -0.60 | 0 | 0.0000 | 0.551 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_1 [share 30%, its own devices] | 100 | 6,052 | 13.55% [12.55%, 14.75%] | 4.00% | ×3.39 | +8.79 | 0 | 0.0000 | 0.583 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_1 [other keys' devices] | 100 | 14,095 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -4.63 | 0 | 0.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_2 [share 20%, all records] | 100 | 20,147 | 3.32% [2.02%, 4.81%] | 1.08% | ×3.06 | -1.35 | 0 | 0.0000 | 0.533 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_2 [share 20%, its own devices] | 100 | 3,829 | 17.47% [15.33%, 19.56%] | 5.70% | ×3.06 | +12.64 | 0 | 0.0000 | 0.607 | yes | not applicable | 1.01, 99.74 |
| c3_validators__v3__R1 | validator_2 [other keys' devices] | 100 | 16,318 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -4.63 | 0 | 0.0000 | — | no | not applicable | 1.01, 99.74 |
| c3_validators__v3__R100 | observer | 100 | 30,881 | 2.45% [2.23%, 2.66%] | 0.55% | ×4.44 | +0.00 | 0 | 0.0000 | 0.553 | yes | 5.33% | 99.88, 100.09 |
| c3_validators__v3__R100 | cred_processor [all records] | 100 | 524,977 | 2.44% [2.23%, 2.66%] | 0.55% | ×4.43 | -0.01 | 0 | 0.0000 | 0.555 | yes | 5.33% | 99.88, 100.09 |
| c3_validators__v3__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 2.45% [2.23%, 2.67%] | 0.55% | ×4.44 | +0.00 | 0 | 0.0000 | 0.555 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | cred_processor_keyed [all records] | 100 | 524,977 | 2.47% [2.27%, 2.70%] | 0.55% | ×4.48 | +0.02 | 0 | 0.0000 | 0.554 | yes | 5.33% | 99.88, 100.09 |
| c3_validators__v3__R100 | cred_processor_keyed [C's own transactions] | 100 | 30,881 | 2.51% [2.29%, 2.72%] | 0.55% | ×4.55 | +0.06 | 0 | 0.0000 | 0.559 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator | 100 | 30,881 | 2.71% [2.51%, 2.89%] | 0.59% | ×4.58 | +0.26 | 0 | 0.0000 | 0.505 | yes | 5.33% | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_0 [share 50%, all records] | 100 | 30,881 | 2.67% [2.49%, 2.87%] | 0.59% | ×4.51 | +0.23 | 0 | 0.0000 | 0.542 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_0 [share 50%, its own devices] | 100 | 15,727 | 5.25% [4.86%, 5.64%] | 1.16% | ×4.51 | +2.49 | 3 | 0.0002 | 0.554 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_0 [other keys' devices] | 100 | 15,154 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -2.12 | 0 | 0.0000 | — | no | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_1 [share 30%, all records] | 100 | 30,881 | 2.55% [2.36%, 2.73%] | 0.59% | ×4.31 | +0.10 | 0 | 0.0000 | 0.523 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_1 [share 30%, its own devices] | 100 | 9,213 | 8.54% [7.99%, 9.10%] | 1.98% | ×4.31 | +6.41 | 11 | 0.0012 | 0.544 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_1 [other keys' devices] | 100 | 21,668 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -2.58 | 0 | 0.0000 | — | no | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_2 [share 20%, all records] | 100 | 30,881 | 2.14% [1.96%, 2.32%] | 0.59% | ×3.64 | -0.31 | 0 | 0.0000 | 0.540 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_2 [share 20%, its own devices] | 100 | 5,941 | 11.13% [10.26%, 12.08%] | 3.05% | ×3.64 | +9.01 | 0 | 0.0000 | 0.584 | yes | not applicable | 99.88, 100.09 |
| c3_validators__v3__R100 | validator_2 [other keys' devices] | 100 | 24,940 | 0.00% [0.00%, 0.00%] | 0.00% | ×— | -2.53 | 0 | 0.0000 | — | no | not applicable | 99.88, 100.09 |
| c3_volume__v0__R1 | observer | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R1 | observer_typed | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R1 | first_hop | 100 | 402,940 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 402940 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R1 | cred_processor [all records] | 100 | 342,499 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 342499 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | not applicable | 1.01, 0.00 |
| c3_volume__v0__R1 | gatekeeper | 100 | 60,441 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 60441 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R1 | combined | 100 | 402,940 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 402940 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R1 | content_server | 100 | 40,294 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 40294 | 1.0000 | — | no | not applicable | 1.01, 0.00 |
| c3_volume__v0__R1 | validator | 100 | 20,147 | 100.00% [100.00%, 100.00%] | 100.00% | ×1.00 | +0.00 | 20147 | 1.0000 | — | no | 99.87% | 1.01, 0.00 |
| c3_volume__v0__R100 | observer | 100 | 30,881 | 4.47% [4.29%, 4.65%] | 1.11% | ×4.05 | +0.00 | 0 | 0.0000 | 0.551 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v0__R100 | observer_typed | 100 | 30,881 | 4.52% [4.32%, 4.73%] | 1.12% | ×4.04 | +0.05 | 0 | 0.0000 | 0.550 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v0__R100 | first_hop | 100 | 617,620 | 4.48% [4.31%, 4.67%] | 1.11% | ×4.05 | +0.01 | 0 | 0.0000 | 0.551 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v0__R100 | cred_processor [all records] | 100 | 524,977 | 4.47% [4.30%, 4.64%] | 1.11% | ×4.04 | -0.00 | 0 | 0.0000 | 0.551 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v0__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 4.46% [4.29%, 4.64%] | 1.11% | ×4.04 | -0.01 | 0 | 0.0000 | 0.550 | yes | not applicable | 99.87, 0.00 |
| c3_volume__v0__R100 | gatekeeper | 100 | 92,643 | 4.47% [4.30%, 4.65%] | 1.11% | ×4.05 | +0.00 | 0 | 0.0000 | 0.549 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v0__R100 | combined | 100 | 617,620 | 4.56% [4.41%, 4.74%] | 1.11% | ×4.12 | +0.09 | 0 | 0.0000 | 0.555 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v0__R100 | content_server | 100 | 61,762 | 5.37% [5.19%, 5.53%] | 1.13% | ×4.74 | +0.89 | 0 | 0.0000 | 0.567 | yes | not applicable | 99.87, 0.00 |
| c3_volume__v0__R100 | validator | 100 | 30,881 | 5.04% [4.83%, 5.24%] | 1.19% | ×4.25 | +0.57 | 0 | 0.0000 | 0.560 | yes | 10.61% | 99.87, 0.00 |
| c3_volume__v10__R1 | observer | 100 | 20,147 | 27.65% [26.81%, 28.49%] | 10.24% | ×2.70 | +0.00 | 545 | 0.0271 | 0.602 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R1 | observer_typed | 100 | 20,147 | 27.66% [26.81%, 28.49%] | 10.36% | ×2.67 | +0.01 | 609 | 0.0302 | 0.600 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R1 | first_hop | 100 | 402,940 | 27.62% [26.77%, 28.44%] | 10.24% | ×2.70 | -0.03 | 10761 | 0.0267 | 0.602 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R1 | cred_processor [all records] | 100 | 342,499 | 27.63% [26.76%, 28.45%] | 10.24% | ×2.70 | -0.02 | 8953 | 0.0261 | 0.602 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 27.48% [26.67%, 28.33%] | 10.24% | ×2.68 | -0.16 | 423 | 0.0210 | 0.604 | yes | not applicable | 1.01, 9.96 |
| c3_volume__v10__R1 | gatekeeper | 100 | 60,441 | 27.74% [26.90%, 28.54%] | 10.24% | ×2.71 | +0.09 | 1553 | 0.0257 | 0.600 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R1 | combined | 100 | 402,940 | 28.00% [27.16%, 28.84%] | 10.27% | ×2.73 | +0.35 | 13827 | 0.0343 | 0.604 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R1 | content_server | 100 | 40,294 | 31.41% [30.58%, 32.23%] | 10.47% | ×3.00 | +3.77 | 4419 | 0.1097 | 0.612 | yes | not applicable | 1.01, 9.96 |
| c3_volume__v10__R1 | validator | 100 | 20,147 | 29.84% [28.97%, 30.73%] | 10.95% | ×2.72 | +2.19 | 955 | 0.0474 | 0.602 | yes | 63.47% | 1.01, 9.96 |
| c3_volume__v10__R100 | observer | 100 | 30,881 | 4.08% [3.86%, 4.28%] | 1.01% | ×4.05 | +0.00 | 0 | 0.0000 | 0.555 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v10__R100 | observer_typed | 100 | 30,881 | 4.14% [3.92%, 4.36%] | 1.02% | ×4.06 | +0.06 | 0 | 0.0000 | 0.552 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v10__R100 | first_hop | 100 | 617,620 | 4.10% [3.89%, 4.32%] | 1.01% | ×4.07 | +0.02 | 0 | 0.0000 | 0.554 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v10__R100 | cred_processor [all records] | 100 | 524,977 | 4.09% [3.87%, 4.29%] | 1.01% | ×4.06 | +0.01 | 0 | 0.0000 | 0.554 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v10__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 4.07% [3.86%, 4.28%] | 1.01% | ×4.05 | -0.01 | 0 | 0.0000 | 0.554 | yes | not applicable | 99.87, 10.09 |
| c3_volume__v10__R100 | gatekeeper | 100 | 92,643 | 4.09% [3.89%, 4.32%] | 1.01% | ×4.07 | +0.02 | 0 | 0.0000 | 0.551 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v10__R100 | combined | 100 | 617,620 | 4.18% [3.98%, 4.37%] | 1.01% | ×4.14 | +0.10 | 0 | 0.0000 | 0.557 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v10__R100 | content_server | 100 | 61,762 | 4.96% [4.77%, 5.15%] | 1.03% | ×4.82 | +0.89 | 0 | 0.0000 | 0.564 | yes | not applicable | 99.87, 10.09 |
| c3_volume__v10__R100 | validator | 100 | 30,881 | 4.66% [4.47%, 4.85%] | 1.08% | ×4.31 | +0.58 | 0 | 0.0000 | 0.556 | yes | 9.65% | 99.87, 10.09 |
| c3_volume__v50__R1 | observer | 100 | 20,147 | 8.60% [8.02%, 9.21%] | 2.21% | ×3.90 | +0.00 | 9 | 0.0004 | 0.551 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R1 | observer_typed | 100 | 20,147 | 8.58% [7.98%, 9.20%] | 2.23% | ×3.84 | -0.02 | 9 | 0.0004 | 0.555 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R1 | first_hop | 100 | 402,940 | 8.56% [8.01%, 9.18%] | 2.21% | ×3.88 | -0.03 | 199 | 0.0005 | 0.551 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R1 | cred_processor [all records] | 100 | 342,499 | 8.58% [8.04%, 9.22%] | 2.21% | ×3.89 | -0.01 | 169 | 0.0005 | 0.551 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R1 | cred_processor [C's own transactions] | 100 | 20,147 | 8.57% [7.98%, 9.19%] | 2.21% | ×3.88 | -0.02 | 9 | 0.0004 | 0.552 | yes | not applicable | 1.01, 49.85 |
| c3_volume__v50__R1 | gatekeeper | 100 | 60,441 | 8.48% [7.89%, 9.07%] | 2.21% | ×3.84 | -0.12 | 39 | 0.0006 | 0.556 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R1 | combined | 100 | 402,940 | 8.68% [8.11%, 9.28%] | 2.21% | ×3.93 | +0.08 | 0 | 0.0000 | 0.556 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R1 | content_server | 100 | 40,294 | 9.89% [9.40%, 10.39%] | 2.26% | ×4.39 | +1.30 | 0 | 0.0000 | 0.579 | yes | not applicable | 1.01, 49.85 |
| c3_volume__v50__R1 | validator | 100 | 20,147 | 9.18% [8.61%, 9.75%] | 2.36% | ×3.89 | +0.59 | 7 | 0.0003 | 0.559 | yes | 20.53% | 1.01, 49.85 |
| c3_volume__v50__R100 | observer | 100 | 30,881 | 3.22% [2.99%, 3.45%] | 0.73% | ×4.38 | +0.00 | 0 | 0.0000 | 0.541 | yes | 7.09% | 99.87, 50.17 |
| c3_volume__v50__R100 | observer_typed | 100 | 30,881 | 3.21% [2.97%, 3.47%] | 0.74% | ×4.32 | -0.01 | 0 | 0.0000 | 0.544 | yes | 7.09% | 99.87, 50.17 |
| c3_volume__v50__R100 | first_hop | 100 | 617,620 | 3.23% [2.99%, 3.47%] | 0.73% | ×4.39 | +0.01 | 0 | 0.0000 | 0.540 | yes | 7.09% | 99.87, 50.17 |
| c3_volume__v50__R100 | cred_processor [all records] | 100 | 524,977 | 3.22% [2.98%, 3.46%] | 0.73% | ×4.38 | -0.00 | 0 | 0.0000 | 0.540 | yes | 7.09% | 99.87, 50.17 |
| c3_volume__v50__R100 | cred_processor [C's own transactions] | 100 | 30,881 | 3.20% [2.97%, 3.45%] | 0.73% | ×4.36 | -0.01 | 0 | 0.0000 | 0.541 | yes | not applicable | 99.87, 50.17 |
| c3_volume__v50__R100 | gatekeeper | 100 | 92,643 | 3.21% [2.98%, 3.45%] | 0.73% | ×4.38 | -0.00 | 0 | 0.0000 | 0.539 | yes | 7.09% | 99.87, 50.17 |
| c3_volume__v50__R100 | combined | 100 | 617,620 | 3.29% [3.06%, 3.51%] | 0.74% | ×4.47 | +0.07 | 0 | 0.0000 | 0.543 | yes | 7.09% | 99.87, 50.17 |
| c3_volume__v50__R100 | content_server | 100 | 61,762 | 3.88% [3.68%, 4.10%] | 0.75% | ×5.17 | +0.67 | 0 | 0.0000 | 0.553 | yes | not applicable | 99.87, 50.17 |
| c3_volume__v50__R100 | validator | 100 | 30,881 | 3.67% [3.47%, 3.88%] | 0.79% | ×4.66 | +0.45 | 0 | 0.0000 | 0.541 | yes | 7.09% | 99.87, 50.17 |

## Spread of the posterior and calibration

Entropy and min-entropy in bits at the calibrated temperature; the effective anonymity set is 2 to the entropy. Devices: the naming rate over true devices with at least 10 records (median, 90th percentile, and the worst-off device with its records). Sampling: the calibration error a perfectly calibrated attacker would reach at the 99th percentile by sampling alone, at the same confidences. Flag: the calibration error is above that and exceeds both 2 points and a quarter of the larger of the accuracy and the mean confidence.

| File | Vantage | Entropy | Effective set | Min-entropy | Top-1 | Top-5 | Top-10 | Devices: median, p90, worst (records) | Calibration error | Sampling | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| c3_coalition__all__R1 | validator_with_node [all records] | 5.73 | 53.4 | 4.28 | 4.94% | 20.23% | 34.48% | 4.52%, 6.90%, 9.77% (4320) | 0.34% | 0.14% |  |
| c3_coalition__all__R1 | validator_with_node [C] | 5.74 | 53.8 | 4.29 | 7.51% | 25.39% | 39.99% | 5.66%, 13.86%, 30.48% (210) | 2.28% | 0.61% | badly miscalibrated |
| c3_coalition__all__R1 | validator_with_node [gatekeeper] | 5.72 | 53.0 | 4.27 | 5.11% | 20.72% | 34.99% | 5.09%, 7.51%, 9.72% (648) | 0.28% | 0.36% |  |
| c3_coalition__all__R1 | validator_with_node [F or I] | 5.92 | 60.8 | 4.82 | 5.12% | 20.03% | 34.43% | 5.00%, 7.13%, 9.82% (438) | 1.52% | 0.38% |  |
| c3_coalition__all__R1 | validator_with_node [relay only] | 5.75 | 53.9 | 4.29 | 4.71% | 19.78% | 33.92% | 4.27%, 7.12%, 9.93% (886) | 0.56% | 0.32% |  |
| c3_coalition__all__R1 | validator_with_node [no role] | 5.75 | 53.8 | 4.29 | 4.68% | 19.79% | 34.01% | 4.19%, 7.22%, 9.80% (2256) | 0.59% | 0.20% |  |
| c3_coalition__all__R1 | first_relay_with_destination [credential path, A with C] | 0.27 | 1.3 | 0.16 | 90.54% | 100.00% | 100.00% | 90.62%, 92.06%, 93.78% (193) | 0.57% | 0.47% |  |
| c3_coalition__all__R1 | first_relay_with_destination [F content path, D with F] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | first_relay_with_destination [I content path, G with I] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | first_relays_2 [all records] | 5.95 | 61.8 | 4.58 | 4.73% | 18.65% | 32.84% | 4.27%, 7.22%, 11.32% (212) | 0.52% | 0.57% |  |
| c3_coalition__all__R1 | first_relays_2 [none held] | 5.95 | 61.8 | 4.58 | 4.70% | 18.69% | 32.82% | 4.40%, 8.11%, 12.67% (150) | 0.56% | 0.67% |  |
| c3_coalition__all__R1 | first_relays_2 [one held] | 5.95 | 61.9 | 4.59 | 4.74% | 18.69% | 33.04% | 4.08%, 8.67%, 13.04% (46) | 0.72% | 1.07% |  |
| c3_coalition__all__R1 | first_relays_2 [two held] | 5.94 | 61.7 | 4.59 | 5.79% | 16.40% | 30.55% | 0.00%, 16.08%, 23.08% (13) | 3.54% | 4.42% |  |
| c3_coalition__all__R1 | first_relays_3 [all records] | 5.95 | 61.8 | 4.58 | 4.63% | 18.57% | 32.70% | 4.15%, 7.22%, 10.85% (212) | 0.58% | 0.55% |  |
| c3_coalition__all__R1 | first_relays_3 [none held] | 5.95 | 61.8 | 4.58 | 4.74% | 18.66% | 32.19% | 4.51%, 7.54%, 12.21% (131) | 0.71% | 0.75% |  |
| c3_coalition__all__R1 | first_relays_3 [one held] | 5.95 | 61.8 | 4.58 | 4.37% | 18.38% | 33.66% | 4.05%, 7.92%, 12.90% (62) | 0.41% | 0.92% |  |
| c3_coalition__all__R1 | first_relays_3 [two held] | 5.76 | 54.9 | 4.22 | 5.08% | 19.01% | 31.93% | 3.96%, 10.05%, 20.00% (10) | 1.44% | 3.03% |  |
| c3_coalition__all__R1 | first_relays_3 [three held] | 5.96 | 62.2 | 4.56 | 5.56% | 16.67% | 27.78% | — | 9.04% | 19.53% |  |
| c3_coalition__all__R1 | first_relays_6 [all records] | 5.95 | 61.8 | 4.58 | 4.66% | 18.47% | 32.83% | 4.15%, 7.45%, 10.38% (212) | 0.52% | 0.57% |  |
| c3_coalition__all__R1 | first_relays_6 [none held] | 5.95 | 61.7 | 4.58 | 4.72% | 18.07% | 32.47% | 4.55%, 7.96%, 11.11% (72) | 0.77% | 1.00% |  |
| c3_coalition__all__R1 | first_relays_6 [one held] | 5.95 | 61.8 | 4.58 | 4.68% | 19.05% | 33.10% | 4.49%, 7.74%, 11.11% (99) | 0.65% | 0.79% |  |
| c3_coalition__all__R1 | first_relays_6 [two held] | 5.95 | 61.7 | 4.59 | 4.65% | 17.86% | 32.69% | 4.88%, 9.30%, 11.11% (27) | 0.98% | 1.30% |  |
| c3_coalition__all__R1 | first_relays_6 [three held] | 5.77 | 55.2 | 4.23 | 3.26% | 16.85% | 33.70% | 0.00%, 6.76%, 7.14% (14) | 2.90% | 4.49% |  |
| c3_coalition__all__R1 | second_relays_2 [all records] | 5.95 | 61.8 | 4.58 | 4.65% | 18.69% | 32.94% | 4.23%, 7.16%, 11.79% (212) | 0.47% | 0.53% |  |
| c3_coalition__all__R1 | second_relays_2 [none held] | 5.95 | 61.8 | 4.58 | 4.52% | 18.52% | 32.64% | 4.22%, 7.80%, 11.33% (150) | 0.36% | 0.66% |  |
| c3_coalition__all__R1 | second_relays_2 [one held] | 5.77 | 55.2 | 4.22 | 5.02% | 19.11% | 34.01% | 4.76%, 8.73%, 15.38% (52) | 1.32% | 1.22% |  |
| c3_coalition__all__R1 | second_relays_2 [two held] | 5.94 | 61.6 | 4.58 | 4.90% | 19.02% | 30.89% | 0.00%, 19.82%, 23.08% (13) | 1.85% | 3.45% |  |
| c3_coalition__all__R1 | second_relays_2 [three held] | 5.83 | 57.3 | 4.34 | 4.17% | 29.17% | 37.50% | — | 8.38% | 17.39% |  |
| c3_coalition__all__R1 | second_relays_3 [all records] | 5.95 | 61.8 | 4.58 | 4.57% | 18.86% | 32.99% | 4.27%, 7.13%, 10.85% (212) | 0.45% | 0.55% |  |
| c3_coalition__all__R1 | second_relays_3 [none held] | 5.95 | 61.8 | 4.58 | 4.61% | 18.60% | 33.25% | 4.70%, 7.16%, 8.96% (134) | 0.53% | 0.72% |  |
| c3_coalition__all__R1 | second_relays_3 [one held] | 5.95 | 61.8 | 4.58 | 4.56% | 19.32% | 32.57% | 3.85%, 7.96%, 17.28% (81) | 0.47% | 0.95% |  |
| c3_coalition__all__R1 | second_relays_3 [two held] | 5.78 | 55.5 | 4.23 | 4.19% | 19.23% | 32.59% | 3.33%, 9.09%, 28.57% (14) | 2.11% | 2.55% |  |
| c3_coalition__all__R1 | second_relays_3 [three held] | 5.94 | 61.4 | 4.55 | 3.28% | 16.39% | 31.15% | — | 5.61% | 11.73% |  |
| c3_coalition__all__R1 | second_relays_6 [all records] | 5.94 | 61.5 | 4.57 | 4.64% | 19.08% | 33.07% | 4.04%, 7.48%, 10.05% (219) | 0.53% | 0.56% |  |
| c3_coalition__all__R1 | second_relays_6 [none held] | 5.94 | 61.5 | 4.57 | 4.54% | 18.56% | 32.08% | 4.20%, 8.19%, 14.06% (64) | 0.59% | 0.96% |  |
| c3_coalition__all__R1 | second_relays_6 [one held] | 5.76 | 54.9 | 4.22 | 4.75% | 19.30% | 33.80% | 4.12%, 7.60%, 12.50% (144) | 1.40% | 0.98% |  |
| c3_coalition__all__R1 | second_relays_6 [two held] | 5.59 | 48.3 | 3.86 | 4.54% | 19.56% | 33.19% | 3.85%, 8.48%, 11.76% (51) | 2.55% | 1.58% | badly miscalibrated |
| c3_coalition__all__R1 | second_relays_6 [three held] | 5.94 | 61.4 | 4.57 | 4.91% | 18.73% | 32.55% | 5.28%, 15.95%, 30.00% (10) | 2.42% | 3.47% |  |
| c3_coalition__all__R1 | gatekeepers_2 | 5.94 | 61.7 | 4.58 | 4.62% | 18.55% | 32.89% | 4.15%, 7.66%, 10.29% (204) | 0.47% | 0.58% |  |
| c3_coalition__all__R1 | gatekeepers_3 | 5.94 | 61.6 | 4.58 | 4.57% | 18.54% | 32.87% | 4.19%, 7.62%, 10.50% (219) | 0.50% | 0.55% |  |
| c3_coalition__all__R1 | f_with_i | 5.83 | 56.9 | 4.26 | 5.68% | 21.70% | 37.25% | 5.35%, 8.98%, 10.96% (219) | 0.49% | 0.60% |  |
| c3_coalition__all__R1 | nodes_1 [all records] | 5.95 | 61.9 | 4.58 | 4.65% | 18.72% | 33.01% | 4.39%, 7.22%, 9.43% (212) | 0.56% | 0.54% |  |
| c3_coalition__all__R1 | nodes_1 [destination only] | 5.78 | 55.6 | 4.21 | 5.24% | 20.25% | 34.25% | 4.83%, 10.03%, 16.67% (18) | 2.00% | 1.86% | badly miscalibrated |
| c3_coalition__all__R1 | nodes_1 [timing roles only] | 5.95 | 61.8 | 4.59 | 4.67% | 18.71% | 33.07% | 4.29%, 8.25%, 9.78% (276) | 0.76% | 0.94% |  |
| c3_coalition__all__R1 | nodes_1 [no role] | 5.95 | 61.8 | 4.58 | 4.50% | 18.40% | 32.71% | 4.14%, 7.35%, 11.61% (112) | 0.58% | 0.73% |  |
| c3_coalition__all__R1 | nodes_2 [all records] | 5.80 | 60.3 | 4.46 | 6.77% | 20.99% | 34.83% | 6.35%, 10.03%, 12.74% (212) | 0.48% | 0.56% |  |
| c3_coalition__all__R1 | nodes_2 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (18) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | nodes_2 [credential path held at both ends] | 0.33 | 1.4 | 0.22 | 88.17% | 100.00% | 100.00% | — | 2.36% | 8.01% |  |
| c3_coalition__all__R1 | nodes_2 [destination and second relay] | 1.36 | 2.8 | 0.98 | 54.96% | 99.17% | 100.00% | 71.43%, 79.74%, 81.82% (11) | 5.85% | 11.35% |  |
| c3_coalition__all__R1 | nodes_2 [destination only] | 5.76 | 55.2 | 4.18 | 5.09% | 20.20% | 34.66% | 4.26%, 9.76%, 15.22% (46) | 1.60% | 1.51% |  |
| c3_coalition__all__R1 | nodes_2 [timing roles only] | 5.95 | 61.8 | 4.58 | 4.78% | 18.60% | 33.16% | 4.78%, 7.36%, 13.04% (92) | 0.81% | 0.76% |  |
| c3_coalition__all__R1 | nodes_2 [no role] | 5.95 | 61.8 | 4.58 | 4.53% | 18.22% | 31.42% | 3.83%, 8.96%, 12.70% (63) | 0.83% | 1.22% |  |
| c3_coalition__all__R1 | nodes_3 [all records] | 5.55 | 57.4 | 4.26 | 10.25% | 24.91% | 38.18% | 9.74%, 13.56%, 18.87% (212) | 0.49% | 0.63% |  |
| c3_coalition__all__R1 | nodes_3 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (13) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | nodes_3 [credential path held at both ends] | 0.21 | 1.2 | 0.12 | 94.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (11) | 2.45% | 3.79% |  |
| c3_coalition__all__R1 | nodes_3 [destination and second relay] | 1.33 | 2.8 | 0.90 | 54.90% | 99.82% | 100.00% | 54.45%, 65.36%, 84.62% (13) | 5.03% | 7.49% |  |
| c3_coalition__all__R1 | nodes_3 [destination only] | 5.94 | 61.8 | 4.52 | 4.73% | 19.61% | 33.78% | 4.44%, 8.49%, 19.05% (21) | 0.69% | 1.21% |  |
| c3_coalition__all__R1 | nodes_3 [timing roles only] | 5.94 | 61.7 | 4.58 | 4.64% | 18.81% | 33.24% | 4.02%, 7.78%, 12.24% (98) | 0.62% | 0.70% |  |
| c3_coalition__all__R1 | nodes_3 [no role] | 5.95 | 61.8 | 4.58 | 4.55% | 19.26% | 33.16% | 4.05%, 7.69%, 17.50% (40) | 1.09% | 1.73% |  |
| c3_coalition__all__R1 | nodes_4 [all records] | 5.17 | 53.0 | 3.95 | 16.04% | 30.71% | 43.02% | 15.85%, 20.39%, 26.51% (215) | 0.61% | 0.59% |  |
| c3_coalition__all__R1 | nodes_4 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (20) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | nodes_4 [credential path held at both ends] | 0.30 | 1.3 | 0.19 | 89.09% | 100.00% | 100.00% | 90.00%, 98.10%, 100.00% (12) | 1.38% | 2.98% |  |
| c3_coalition__all__R1 | nodes_4 [destination and second relay] | 1.37 | 2.9 | 0.94 | 58.37% | 99.33% | 100.00% | 59.17%, 72.79%, 84.00% (25) | 5.45% | 5.42% |  |
| c3_coalition__all__R1 | nodes_4 [destination only] | 5.93 | 61.6 | 4.51 | 5.06% | 19.36% | 33.42% | 4.55%, 8.96%, 18.52% (27) | 0.86% | 1.13% |  |
| c3_coalition__all__R1 | nodes_4 [timing roles only] | 5.94 | 61.5 | 4.57 | 4.92% | 19.18% | 33.70% | 4.39%, 8.39%, 11.89% (143) | 0.93% | 0.80% |  |
| c3_coalition__all__R1 | nodes_4 [no role] | 5.94 | 61.5 | 4.57 | 4.03% | 18.27% | 31.55% | 3.85%, 9.00%, 15.79% (19) | 1.77% | 2.82% |  |
| c3_coalition__all__R1 | nodes_5 [all records] | 4.66 | 47.3 | 3.55 | 23.21% | 38.03% | 49.28% | 23.77%, 28.10%, 30.57% (193) | 0.64% | 0.55% |  |
| c3_coalition__all__R1 | nodes_5 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (19) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | nodes_5 [credential path held at both ends] | 0.29 | 1.3 | 0.18 | 89.77% | 100.00% | 100.00% | 91.67%, 100.00%, 100.00% (14) | 0.86% | 2.44% |  |
| c3_coalition__all__R1 | nodes_5 [destination and second relay] | 1.30 | 2.8 | 0.89 | 58.49% | 99.62% | 100.00% | 56.82%, 68.89%, 75.00% (12) | 3.30% | 4.25% |  |
| c3_coalition__all__R1 | nodes_5 [destination only] | 5.92 | 61.1 | 4.49 | 4.91% | 19.69% | 34.24% | 4.67%, 8.44%, 12.31% (65) | 1.20% | 1.11% |  |
| c3_coalition__all__R1 | nodes_5 [timing roles only] | 5.93 | 61.4 | 4.56 | 4.47% | 18.73% | 33.44% | 4.49%, 7.10%, 10.53% (133) | 0.72% | 0.81% |  |
| c3_coalition__all__R1 | nodes_5 [no role] | 5.77 | 55.1 | 4.24 | 5.66% | 21.34% | 35.73% | 4.73%, 10.05%, 33.33% (12) | 1.85% | 4.47% |  |
| c3_coalition__all__R1 | nodes_6 [all records] | 4.13 | 41.5 | 3.14 | 31.29% | 45.67% | 55.61% | 31.50%, 34.88%, 39.74% (385) | 0.35% | 0.53% |  |
| c3_coalition__all__R1 | nodes_6 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (33) | 0.00% | 0.00% |  |
| c3_coalition__all__R1 | nodes_6 [credential path held at both ends] | 0.31 | 1.3 | 0.20 | 90.38% | 100.00% | 100.00% | 91.24%, 100.00%, 100.00% (10) | 1.95% | 2.06% |  |
| c3_coalition__all__R1 | nodes_6 [destination and second relay] | 1.30 | 2.7 | 0.88 | 59.19% | 99.28% | 100.00% | 58.70%, 68.13%, 78.95% (19) | 2.81% | 3.55% |  |
| c3_coalition__all__R1 | nodes_6 [destination only] | 5.92 | 60.9 | 4.48 | 5.30% | 19.70% | 34.05% | 5.05%, 9.87%, 14.89% (47) | 0.91% | 1.18% |  |
| c3_coalition__all__R1 | nodes_6 [timing roles only] | 5.93 | 61.3 | 4.56 | 4.56% | 18.83% | 33.67% | 3.97%, 7.66%, 10.00% (80) | 0.76% | 0.87% |  |
| c3_coalition__all__R1 | nodes_6 [no role] | 5.72 | 53.3 | 4.13 | 5.07% | 15.94% | 34.78% | 5.00%, 9.00%, 10.00% (10) | 5.76% | 7.87% |  |
| c3_coalition__all__R100 | validator_with_node [all records] | 6.73 | 106.6 | 5.12 | 2.85% | 11.39% | 20.11% | 2.60%, 4.84%, 9.55% (3580) | 0.29% | 0.09% |  |
| c3_coalition__all__R100 | validator_with_node [C] | 6.74 | 107.3 | 5.13 | 4.71% | 16.83% | 26.34% | 4.54%, 7.46%, 12.29% (179) | 1.81% | 0.36% |  |
| c3_coalition__all__R100 | validator_with_node [gatekeeper] | 6.72 | 105.9 | 5.11 | 2.91% | 11.73% | 20.50% | 2.73%, 4.73%, 8.19% (537) | 0.16% | 0.22% |  |
| c3_coalition__all__R100 | validator_with_node [F or I] | 6.92 | 121.7 | 5.73 | 2.91% | 11.49% | 20.19% | 2.68%, 4.74%, 9.50% (358) | 1.00% | 0.21% |  |
| c3_coalition__all__R100 | validator_with_node [relay only] | 6.74 | 107.4 | 5.13 | 2.69% | 10.95% | 19.57% | 2.41%, 5.12%, 7.87% (712) | 0.48% | 0.19% |  |
| c3_coalition__all__R100 | validator_with_node [no role] | 6.74 | 107.4 | 5.13 | 2.69% | 10.90% | 19.57% | 2.41%, 5.01%, 10.37% (1794) | 0.47% | 0.12% |  |
| c3_coalition__all__R100 | first_relay_with_destination [credential path, A with C] | 0.51 | 1.5 | 0.32 | 82.42% | 99.99% | 99.99% | 82.13%, 85.99%, 91.28% (172) | 0.95% | 0.60% |  |
| c3_coalition__all__R100 | first_relay_with_destination [F content path, D with F] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (146) | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | first_relay_with_destination [I content path, G with I] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (146) | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | first_relays_2 [all records] | 6.95 | 123.7 | 5.45 | 2.46% | 10.58% | 18.72% | 2.05%, 4.93%, 11.43% (175) | 0.23% | 0.34% |  |
| c3_coalition__all__R100 | first_relays_2 [none held] | 6.95 | 123.7 | 5.45 | 2.49% | 10.58% | 18.45% | 2.04%, 5.12%, 10.34% (87) | 0.23% | 0.38% |  |
| c3_coalition__all__R100 | first_relays_2 [one held] | 6.77 | 110.4 | 5.06 | 2.42% | 10.63% | 19.56% | 2.13%, 5.88%, 14.89% (47) | 0.94% | 0.75% |  |
| c3_coalition__all__R100 | first_relays_2 [two held] | 6.77 | 109.8 | 5.06 | 1.72% | 9.89% | 16.99% | — | 2.38% | 3.38% |  |
| c3_coalition__all__R100 | first_relays_3 [all records] | 6.95 | 123.7 | 5.45 | 2.44% | 10.60% | 18.69% | 2.05%, 4.97%, 12.00% (175) | 0.20% | 0.34% |  |
| c3_coalition__all__R100 | first_relays_3 [none held] | 6.95 | 123.7 | 5.45 | 2.44% | 10.61% | 18.92% | 1.94%, 5.21%, 13.08% (107) | 0.23% | 0.48% |  |
| c3_coalition__all__R100 | first_relays_3 [one held] | 6.95 | 123.8 | 5.45 | 2.41% | 10.54% | 18.42% | 1.87%, 6.19%, 12.90% (62) | 0.28% | 0.56% |  |
| c3_coalition__all__R100 | first_relays_3 [two held] | 6.95 | 123.9 | 5.45 | 2.81% | 10.96% | 18.00% | 0.00%, 9.36%, 10.00% (10) | 1.11% | 1.77% |  |
| c3_coalition__all__R100 | first_relays_3 [three held] | 6.81 | 113.1 | 5.23 | 0.00% | 0.00% | 0.00% | — | 2.88% | 12.41% |  |
| c3_coalition__all__R100 | first_relays_6 [all records] | 6.95 | 123.6 | 5.45 | 2.46% | 10.60% | 18.74% | 2.05%, 4.97%, 10.86% (175) | 0.16% | 0.31% |  |
| c3_coalition__all__R100 | first_relays_6 [none held] | 6.95 | 123.7 | 5.45 | 2.43% | 10.27% | 18.17% | 2.00%, 5.94%, 17.65% (34) | 0.46% | 0.60% |  |
| c3_coalition__all__R100 | first_relays_6 [one held] | 6.95 | 123.6 | 5.45 | 2.51% | 10.79% | 18.91% | 2.19%, 5.15%, 11.25% (80) | 0.36% | 0.48% |  |
| c3_coalition__all__R100 | first_relays_6 [two held] | 6.95 | 123.7 | 5.45 | 2.33% | 10.56% | 18.94% | 0.00%, 7.02%, 16.13% (31) | 0.53% | 0.75% |  |
| c3_coalition__all__R100 | first_relays_6 [three held] | 6.60 | 97.2 | 4.69 | 2.88% | 11.71% | 22.07% | — | 2.05% | 3.20% |  |
| c3_coalition__all__R100 | second_relays_2 [all records] | 6.95 | 123.7 | 5.45 | 2.46% | 10.56% | 18.89% | 2.08%, 5.04%, 10.86% (175) | 0.22% | 0.32% |  |
| c3_coalition__all__R100 | second_relays_2 [none held] | 6.95 | 123.7 | 5.45 | 2.47% | 10.47% | 18.74% | 1.90%, 5.35%, 9.60% (125) | 0.26% | 0.44% |  |
| c3_coalition__all__R100 | second_relays_2 [one held] | 6.77 | 110.3 | 5.06 | 2.47% | 10.69% | 19.17% | 0.00%, 7.23%, 17.78% (45) | 0.91% | 0.84% |  |
| c3_coalition__all__R100 | second_relays_2 [two held] | 6.78 | 110.5 | 5.08 | 2.32% | 12.05% | 20.39% | 5.00%, 9.00%, 10.00% (10) | 1.11% | 2.29% |  |
| c3_coalition__all__R100 | second_relays_2 [three held] | 6.27 | 81.7 | 4.18 | 0.00% | 9.09% | 15.15% | — | 6.64% | 17.47% |  |
| c3_coalition__all__R100 | second_relays_3 [all records] | 6.95 | 123.6 | 5.45 | 2.56% | 10.56% | 18.78% | 2.27%, 5.06%, 10.86% (175) | 0.30% | 0.35% |  |
| c3_coalition__all__R100 | second_relays_3 [none held] | 6.95 | 123.6 | 5.45 | 2.60% | 10.77% | 19.08% | 2.12%, 5.64%, 9.78% (92) | 0.42% | 0.44% |  |
| c3_coalition__all__R100 | second_relays_3 [one held] | 6.95 | 123.6 | 5.45 | 2.42% | 10.10% | 18.21% | 1.98%, 5.71%, 12.82% (39) | 0.42% | 0.64% |  |
| c3_coalition__all__R100 | second_relays_3 [two held] | 6.77 | 110.4 | 5.06 | 2.91% | 10.69% | 18.97% | 0.00%, 9.82%, 20.00% (10) | 1.23% | 1.62% |  |
| c3_coalition__all__R100 | second_relays_3 [three held] | 6.94 | 123.2 | 5.45 | 2.11% | 13.68% | 15.79% | — | 3.51% | 7.21% |  |
| c3_coalition__all__R100 | second_relays_6 [all records] | 6.94 | 123.1 | 5.44 | 2.56% | 10.58% | 18.85% | 2.19%, 4.94%, 11.43% (175) | 0.23% | 0.36% |  |
| c3_coalition__all__R100 | second_relays_6 [none held] | 6.94 | 123.1 | 5.44 | 2.37% | 9.79% | 17.96% | 1.89%, 5.83%, 13.24% (68) | 0.14% | 0.60% |  |
| c3_coalition__all__R100 | second_relays_6 [one held] | 6.94 | 123.1 | 5.44 | 2.70% | 10.87% | 18.70% | 1.90%, 6.40%, 10.14% (69) | 0.41% | 0.51% |  |
| c3_coalition__all__R100 | second_relays_6 [two held] | 6.58 | 96.2 | 4.65 | 2.70% | 11.26% | 20.74% | 0.00%, 7.55%, 15.38% (13) | 1.38% | 1.08% |  |
| c3_coalition__all__R100 | second_relays_6 [three held] | 6.59 | 96.5 | 4.66 | 1.88% | 11.06% | 19.65% | 0.00%, 0.00%, 0.00% (10) | 2.16% | 2.75% |  |
| c3_coalition__all__R100 | gatekeepers_2 | 6.95 | 123.4 | 5.45 | 2.45% | 10.54% | 18.72% | 2.11%, 4.93%, 10.86% (175) | 0.24% | 0.33% |  |
| c3_coalition__all__R100 | gatekeepers_3 | 6.94 | 123.3 | 5.44 | 2.45% | 10.53% | 18.55% | 2.06%, 4.94%, 10.86% (175) | 0.34% | 0.36% |  |
| c3_coalition__all__R100 | f_with_i | 6.83 | 113.7 | 5.11 | 3.00% | 12.43% | 21.70% | 2.61%, 5.86%, 11.57% (121) | 0.29% | 0.39% |  |
| c3_coalition__all__R100 | nodes_1 [all records] | 6.95 | 123.9 | 5.45 | 2.46% | 10.60% | 18.67% | 2.04%, 5.03%, 8.57% (175) | 0.15% | 0.35% |  |
| c3_coalition__all__R100 | nodes_1 [destination only] | 6.78 | 111.1 | 5.04 | 2.76% | 10.92% | 19.01% | 0.00%, 9.09%, 18.75% (16) | 1.40% | 1.28% |  |
| c3_coalition__all__R100 | nodes_1 [timing roles only] | 6.95 | 123.8 | 5.45 | 2.44% | 10.89% | 18.71% | 1.61%, 6.42%, 12.31% (65) | 0.33% | 0.51% |  |
| c3_coalition__all__R100 | nodes_1 [no role] | 6.95 | 123.7 | 5.45 | 2.41% | 10.29% | 18.58% | 1.52%, 6.04%, 10.45% (67) | 0.23% | 0.49% |  |
| c3_coalition__all__R100 | nodes_2 [all records] | 6.80 | 120.8 | 5.32 | 4.29% | 12.91% | 21.05% | 3.93%, 7.45%, 14.86% (175) | 0.26% | 0.38% |  |
| c3_coalition__all__R100 | nodes_2 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | — | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | nodes_2 [credential path held at both ends] | 0.60 | 1.6 | 0.38 | 81.01% | 100.00% | 100.00% | — | 3.86% | 10.02% |  |
| c3_coalition__all__R100 | nodes_2 [destination and second relay] | 2.07 | 4.6 | 1.46 | 38.60% | 93.33% | 100.00% | — | 7.25% | 11.06% |  |
| c3_coalition__all__R100 | nodes_2 [destination only] | 6.96 | 124.9 | 5.41 | 2.75% | 11.81% | 19.68% | 0.00%, 7.14%, 21.43% (14) | 0.56% | 0.87% |  |
| c3_coalition__all__R100 | nodes_2 [timing roles only] | 6.95 | 123.5 | 5.45 | 2.56% | 10.71% | 18.84% | 2.16%, 5.72%, 14.55% (110) | 0.34% | 0.44% |  |
| c3_coalition__all__R100 | nodes_2 [no role] | 6.95 | 123.8 | 5.46 | 2.35% | 10.11% | 19.12% | 0.00%, 6.25%, 17.24% (29) | 0.43% | 0.71% |  |
| c3_coalition__all__R100 | nodes_3 [all records] | 6.47 | 114.1 | 5.05 | 8.09% | 17.44% | 25.38% | 7.80%, 11.01%, 17.50% (160) | 0.30% | 0.40% |  |
| c3_coalition__all__R100 | nodes_3 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (10) | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | nodes_3 [credential path held at both ends] | 0.50 | 1.5 | 0.31 | 82.40% | 100.00% | 100.00% | — | 2.06% | 4.90% |  |
| c3_coalition__all__R100 | nodes_3 [destination and second relay] | 2.04 | 4.5 | 1.41 | 41.08% | 95.27% | 99.89% | 27.27%, 27.27%, 27.27% (11) | 3.98% | 5.99% |  |
| c3_coalition__all__R100 | nodes_3 [destination only] | 6.95 | 123.9 | 5.39 | 2.61% | 11.19% | 19.86% | 2.44%, 6.35%, 16.67% (36) | 0.67% | 0.69% |  |
| c3_coalition__all__R100 | nodes_3 [timing roles only] | 6.95 | 123.5 | 5.45 | 2.43% | 10.35% | 18.60% | 2.00%, 5.29%, 14.58% (96) | 0.23% | 0.44% |  |
| c3_coalition__all__R100 | nodes_3 [no role] | 6.94 | 123.2 | 5.45 | 2.54% | 10.39% | 19.52% | 0.00%, 7.14%, 23.08% (13) | 0.61% | 0.96% |  |
| c3_coalition__all__R100 | nodes_4 [all records] | 6.05 | 105.3 | 4.69 | 13.02% | 23.42% | 30.85% | 12.85%, 16.72%, 20.95% (148) | 0.62% | 0.42% |  |
| c3_coalition__all__R100 | nodes_4 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (11) | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | nodes_4 [credential path held at both ends] | 0.54 | 1.6 | 0.34 | 83.24% | 100.00% | 100.00% | 80.00%, 80.00%, 80.00% (10) | 1.85% | 3.52% |  |
| c3_coalition__all__R100 | nodes_4 [destination and second relay] | 2.05 | 4.5 | 1.42 | 38.87% | 93.91% | 100.00% | 36.04%, 50.00%, 69.23% (13) | 3.20% | 4.50% |  |
| c3_coalition__all__R100 | nodes_4 [destination only] | 6.94 | 123.2 | 5.36 | 2.78% | 11.29% | 19.80% | 2.50%, 6.38%, 20.37% (54) | 0.55% | 0.72% |  |
| c3_coalition__all__R100 | nodes_4 [timing roles only] | 6.93 | 122.4 | 5.39 | 2.54% | 10.63% | 19.00% | 2.15%, 5.76%, 13.04% (69) | 0.82% | 0.45% |  |
| c3_coalition__all__R100 | nodes_4 [no role] | 6.77 | 110.4 | 5.06 | 2.74% | 11.08% | 17.96% | 0.00%, 9.73%, 18.18% (11) | 1.28% | 1.72% |  |
| c3_coalition__all__R100 | nodes_5 [all records] | 5.51 | 94.5 | 4.26 | 19.50% | 30.93% | 37.97% | 19.11%, 23.80%, 29.75% (121) | 0.44% | 0.45% |  |
| c3_coalition__all__R100 | nodes_5 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (11) | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | nodes_5 [credential path held at both ends] | 0.54 | 1.6 | 0.34 | 82.79% | 100.00% | 100.00% | 83.97%, 100.00%, 100.00% (11) | 1.02% | 2.74% |  |
| c3_coalition__all__R100 | nodes_5 [destination and second relay] | 2.06 | 4.6 | 1.43 | 39.31% | 94.36% | 99.92% | 38.46%, 54.55%, 72.73% (11) | 2.24% | 3.88% |  |
| c3_coalition__all__R100 | nodes_5 [destination only] | 6.92 | 122.1 | 5.33 | 2.72% | 11.29% | 20.46% | 2.50%, 6.78%, 14.29% (42) | 0.57% | 0.74% |  |
| c3_coalition__all__R100 | nodes_5 [timing roles only] | 6.93 | 122.4 | 5.40 | 2.40% | 10.29% | 18.58% | 1.67%, 5.67%, 10.94% (64) | 0.60% | 0.50% |  |
| c3_coalition__all__R100 | nodes_5 [no role] | 6.78 | 110.9 | 5.07 | 2.50% | 11.39% | 19.50% | — | 2.67% | 2.78% |  |
| c3_coalition__all__R100 | nodes_6 [all records] | 4.90 | 82.7 | 3.77 | 26.86% | 39.55% | 45.69% | 26.81%, 31.68%, 38.10% (126) | 0.81% | 0.46% |  |
| c3_coalition__all__R100 | nodes_6 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (30) | 0.00% | 0.00% |  |
| c3_coalition__all__R100 | nodes_6 [credential path held at both ends] | 0.52 | 1.6 | 0.32 | 81.51% | 100.00% | 100.00% | 81.82%, 92.90%, 100.00% (13) | 1.62% | 2.25% |  |
| c3_coalition__all__R100 | nodes_6 [destination and second relay] | 2.02 | 4.5 | 1.39 | 39.32% | 94.69% | 99.94% | 38.46%, 54.77%, 66.67% (18) | 2.57% | 3.15% |  |
| c3_coalition__all__R100 | nodes_6 [destination only] | 6.92 | 122.1 | 5.33 | 2.63% | 11.92% | 20.59% | 2.27%, 6.86%, 13.51% (37) | 0.68% | 0.78% |  |
| c3_coalition__all__R100 | nodes_6 [timing roles only] | 6.92 | 121.6 | 5.36 | 2.46% | 10.46% | 18.62% | 1.71%, 6.30%, 11.59% (69) | 0.99% | 0.52% |  |
| c3_coalition__all__R100 | nodes_6 [no role] | 6.94 | 122.7 | 5.42 | 1.14% | 7.60% | 14.45% | — | 1.90% | 4.02% |  |
| c3_coalition__all__R300 | validator_with_node [all records] | 7.73 | 211.9 | 5.98 | 1.45% | 6.17% | 11.15% | 1.31%, 2.67%, 5.07% (4280) | 0.16% | 0.04% |  |
| c3_coalition__all__R300 | validator_with_node [C] | 7.74 | 213.3 | 5.98 | 2.85% | 11.12% | 18.02% | 2.75%, 4.45%, 6.54% (214) | 1.25% | 0.17% |  |
| c3_coalition__all__R300 | validator_with_node [gatekeeper] | 7.72 | 210.6 | 5.97 | 1.51% | 6.42% | 11.57% | 1.36%, 2.65%, 5.58% (609) | 0.11% | 0.10% |  |
| c3_coalition__all__R300 | validator_with_node [F or I] | 7.91 | 242.3 | 6.64 | 1.47% | 6.26% | 11.20% | 1.33%, 2.68%, 4.67% (428) | 0.45% | 0.09% |  |
| c3_coalition__all__R300 | validator_with_node [relay only] | 7.74 | 213.4 | 5.99 | 1.33% | 5.76% | 10.58% | 1.15%, 2.72%, 5.19% (848) | 0.29% | 0.08% |  |
| c3_coalition__all__R300 | validator_with_node [no role] | 7.74 | 213.5 | 5.99 | 1.34% | 5.74% | 10.56% | 1.15%, 2.65%, 5.21% (2148) | 0.27% | 0.05% |  |
| c3_coalition__all__R300 | first_relay_with_destination [credential path, A with C] | 0.92 | 2.1 | 0.57 | 69.59% | 99.89% | 100.00% | 69.19%, 72.92%, 79.39% (228) | 1.60% | 0.53% |  |
| c3_coalition__all__R300 | first_relay_with_destination [F content path, D with F] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (194) | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | first_relay_with_destination [I content path, G with I] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (194) | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | first_relays_2 [all records] | 7.95 | 246.6 | 6.33 | 1.34% | 5.78% | 10.47% | 1.00%, 3.15%, 6.07% (214) | 0.10% | 0.15% |  |
| c3_coalition__all__R300 | first_relays_2 [none held] | 7.95 | 246.6 | 6.33 | 1.31% | 5.75% | 10.45% | 0.74%, 3.27%, 6.54% (153) | 0.10% | 0.16% |  |
| c3_coalition__all__R300 | first_relays_2 [one held] | 7.95 | 246.6 | 6.33 | 1.37% | 5.82% | 10.46% | 1.25%, 3.85%, 13.16% (38) | 0.19% | 0.30% |  |
| c3_coalition__all__R300 | first_relays_2 [two held] | 7.77 | 219.9 | 5.90 | 2.07% | 6.63% | 11.26% | 0.00%, 0.00%, 0.00% (10) | 1.43% | 1.34% |  |
| c3_coalition__all__R300 | first_relays_3 [all records] | 7.94 | 246.5 | 6.32 | 1.35% | 5.79% | 10.50% | 1.00%, 3.07%, 6.36% (173) | 0.11% | 0.15% |  |
| c3_coalition__all__R300 | first_relays_3 [none held] | 7.94 | 246.5 | 6.33 | 1.34% | 5.71% | 10.40% | 0.97%, 3.25%, 6.80% (103) | 0.14% | 0.17% |  |
| c3_coalition__all__R300 | first_relays_3 [one held] | 7.94 | 246.5 | 6.32 | 1.34% | 5.89% | 10.61% | 1.15%, 3.57%, 6.49% (77) | 0.12% | 0.24% |  |
| c3_coalition__all__R300 | first_relays_3 [two held] | 7.77 | 219.7 | 5.90 | 1.43% | 6.05% | 10.93% | 0.00%, 7.14%, 18.18% (11) | 0.68% | 0.82% |  |
| c3_coalition__all__R300 | first_relays_3 [three held] | 7.74 | 215.9 | 5.85 | 1.33% | 6.67% | 12.00% | — | 2.96% | 6.18% |  |
| c3_coalition__all__R300 | first_relays_6 [all records] | 7.94 | 246.4 | 6.32 | 1.34% | 5.76% | 10.54% | 1.04%, 3.15%, 5.94% (202) | 0.12% | 0.15% |  |
| c3_coalition__all__R300 | first_relays_6 [none held] | 7.94 | 246.5 | 6.32 | 1.30% | 5.65% | 10.49% | 1.11%, 3.45%, 8.22% (73) | 0.23% | 0.25% |  |
| c3_coalition__all__R300 | first_relays_6 [one held] | 7.94 | 246.4 | 6.32 | 1.44% | 5.85% | 10.55% | 1.01%, 3.57%, 8.16% (98) | 0.23% | 0.20% |  |
| c3_coalition__all__R300 | first_relays_6 [two held] | 7.94 | 246.4 | 6.32 | 1.21% | 5.75% | 10.63% | 0.00%, 3.57%, 10.00% (30) | 0.27% | 0.34% |  |
| c3_coalition__all__R300 | first_relays_6 [three held] | 7.94 | 246.2 | 6.33 | 1.12% | 5.47% | 10.06% | 0.00%, 0.00%, 0.00% (11) | 0.58% | 1.09% |  |
| c3_coalition__all__R300 | second_relays_2 [all records] | 7.94 | 246.5 | 6.32 | 1.34% | 5.82% | 10.50% | 1.02%, 3.12%, 7.01% (214) | 0.12% | 0.14% |  |
| c3_coalition__all__R300 | second_relays_2 [none held] | 7.94 | 246.5 | 6.32 | 1.37% | 5.81% | 10.49% | 1.16%, 3.12%, 8.55% (152) | 0.17% | 0.16% |  |
| c3_coalition__all__R300 | second_relays_2 [one held] | 7.94 | 246.4 | 6.32 | 1.26% | 5.83% | 10.51% | 0.00%, 3.57%, 10.00% (50) | 0.18% | 0.29% |  |
| c3_coalition__all__R300 | second_relays_2 [two held] | 7.95 | 246.8 | 6.33 | 1.28% | 6.03% | 10.66% | 0.00%, 8.21%, 10.00% (10) | 0.56% | 0.84% |  |
| c3_coalition__all__R300 | second_relays_2 [three held] | 7.59 | 192.6 | 5.46 | 3.57% | 10.71% | 19.05% | — | 5.36% | 6.95% |  |
| c3_coalition__all__R300 | second_relays_3 [all records] | 7.94 | 246.3 | 6.32 | 1.37% | 5.77% | 10.51% | 1.23%, 3.15%, 5.78% (173) | 0.14% | 0.16% |  |
| c3_coalition__all__R300 | second_relays_3 [none held] | 7.94 | 246.3 | 6.32 | 1.37% | 5.68% | 10.39% | 0.85%, 3.28%, 7.69% (104) | 0.15% | 0.19% |  |
| c3_coalition__all__R300 | second_relays_3 [one held] | 7.94 | 246.3 | 6.32 | 1.39% | 5.95% | 10.72% | 1.25%, 3.85%, 8.22% (73) | 0.24% | 0.26% |  |
| c3_coalition__all__R300 | second_relays_3 [two held] | 7.94 | 246.3 | 6.33 | 1.33% | 5.72% | 10.71% | 0.00%, 6.25%, 22.22% (18) | 0.39% | 0.62% |  |
| c3_coalition__all__R300 | second_relays_3 [three held] | 7.94 | 246.5 | 6.33 | 1.34% | 5.37% | 7.72% | — | 1.63% | 2.67% |  |
| c3_coalition__all__R300 | second_relays_6 [all records] | 7.94 | 245.6 | 6.32 | 1.34% | 5.83% | 10.58% | 1.23%, 2.90%, 6.07% (214) | 0.12% | 0.16% |  |
| c3_coalition__all__R300 | second_relays_6 [none held] | 7.94 | 245.7 | 6.32 | 1.36% | 5.77% | 10.57% | 1.20%, 3.70%, 9.86% (71) | 0.23% | 0.24% |  |
| c3_coalition__all__R300 | second_relays_6 [one held] | 7.94 | 245.6 | 6.31 | 1.38% | 5.82% | 10.50% | 1.03%, 3.60%, 7.02% (114) | 0.19% | 0.23% |  |
| c3_coalition__all__R300 | second_relays_6 [two held] | 7.94 | 245.6 | 6.32 | 1.18% | 5.91% | 10.74% | 0.00%, 3.70%, 9.30% (43) | 0.20% | 0.32% |  |
| c3_coalition__all__R300 | second_relays_6 [three held] | 7.94 | 245.4 | 6.31 | 1.64% | 6.33% | 10.81% | 0.00%, 0.00%, 10.00% (10) | 0.99% | 0.96% |  |
| c3_coalition__all__R300 | gatekeepers_2 | 7.94 | 246.0 | 6.32 | 1.35% | 5.80% | 10.50% | 1.03%, 3.03%, 5.78% (173) | 0.14% | 0.14% |  |
| c3_coalition__all__R300 | gatekeepers_3 | 7.94 | 245.8 | 6.32 | 1.34% | 5.77% | 10.54% | 1.00%, 2.93%, 6.54% (214) | 0.11% | 0.15% |  |
| c3_coalition__all__R300 | f_with_i | 7.82 | 226.4 | 5.94 | 1.61% | 6.91% | 12.28% | 1.38%, 3.35%, 7.01% (214) | 0.12% | 0.16% |  |
| c3_coalition__all__R300 | nodes_1 [all records] | 7.95 | 247.0 | 6.32 | 1.34% | 5.82% | 10.52% | 1.06%, 3.12%, 5.31% (226) | 0.15% | 0.14% |  |
| c3_coalition__all__R300 | nodes_1 [destination only] | 7.78 | 221.7 | 5.88 | 1.20% | 5.91% | 10.95% | 0.00%, 4.76%, 13.64% (22) | 0.67% | 0.53% |  |
| c3_coalition__all__R300 | nodes_1 [timing roles only] | 7.94 | 246.4 | 6.32 | 1.45% | 6.07% | 10.71% | 1.06%, 4.04%, 10.67% (75) | 0.23% | 0.25% |  |
| c3_coalition__all__R300 | nodes_1 [no role] | 7.95 | 246.7 | 6.33 | 1.28% | 5.60% | 10.27% | 0.91%, 3.42%, 5.88% (119) | 0.17% | 0.20% |  |
| c3_coalition__all__R300 | nodes_2 [all records] | 7.77 | 240.3 | 6.17 | 2.97% | 8.03% | 12.84% | 2.70%, 5.21%, 9.25% (173) | 0.12% | 0.16% |  |
| c3_coalition__all__R300 | nodes_2 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | — | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | nodes_2 [credential path held at both ends] | 0.91 | 2.0 | 0.57 | 71.36% | 100.00% | 100.00% | — | 3.09% | 7.07% |  |
| c3_coalition__all__R300 | nodes_2 [destination and second relay] | 2.98 | 8.2 | 2.15 | 24.14% | 74.68% | 96.88% | — | 4.75% | 5.59% |  |
| c3_coalition__all__R300 | nodes_2 [destination only] | 7.96 | 248.8 | 6.28 | 1.36% | 5.96% | 10.80% | 0.00%, 4.76%, 12.77% (47) | 0.21% | 0.36% |  |
| c3_coalition__all__R300 | nodes_2 [timing roles only] | 7.94 | 246.2 | 6.31 | 1.29% | 5.69% | 10.39% | 0.83%, 3.39%, 7.37% (95) | 0.15% | 0.20% |  |
| c3_coalition__all__R300 | nodes_2 [no role] | 7.94 | 245.9 | 6.31 | 1.38% | 6.18% | 10.83% | 0.00%, 4.26%, 10.91% (55) | 0.17% | 0.34% |  |
| c3_coalition__all__R300 | nodes_3 [all records] | 7.44 | 227.5 | 5.88 | 6.19% | 12.30% | 17.29% | 6.19%, 8.73%, 11.56% (173) | 0.24% | 0.17% |  |
| c3_coalition__all__R300 | nodes_3 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (10) | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | nodes_3 [credential path held at both ends] | 0.90 | 2.0 | 0.55 | 70.03% | 99.71% | 100.00% | — | 3.36% | 3.81% |  |
| c3_coalition__all__R300 | nodes_3 [destination and second relay] | 2.94 | 8.1 | 2.12 | 26.09% | 77.36% | 96.91% | 25.00%, 45.45%, 60.00% (10) | 1.88% | 3.09% |  |
| c3_coalition__all__R300 | nodes_3 [destination only] | 7.94 | 246.9 | 6.25 | 1.36% | 6.11% | 11.34% | 0.00%, 3.85%, 10.00% (40) | 0.27% | 0.34% |  |
| c3_coalition__all__R300 | nodes_3 [timing roles only] | 7.94 | 245.4 | 6.28 | 1.34% | 5.77% | 10.37% | 0.82%, 3.20%, 8.41% (107) | 0.18% | 0.20% |  |
| c3_coalition__all__R300 | nodes_3 [no role] | 7.94 | 246.2 | 6.33 | 1.49% | 5.75% | 10.51% | 0.00%, 5.26%, 15.79% (19) | 0.36% | 0.45% |  |
| c3_coalition__all__R300 | nodes_4 [all records] | 6.95 | 209.2 | 5.45 | 10.85% | 18.37% | 23.53% | 10.87%, 13.55%, 17.94% (223) | 0.37% | 0.20% |  |
| c3_coalition__all__R300 | nodes_4 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (12) | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | nodes_4 [credential path held at both ends] | 0.93 | 2.1 | 0.57 | 70.85% | 99.89% | 100.00% | 70.00%, 83.33%, 91.67% (12) | 1.61% | 2.68% |  |
| c3_coalition__all__R300 | nodes_4 [destination and second relay] | 2.92 | 8.0 | 2.10 | 24.39% | 76.97% | 97.28% | 23.08%, 40.00%, 64.29% (14) | 2.01% | 2.62% |  |
| c3_coalition__all__R300 | nodes_4 [destination only] | 7.93 | 245.3 | 6.23 | 1.44% | 6.06% | 10.92% | 1.39%, 3.92%, 8.93% (56) | 0.23% | 0.30% |  |
| c3_coalition__all__R300 | nodes_4 [timing roles only] | 7.93 | 244.0 | 6.23 | 1.27% | 5.69% | 10.41% | 0.85%, 3.27%, 7.02% (114) | 0.46% | 0.21% |  |
| c3_coalition__all__R300 | nodes_4 [no role] | 7.94 | 246.1 | 6.33 | 1.34% | 5.58% | 10.34% | 0.00%, 7.69%, 18.18% (11) | 0.41% | 0.64% |  |
| c3_coalition__all__R300 | nodes_5 [all records] | 6.37 | 187.9 | 4.95 | 16.67% | 25.66% | 30.92% | 16.49%, 19.92%, 24.14% (203) | 0.54% | 0.22% |  |
| c3_coalition__all__R300 | nodes_5 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (19) | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | nodes_5 [credential path held at both ends] | 0.92 | 2.1 | 0.57 | 69.62% | 99.93% | 99.98% | 69.23%, 84.62%, 100.00% (16) | 1.88% | 2.39% |  |
| c3_coalition__all__R300 | nodes_5 [destination and second relay] | 2.91 | 8.0 | 2.08 | 25.13% | 77.13% | 97.19% | 25.00%, 38.89%, 58.33% (12) | 1.43% | 1.89% |  |
| c3_coalition__all__R300 | nodes_5 [destination only] | 7.92 | 244.2 | 6.22 | 1.28% | 6.04% | 10.96% | 0.00%, 3.70%, 9.80% (51) | 0.31% | 0.30% |  |
| c3_coalition__all__R300 | nodes_5 [timing roles only] | 7.91 | 242.2 | 6.17 | 1.27% | 5.64% | 10.39% | 0.89%, 3.28%, 7.08% (113) | 0.68% | 0.24% |  |
| c3_coalition__all__R300 | nodes_5 [no role] | 7.57 | 190.8 | 5.47 | 1.08% | 6.59% | 11.29% | 0.00%, 0.00%, 0.00% (11) | 1.37% | 1.59% |  |
| c3_coalition__all__R300 | nodes_6 [all records] | 5.69 | 164.0 | 4.39 | 23.77% | 34.17% | 39.46% | 23.74%, 27.32%, 31.65% (218) | 0.63% | 0.24% |  |
| c3_coalition__all__R300 | nodes_6 [content path held at both ends] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (30) | 0.00% | 0.00% |  |
| c3_coalition__all__R300 | nodes_6 [credential path held at both ends] | 0.92 | 2.1 | 0.57 | 70.12% | 99.80% | 100.00% | 69.23%, 85.71%, 100.00% (10) | 1.39% | 1.82% |  |
| c3_coalition__all__R300 | nodes_6 [destination and second relay] | 2.85 | 7.8 | 2.04 | 26.60% | 77.48% | 97.39% | 25.81%, 38.91%, 59.09% (22) | 1.41% | 1.80% |  |
| c3_coalition__all__R300 | nodes_6 [destination only] | 7.91 | 243.1 | 6.20 | 1.34% | 6.12% | 10.91% | 0.00%, 3.92%, 9.80% (51) | 0.25% | 0.32% |  |
| c3_coalition__all__R300 | nodes_6 [timing roles only] | 7.90 | 240.3 | 6.09 | 1.26% | 5.80% | 10.59% | 1.02%, 3.00%, 6.93% (101) | 1.07% | 0.24% |  |
| c3_coalition__all__R300 | nodes_6 [no role] | 7.93 | 244.2 | 6.31 | 1.12% | 4.32% | 10.08% | — | 1.04% | 1.72% |  |
| c3_concentration__f25__R1 | observer | 2.31 | 5.0 | 2.23 | 0.00% | 100.00% | 100.00% | 0.00%, 0.00%, 0.00% (3595) | 21.37% | 1.11% | badly miscalibrated |
| c3_concentration__f25__R1 | observer_discount | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (3595) | 0.00% | 0.00% |  |
| c3_concentration__f25__R100 | observer | 6.27 | 77.3 | 4.65 | 0.00% | 4.47% | 21.32% | 0.00%, 0.00%, 0.00% (301) | 3.99% | 0.46% | badly miscalibrated |
| c3_concentration__f25__R100 | observer_discount | 5.95 | 61.9 | 4.59 | 4.47% | 18.38% | 32.06% | 4.23%, 6.67%, 9.89% (273) | 0.31% | 0.48% |  |
| c3_concentration__f5__R1 | observer | 4.39 | 21.0 | 4.28 | 0.00% | 0.16% | 1.57% | 0.00%, 0.00%, 0.00% (1029) | 5.15% | 0.57% | badly miscalibrated |
| c3_concentration__f5__R1 | observer_discount | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (1029) | 0.00% | 0.00% |  |
| c3_concentration__f5__R100 | observer | 6.59 | 96.5 | 5.65 | 0.00% | 0.18% | 1.46% | 0.00%, 0.00%, 0.00% (225) | 1.99% | 0.30% |  |
| c3_concentration__f5__R100 | observer_discount | 5.95 | 62.0 | 4.60 | 4.46% | 18.37% | 32.05% | 4.55%, 6.58%, 15.38% (260) | 0.37% | 0.46% |  |
| c3_knowledge__both__R1 | observer | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | observer_typed | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | first_hop | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (4320) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | cred_processor [all records] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (3672) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | cred_processor [C's own transactions] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | gatekeeper | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (648) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | combined | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (4320) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | content_server | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (432) | 0.00% | 0.00% |  |
| c3_knowledge__both__R1 | validator | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_knowledge__both__R100 | observer | 5.95 | 61.9 | 4.59 | 4.47% | 18.38% | 32.06% | 4.26%, 7.72%, 14.29% (175) | 0.31% | 0.48% |  |
| c3_knowledge__both__R100 | observer_typed | 5.93 | 61.2 | 4.58 | 4.52% | 18.38% | 32.19% | 4.25%, 7.55%, 15.43% (175) | 0.35% | 0.49% |  |
| c3_knowledge__both__R100 | first_hop | 5.95 | 61.9 | 4.59 | 4.48% | 18.35% | 32.07% | 4.28%, 7.67%, 14.46% (3500) | 0.29% | 0.10% |  |
| c3_knowledge__both__R100 | cred_processor [all records] | 5.95 | 61.9 | 4.59 | 4.47% | 18.37% | 32.04% | 4.25%, 7.60%, 14.29% (2975) | 0.35% | 0.12% |  |
| c3_knowledge__both__R100 | cred_processor [C's own transactions] | 5.95 | 61.9 | 4.59 | 4.49% | 18.36% | 32.07% | 4.26%, 7.77%, 14.29% (175) | 0.37% | 0.46% |  |
| c3_knowledge__both__R100 | gatekeeper | 5.95 | 61.9 | 4.59 | 4.46% | 18.31% | 32.05% | 4.21%, 7.55%, 14.48% (525) | 0.29% | 0.27% |  |
| c3_knowledge__both__R100 | combined | 5.94 | 61.4 | 4.57 | 4.56% | 18.64% | 32.51% | 4.30%, 7.62%, 14.71% (3500) | 0.33% | 0.10% |  |
| c3_knowledge__both__R100 | content_server | 5.44 | 43.7 | 3.71 | 5.37% | 21.26% | 36.61% | 5.02%, 8.28%, 16.57% (350) | 2.57% | 0.42% | badly miscalibrated |
| c3_knowledge__both__R100 | validator | 5.75 | 54.1 | 4.33 | 5.05% | 20.04% | 34.08% | 5.10%, 7.77%, 11.88% (160) | 0.26% | 0.48% |  |
| c3_knowledge__both__R300 | observer | 7.53 | 185.2 | 5.96 | 1.76% | 7.53% | 13.45% | 1.56%, 3.69%, 7.26% (248) | 0.14% | 0.17% |  |
| c3_knowledge__both__R300 | observer_typed | 7.51 | 183.0 | 5.95 | 1.77% | 7.56% | 13.52% | 1.52%, 3.61%, 7.48% (214) | 0.15% | 0.18% |  |
| c3_knowledge__both__R300 | first_hop | 7.53 | 185.1 | 5.96 | 1.76% | 7.52% | 13.46% | 1.57%, 3.70%, 6.85% (4960) | 0.13% | 0.04% |  |
| c3_knowledge__both__R300 | cred_processor [all records] | 7.53 | 185.2 | 5.96 | 1.76% | 7.52% | 13.46% | 1.55%, 3.65%, 7.02% (4216) | 0.14% | 0.04% |  |
| c3_knowledge__both__R300 | cred_processor [C's own transactions] | 7.53 | 185.2 | 5.96 | 1.75% | 7.53% | 13.45% | 1.56%, 3.66%, 6.45% (248) | 0.13% | 0.17% |  |
| c3_knowledge__both__R300 | gatekeeper | 7.53 | 185.0 | 5.96 | 1.75% | 7.52% | 13.44% | 1.50%, 3.63%, 6.99% (744) | 0.15% | 0.10% |  |
| c3_knowledge__both__R300 | combined | 7.52 | 183.6 | 5.94 | 1.79% | 7.64% | 13.68% | 1.58%, 3.65%, 6.61% (4960) | 0.15% | 0.04% |  |
| c3_knowledge__both__R300 | content_server | 7.20 | 149.6 | 5.36 | 2.12% | 8.80% | 15.65% | 1.91%, 3.91%, 6.14% (456) | 0.64% | 0.15% |  |
| c3_knowledge__both__R300 | validator | 7.33 | 161.6 | 5.69 | 1.97% | 8.03% | 14.44% | 1.78%, 3.60%, 7.94% (214) | 0.11% | 0.16% |  |
| c3_knowledge__manufacturer__R1 | validator | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (216) | 0.00% | 0.00% |  |
| c3_knowledge__manufacturer__R100 | validator | 5.75 | 54.1 | 4.33 | 5.05% | 20.04% | 34.08% | 5.10%, 7.77%, 11.88% (160) | 0.26% | 0.48% |  |
| c3_knowledge__manufacturer__R300 | validator | 7.33 | 161.6 | 5.69 | 1.97% | 8.03% | 14.44% | 1.78%, 3.60%, 7.94% (214) | 0.11% | 0.16% |  |
| c3_knowledge__none__R1 | observer | 5.95 | 61.8 | 4.58 | 4.67% | 18.73% | 32.76% | 4.23%, 7.16%, 11.79% (212) | 0.45% | 0.54% |  |
| c3_knowledge__none__R1 | observer_typed | 5.93 | 61.2 | 4.57 | 4.64% | 18.68% | 33.02% | 4.27%, 7.10%, 9.80% (204) | 0.55% | 0.54% |  |
| c3_knowledge__none__R1 | first_hop | 5.95 | 61.8 | 4.58 | 4.64% | 18.68% | 32.79% | 4.23%, 7.10%, 11.27% (4240) | 0.47% | 0.12% |  |
| c3_knowledge__none__R1 | cred_processor [all records] | 5.95 | 61.9 | 4.58 | 4.68% | 18.72% | 32.75% | 4.23%, 7.22%, 11.35% (3604) | 0.46% | 0.14% |  |
| c3_knowledge__none__R1 | cred_processor [C's own transactions] | 5.95 | 61.9 | 4.58 | 4.68% | 18.75% | 32.77% | 4.23%, 7.22%, 11.79% (212) | 0.48% | 0.57% |  |
| c3_knowledge__none__R1 | gatekeeper | 5.95 | 61.8 | 4.58 | 4.64% | 18.74% | 32.80% | 4.15%, 7.33%, 11.32% (636) | 0.41% | 0.32% |  |
| c3_knowledge__none__R1 | combined | 5.93 | 61.3 | 4.57 | 4.74% | 18.97% | 33.21% | 4.26%, 7.13%, 10.92% (4240) | 0.49% | 0.12% |  |
| c3_knowledge__none__R1 | content_server | 5.63 | 50.3 | 4.06 | 5.56% | 21.69% | 36.94% | 4.95%, 8.02%, 10.54% (408) | 1.17% | 0.52% |  |
| c3_knowledge__none__R1 | validator | 5.76 | 54.2 | 4.33 | 4.93% | 20.50% | 34.67% | 4.48%, 7.16%, 9.72% (216) | 0.44% | 0.61% |  |
| c3_knowledge__none__R100 | observer | 6.95 | 123.8 | 5.45 | 2.45% | 10.61% | 18.74% | 2.05%, 5.06%, 10.86% (175) | 0.25% | 0.32% |  |
| c3_knowledge__none__R100 | observer_typed | 6.93 | 122.4 | 5.44 | 2.44% | 10.57% | 18.73% | 2.06%, 4.87%, 10.86% (175) | 0.22% | 0.34% |  |
| c3_knowledge__none__R100 | first_hop | 6.95 | 123.8 | 5.45 | 2.46% | 10.58% | 18.74% | 2.09%, 5.05%, 11.14% (3500) | 0.23% | 0.07% |  |
| c3_knowledge__none__R100 | cred_processor [all records] | 6.95 | 123.8 | 5.45 | 2.44% | 10.59% | 18.74% | 2.05%, 5.01%, 11.13% (2975) | 0.22% | 0.09% |  |
| c3_knowledge__none__R100 | cred_processor [C's own transactions] | 6.95 | 123.8 | 5.45 | 2.45% | 10.60% | 18.73% | 2.09%, 4.97%, 11.43% (175) | 0.24% | 0.32% |  |
| c3_knowledge__none__R100 | gatekeeper | 6.95 | 123.7 | 5.45 | 2.46% | 10.54% | 18.74% | 2.05%, 4.95%, 11.05% (525) | 0.18% | 0.20% |  |
| c3_knowledge__none__R100 | combined | 6.94 | 122.7 | 5.44 | 2.51% | 10.74% | 19.02% | 2.17%, 4.89%, 11.14% (3500) | 0.22% | 0.08% |  |
| c3_knowledge__none__R100 | content_server | 6.43 | 87.0 | 4.48 | 3.04% | 12.22% | 21.64% | 2.74%, 5.39%, 11.98% (242) | 1.60% | 0.31% |  |
| c3_knowledge__none__R100 | validator | 6.76 | 108.2 | 5.19 | 2.95% | 11.51% | 20.27% | 2.72%, 5.46%, 9.50% (179) | 0.24% | 0.38% |  |
| c3_knowledge__none__R300 | observer | 7.95 | 246.7 | 6.33 | 1.33% | 5.80% | 10.50% | 1.01%, 3.07%, 5.78% (173) | 0.14% | 0.14% |  |
| c3_knowledge__none__R300 | observer_typed | 7.93 | 243.8 | 6.31 | 1.35% | 5.84% | 10.51% | 1.06%, 3.12%, 6.07% (214) | 0.12% | 0.15% |  |
| c3_knowledge__none__R300 | first_hop | 7.95 | 246.6 | 6.33 | 1.34% | 5.79% | 10.49% | 1.03%, 3.07%, 5.78% (3460) | 0.12% | 0.03% |  |
| c3_knowledge__none__R300 | cred_processor [all records] | 7.95 | 246.7 | 6.33 | 1.33% | 5.79% | 10.48% | 1.01%, 3.09%, 5.78% (2941) | 0.14% | 0.04% |  |
| c3_knowledge__none__R300 | cred_processor [C's own transactions] | 7.95 | 246.7 | 6.33 | 1.33% | 5.79% | 10.48% | 1.01%, 3.02%, 5.78% (173) | 0.14% | 0.16% |  |
| c3_knowledge__none__R300 | gatekeeper | 7.94 | 246.5 | 6.32 | 1.34% | 5.78% | 10.49% | 1.04%, 3.09%, 5.78% (519) | 0.13% | 0.10% |  |
| c3_knowledge__none__R300 | combined | 7.93 | 244.6 | 6.31 | 1.37% | 5.89% | 10.67% | 1.06%, 3.09%, 5.69% (3460) | 0.12% | 0.03% |  |
| c3_knowledge__none__R300 | content_server | 7.82 | 226.6 | 6.15 | 1.61% | 6.81% | 12.34% | 1.38%, 3.27%, 5.37% (428) | 0.18% | 0.10% |  |
| c3_knowledge__none__R300 | validator | 7.75 | 215.3 | 6.05 | 1.49% | 6.33% | 11.29% | 1.32%, 2.93%, 6.07% (214) | 0.12% | 0.16% |  |
| c3_knowledge__one__R1 | observer | 4.96 | 31.3 | 3.75 | 8.54% | 32.30% | 53.31% | 8.45%, 11.68%, 15.62% (224) | 1.01% | 0.72% |  |
| c3_knowledge__one__R1 | observer_typed | 4.94 | 31.0 | 3.73 | 8.56% | 32.38% | 53.26% | 8.16%, 11.95%, 16.04% (212) | 1.03% | 0.75% |  |
| c3_knowledge__one__R1 | first_hop | 4.96 | 31.3 | 3.74 | 8.54% | 32.29% | 53.31% | 8.30%, 11.88%, 15.50% (4240) | 0.95% | 0.17% |  |
| c3_knowledge__one__R1 | cred_processor [all records] | 4.96 | 31.3 | 3.75 | 8.56% | 32.28% | 53.30% | 8.29%, 12.00%, 15.57% (3808) | 0.98% | 0.20% |  |
| c3_knowledge__one__R1 | cred_processor [C's own transactions] | 4.96 | 31.3 | 3.75 | 8.55% | 32.23% | 53.27% | 8.45%, 12.12%, 15.62% (224) | 0.98% | 0.78% |  |
| c3_knowledge__one__R1 | gatekeeper | 4.96 | 31.3 | 3.74 | 8.60% | 32.33% | 53.30% | 8.29%, 12.39%, 15.41% (636) | 0.99% | 0.41% |  |
| c3_knowledge__one__R1 | combined | 4.94 | 31.1 | 3.73 | 8.69% | 32.67% | 53.87% | 8.30%, 12.03%, 15.35% (4240) | 1.00% | 0.17% |  |
| c3_knowledge__one__R1 | content_server | 4.65 | 25.6 | 3.28 | 10.02% | 36.11% | 59.03% | 9.57%, 13.07%, 16.18% (408) | 1.70% | 0.65% |  |
| c3_knowledge__one__R1 | validator | 4.77 | 27.5 | 3.51 | 9.31% | 34.32% | 56.05% | 8.64%, 12.74%, 14.72% (197) | 0.54% | 0.79% |  |
| c3_knowledge__one__R100 | observer | 6.52 | 92.2 | 5.08 | 3.13% | 13.62% | 23.49% | 2.72%, 6.02%, 12.00% (175) | 0.22% | 0.39% |  |
| c3_knowledge__one__R100 | observer_typed | 6.51 | 91.1 | 5.07 | 3.18% | 13.52% | 23.54% | 2.85%, 6.07%, 13.14% (175) | 0.24% | 0.37% |  |
| c3_knowledge__one__R100 | first_hop | 6.52 | 92.2 | 5.08 | 3.13% | 13.59% | 23.49% | 2.69%, 6.05%, 12.17% (3500) | 0.20% | 0.08% |  |
| c3_knowledge__one__R100 | cred_processor [all records] | 6.52 | 92.2 | 5.08 | 3.12% | 13.60% | 23.49% | 2.72%, 6.00%, 12.00% (2975) | 0.21% | 0.09% |  |
| c3_knowledge__one__R100 | cred_processor [C's own transactions] | 6.52 | 92.2 | 5.08 | 3.13% | 13.59% | 23.52% | 2.72%, 6.02%, 12.00% (175) | 0.23% | 0.42% |  |
| c3_knowledge__one__R100 | gatekeeper | 6.52 | 92.1 | 5.08 | 3.12% | 13.52% | 23.47% | 2.73%, 5.97%, 12.19% (525) | 0.19% | 0.22% |  |
| c3_knowledge__one__R100 | combined | 6.51 | 91.4 | 5.07 | 3.20% | 13.78% | 23.85% | 2.74%, 5.99%, 12.31% (3500) | 0.21% | 0.09% |  |
| c3_knowledge__one__R100 | content_server | 6.01 | 64.9 | 4.15 | 3.88% | 15.60% | 27.23% | 3.76%, 6.51%, 13.14% (350) | 1.96% | 0.38% |  |
| c3_knowledge__one__R100 | validator | 6.33 | 80.6 | 4.82 | 3.82% | 14.89% | 25.27% | 3.72%, 6.37%, 11.02% (118) | 0.34% | 0.41% |  |
| c3_knowledge__one__R300 | observer | 7.75 | 215.7 | 6.16 | 1.53% | 6.55% | 11.76% | 1.31%, 3.29%, 7.26% (248) | 0.17% | 0.15% |  |
| c3_knowledge__one__R300 | observer_typed | 7.74 | 213.2 | 6.14 | 1.55% | 6.60% | 11.83% | 1.35%, 3.32%, 7.48% (214) | 0.16% | 0.16% |  |
| c3_knowledge__one__R300 | first_hop | 7.75 | 215.7 | 6.16 | 1.53% | 6.55% | 11.78% | 1.30%, 3.29%, 6.85% (4960) | 0.16% | 0.03% |  |
| c3_knowledge__one__R300 | cred_processor [all records] | 7.75 | 215.7 | 6.16 | 1.53% | 6.55% | 11.76% | 1.30%, 3.29%, 7.02% (4216) | 0.17% | 0.04% |  |
| c3_knowledge__one__R300 | cred_processor [C's own transactions] | 7.75 | 215.8 | 6.16 | 1.52% | 6.55% | 11.76% | 1.30%, 3.27%, 6.45% (248) | 0.16% | 0.15% |  |
| c3_knowledge__one__R300 | gatekeeper | 7.75 | 215.6 | 6.16 | 1.54% | 6.53% | 11.76% | 1.31%, 3.29%, 6.99% (744) | 0.17% | 0.09% |  |
| c3_knowledge__one__R300 | combined | 7.74 | 213.9 | 6.14 | 1.56% | 6.66% | 11.98% | 1.33%, 3.26%, 6.61% (4960) | 0.17% | 0.04% |  |
| c3_knowledge__one__R300 | content_server | 7.62 | 198.2 | 5.98 | 1.85% | 7.67% | 13.76% | 1.67%, 3.54%, 5.73% (454) | 0.24% | 0.12% |  |
| c3_knowledge__one__R300 | validator | 7.55 | 188.2 | 5.88 | 1.70% | 7.09% | 12.65% | 1.48%, 3.40%, 6.54% (214) | 0.11% | 0.17% |  |
| c3_validators__v3__R1 | observer | 5.95 | 61.8 | 4.58 | 4.67% | 18.73% | 32.75% | 4.23%, 7.16%, 11.79% (212) | 0.45% | 0.55% |  |
| c3_validators__v3__R1 | cred_processor [all records] | 5.95 | 61.9 | 4.58 | 4.68% | 18.72% | 32.74% | 4.23%, 7.22%, 11.35% (3604) | 0.46% | 0.14% |  |
| c3_validators__v3__R1 | cred_processor [C's own transactions] | 5.95 | 61.9 | 4.58 | 4.68% | 18.76% | 32.76% | 4.23%, 7.22%, 11.79% (212) | 0.48% | 0.58% |  |
| c3_validators__v3__R1 | cred_processor_keyed [all records] | 5.95 | 61.9 | 4.58 | 4.65% | 18.62% | 32.78% | 4.33%, 7.02%, 11.29% (3604) | 0.44% | 0.13% |  |
| c3_validators__v3__R1 | cred_processor_keyed [C's own transactions] | 5.77 | 55.3 | 4.23 | 4.82% | 19.21% | 33.56% | 4.61%, 7.27%, 11.32% (212) | 1.14% | 0.68% |  |
| c3_validators__v3__R1 | validator | 5.83 | 57.3 | 4.45 | 4.60% | 18.59% | 31.97% | 3.50%, 10.16%, 17.52% (234) | 1.15% | 0.59% |  |
| c3_validators__v3__R1 | validator_0 [share 50%, all records] | 4.73 | 26.9 | 3.48 | 4.58% | 17.33% | 27.99% | 3.90%, 9.65%, 19.44% (216) | 4.64% | 0.75% | badly miscalibrated |
| c3_validators__v3__R1 | validator_0 [share 50%, its own devices] | 4.79 | 27.9 | 3.52 | 8.99% | 34.02% | 54.93% | 8.42%, 12.74%, 19.44% (216) | 0.74% | 1.17% |  |
| c3_validators__v3__R1 | validator_0 [other keys' devices] | 4.67 | 25.8 | 3.43 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (223) | 9.54% | 1.20% | badly miscalibrated |
| c3_validators__v3__R1 | validator_1 [share 30%, all records] | 4.01 | 16.5 | 2.90 | 4.07% | 14.66% | 22.53% | 0.00%, 13.21%, 20.55% (219) | 9.84% | 1.00% | badly miscalibrated |
| c3_validators__v3__R1 | validator_1 [share 30%, its own devices] | 4.05 | 17.0 | 2.93 | 13.55% | 48.79% | 75.02% | 12.81%, 17.97%, 20.55% (219) | 1.12% | 1.62% |  |
| c3_validators__v3__R1 | validator_1 [other keys' devices] | 4.00 | 16.3 | 2.88 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 14.05% | 1.07% | badly miscalibrated |
| c3_validators__v3__R1 | validator_2 [share 20%, all records] | 3.45 | 11.3 | 2.45 | 3.32% | 11.74% | 16.74% | 0.00%, 10.46%, 24.40% (209) | 15.75% | 1.11% | badly miscalibrated |
| c3_validators__v3__R1 | validator_2 [share 20%, its own devices] | 3.55 | 12.0 | 2.53 | 17.47% | 61.79% | 88.06% | 17.62%, 24.30%, 24.40% (209) | 1.63% | 2.59% |  |
| c3_validators__v3__R1 | validator_2 [other keys' devices] | 3.43 | 11.1 | 2.43 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (216) | 19.34% | 1.12% | badly miscalibrated |
| c3_validators__v3__R100 | observer | 6.95 | 123.8 | 5.45 | 2.45% | 10.61% | 18.74% | 2.05%, 5.06%, 10.86% (175) | 0.25% | 0.32% |  |
| c3_validators__v3__R100 | cred_processor [all records] | 6.95 | 123.8 | 5.45 | 2.44% | 10.59% | 18.74% | 2.05%, 5.01%, 11.13% (2975) | 0.22% | 0.09% |  |
| c3_validators__v3__R100 | cred_processor [C's own transactions] | 6.95 | 123.8 | 5.45 | 2.45% | 10.59% | 18.73% | 2.09%, 4.97%, 11.43% (175) | 0.24% | 0.31% |  |
| c3_validators__v3__R100 | cred_processor_keyed [all records] | 6.95 | 123.8 | 5.45 | 2.47% | 10.56% | 18.73% | 2.14%, 4.99%, 11.63% (2975) | 0.18% | 0.09% |  |
| c3_validators__v3__R100 | cred_processor_keyed [C's own transactions] | 6.95 | 123.8 | 5.45 | 2.51% | 10.80% | 19.06% | 2.05%, 5.06%, 12.00% (175) | 0.25% | 0.38% |  |
| c3_validators__v3__R100 | validator | 6.97 | 125.2 | 5.63 | 2.71% | 10.46% | 18.53% | 2.59%, 4.98%, 7.46% (134) | 0.72% | 0.31% |  |
| c3_validators__v3__R100 | validator_0 [share 50%, all records] | 5.78 | 55.1 | 4.35 | 2.69% | 10.12% | 17.31% | 2.34%, 5.05%, 9.32% (118) | 2.33% | 0.48% | badly miscalibrated |
| c3_validators__v3__R100 | validator_0 [share 50%, its own devices] | 5.78 | 55.4 | 4.36 | 5.28% | 19.86% | 33.99% | 4.57%, 9.55%, 14.47% (76) | 0.55% | 0.68% |  |
| c3_validators__v3__R100 | validator_0 [other keys' devices] | 5.77 | 54.7 | 4.34 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (98) | 5.04% | 0.74% | badly miscalibrated |
| c3_validators__v3__R100 | validator_1 [share 30%, all records] | 5.01 | 32.5 | 3.72 | 2.55% | 8.91% | 14.73% | 2.18%, 5.13%, 10.96% (146) | 5.24% | 0.55% | badly miscalibrated |
| c3_validators__v3__R100 | validator_1 [share 30%, its own devices] | 5.03 | 33.0 | 3.74 | 8.54% | 29.86% | 49.39% | 8.00%, 14.96%, 22.92% (48) | 1.01% | 1.09% |  |
| c3_validators__v3__R100 | validator_1 [other keys' devices] | 5.00 | 32.3 | 3.71 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (72) | 7.83% | 0.68% | badly miscalibrated |
| c3_validators__v3__R100 | validator_2 [share 20%, all records] | 4.37 | 21.1 | 3.18 | 2.14% | 7.71% | 12.53% | 1.68%, 4.72%, 9.92% (121) | 9.27% | 0.71% | badly miscalibrated |
| c3_validators__v3__R100 | validator_2 [share 20%, its own devices] | 4.42 | 21.8 | 3.23 | 11.13% | 40.09% | 65.11% | 9.52%, 21.58%, 35.48% (31) | 0.85% | 1.58% |  |
| c3_validators__v3__R100 | validator_2 [other keys' devices] | 4.36 | 20.9 | 3.17 | 0.00% | 0.00% | 0.00% | 0.00%, 0.00%, 0.00% (122) | 11.50% | 0.77% | badly miscalibrated |
| c3_volume__v0__R1 | observer | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (20147) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | observer_typed | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (20147) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | first_hop | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (402940) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | cred_processor [all records] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (342499) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | cred_processor [C's own transactions] | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (20147) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | gatekeeper | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (60441) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | combined | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (402940) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | content_server | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (40294) | 0.00% | 0.00% |  |
| c3_volume__v0__R1 | validator | 0.00 | 1.0 | 0.00 | 100.00% | 100.00% | 100.00% | 100.00%, 100.00%, 100.00% (20147) | 0.00% | 0.00% |  |
| c3_volume__v0__R100 | observer | 5.95 | 61.9 | 4.59 | 4.47% | 18.38% | 32.06% | 4.23%, 6.55%, 9.35% (321) | 0.31% | 0.48% |  |
| c3_volume__v0__R100 | observer_typed | 5.93 | 61.2 | 4.58 | 4.52% | 18.38% | 32.19% | 4.44%, 6.50%, 10.90% (321) | 0.35% | 0.49% |  |
| c3_volume__v0__R100 | first_hop | 5.95 | 61.9 | 4.59 | 4.48% | 18.35% | 32.07% | 4.28%, 6.55%, 9.60% (6420) | 0.29% | 0.10% |  |
| c3_volume__v0__R100 | cred_processor [all records] | 5.95 | 61.9 | 4.59 | 4.47% | 18.35% | 32.04% | 4.24%, 6.54%, 9.51% (5457) | 0.31% | 0.12% |  |
| c3_volume__v0__R100 | cred_processor [C's own transactions] | 5.95 | 62.0 | 4.59 | 4.46% | 18.34% | 32.08% | 4.38%, 6.55%, 9.66% (321) | 0.32% | 0.45% |  |
| c3_volume__v0__R100 | gatekeeper | 5.95 | 61.9 | 4.59 | 4.47% | 18.32% | 32.07% | 4.44%, 6.56%, 9.87% (963) | 0.28% | 0.26% |  |
| c3_volume__v0__R100 | combined | 5.94 | 61.4 | 4.57 | 4.56% | 18.63% | 32.52% | 4.37%, 6.63%, 9.55% (6420) | 0.32% | 0.10% |  |
| c3_volume__v0__R100 | content_server | 5.44 | 43.7 | 3.71 | 5.37% | 21.26% | 36.61% | 5.33%, 7.81%, 9.30% (656) | 2.57% | 0.42% | badly miscalibrated |
| c3_volume__v0__R100 | validator | 5.75 | 54.1 | 4.33 | 5.05% | 20.04% | 34.08% | 4.70%, 7.52%, 9.87% (304) | 0.26% | 0.48% |  |
| c3_volume__v10__R1 | observer | 2.80 | 7.1 | 2.01 | 27.65% | 84.85% | 99.97% | 27.97%, 29.91%, 31.30% (1658) | 2.01% | 1.14% |  |
| c3_volume__v10__R1 | observer_typed | 2.79 | 7.0 | 2.00 | 27.67% | 84.65% | 99.97% | 28.08%, 29.81%, 31.12% (1658) | 1.82% | 1.17% |  |
| c3_volume__v10__R1 | first_hop | 2.80 | 7.1 | 2.01 | 27.62% | 84.82% | 99.96% | 27.88%, 29.83%, 31.31% (33160) | 1.97% | 0.26% |  |
| c3_volume__v10__R1 | cred_processor [all records] | 2.81 | 7.1 | 2.01 | 27.63% | 84.75% | 99.96% | 27.95%, 29.74%, 31.22% (28186) | 2.04% | 0.30% |  |
| c3_volume__v10__R1 | cred_processor [C's own transactions] | 2.81 | 7.1 | 2.02 | 27.48% | 84.50% | 99.97% | 27.66%, 29.21%, 30.88% (1658) | 2.00% | 1.27% |  |
| c3_volume__v10__R1 | gatekeeper | 2.80 | 7.1 | 2.00 | 27.74% | 84.86% | 99.96% | 28.36%, 29.64%, 30.88% (4974) | 2.03% | 0.66% |  |
| c3_volume__v10__R1 | combined | 2.79 | 7.0 | 2.00 | 28.00% | 85.14% | 99.96% | 28.35%, 29.93%, 31.46% (33160) | 2.16% | 0.26% |  |
| c3_volume__v10__R1 | content_server | 2.38 | 5.4 | 1.50 | 31.41% | 88.74% | 99.98% | 32.02%, 33.75%, 33.96% (3316) | 5.52% | 1.00% |  |
| c3_volume__v10__R1 | validator | 2.63 | 6.3 | 1.83 | 29.88% | 85.92% | 99.93% | 29.85%, 32.11%, 32.93% (1233) | 0.82% | 1.18% |  |
| c3_volume__v10__R100 | observer | 6.09 | 68.1 | 4.71 | 4.08% | 16.94% | 29.67% | 3.89%, 6.29%, 9.12% (274) | 0.22% | 0.44% |  |
| c3_volume__v10__R100 | observer_typed | 6.07 | 67.3 | 4.70 | 4.14% | 16.76% | 29.82% | 3.77%, 6.31%, 9.85% (274) | 0.31% | 0.43% |  |
| c3_volume__v10__R100 | first_hop | 6.09 | 68.1 | 4.71 | 4.10% | 16.90% | 29.66% | 3.96%, 6.38%, 9.42% (5480) | 0.23% | 0.10% |  |
| c3_volume__v10__R100 | cred_processor [all records] | 6.09 | 68.1 | 4.71 | 4.09% | 16.92% | 29.64% | 3.95%, 6.38%, 9.21% (4658) | 0.22% | 0.11% |  |
| c3_volume__v10__R100 | cred_processor [C's own transactions] | 6.09 | 68.1 | 4.71 | 4.07% | 16.93% | 29.66% | 3.89%, 6.29%, 9.12% (274) | 0.23% | 0.43% |  |
| c3_volume__v10__R100 | gatekeeper | 6.09 | 68.0 | 4.71 | 4.09% | 16.82% | 29.57% | 3.88%, 6.21%, 9.61% (822) | 0.24% | 0.24% |  |
| c3_volume__v10__R100 | combined | 6.07 | 67.5 | 4.69 | 4.18% | 17.16% | 30.08% | 4.13%, 6.35%, 9.73% (5480) | 0.25% | 0.09% |  |
| c3_volume__v10__R100 | content_server | 5.57 | 48.0 | 3.82 | 4.96% | 19.67% | 33.97% | 4.96%, 7.10%, 12.04% (548) | 2.40% | 0.42% | badly miscalibrated |
| c3_volume__v10__R100 | validator | 5.89 | 59.5 | 4.45 | 4.66% | 18.53% | 31.58% | 4.48%, 6.68%, 9.67% (300) | 0.28% | 0.45% |  |
| c3_volume__v50__R1 | observer | 4.97 | 31.4 | 3.75 | 8.60% | 31.91% | 53.04% | 8.43%, 11.48%, 19.91% (216) | 1.22% | 0.74% |  |
| c3_volume__v50__R1 | observer_typed | 4.95 | 31.1 | 3.74 | 8.58% | 32.31% | 53.17% | 8.29%, 11.16%, 19.44% (216) | 1.13% | 0.74% |  |
| c3_volume__v50__R1 | first_hop | 4.97 | 31.4 | 3.75 | 8.57% | 31.98% | 53.05% | 8.37%, 11.32%, 20.02% (4320) | 1.13% | 0.16% |  |
| c3_volume__v50__R1 | cred_processor [all records] | 4.97 | 31.4 | 3.75 | 8.58% | 31.98% | 53.02% | 8.35%, 11.38%, 20.45% (3672) | 1.18% | 0.17% |  |
| c3_volume__v50__R1 | cred_processor [C's own transactions] | 4.97 | 31.4 | 3.75 | 8.57% | 31.86% | 53.01% | 8.38%, 11.31%, 19.91% (216) | 1.21% | 0.67% |  |
| c3_volume__v50__R1 | gatekeeper | 4.97 | 31.4 | 3.75 | 8.48% | 32.09% | 53.10% | 8.37%, 11.24%, 19.44% (648) | 1.01% | 0.43% |  |
| c3_volume__v50__R1 | combined | 4.96 | 31.2 | 3.74 | 8.68% | 32.43% | 53.62% | 8.47%, 11.35%, 19.77% (4320) | 1.11% | 0.15% |  |
| c3_volume__v50__R1 | content_server | 4.47 | 22.4 | 2.97 | 9.89% | 36.29% | 58.97% | 9.86%, 12.20%, 16.44% (432) | 3.41% | 0.68% | badly miscalibrated |
| c3_volume__v50__R1 | validator | 4.78 | 27.6 | 3.52 | 9.19% | 34.30% | 55.45% | 8.91%, 12.69%, 13.47% (193) | 0.46% | 0.83% |  |
| c3_volume__v50__R100 | observer | 6.54 | 93.1 | 5.09 | 3.22% | 13.45% | 23.34% | 2.72%, 6.24%, 10.05% (219) | 0.25% | 0.40% |  |
| c3_volume__v50__R100 | observer_typed | 6.52 | 92.1 | 5.08 | 3.21% | 13.50% | 23.48% | 2.79%, 6.24%, 10.50% (219) | 0.26% | 0.41% |  |
| c3_volume__v50__R100 | first_hop | 6.54 | 93.1 | 5.09 | 3.23% | 13.46% | 23.34% | 2.72%, 6.27%, 10.07% (4380) | 0.25% | 0.09% |  |
| c3_volume__v50__R100 | cred_processor [all records] | 6.54 | 93.1 | 5.09 | 3.22% | 13.45% | 23.34% | 2.72%, 6.24%, 10.13% (3723) | 0.25% | 0.10% |  |
| c3_volume__v50__R100 | cred_processor [C's own transactions] | 6.54 | 93.1 | 5.09 | 3.20% | 13.43% | 23.36% | 2.72%, 6.24%, 10.50% (219) | 0.24% | 0.40% |  |
| c3_volume__v50__R100 | gatekeeper | 6.54 | 93.0 | 5.09 | 3.21% | 13.49% | 23.42% | 2.72%, 6.18%, 10.05% (657) | 0.28% | 0.22% |  |
| c3_volume__v50__R100 | combined | 6.53 | 92.3 | 5.07 | 3.29% | 13.68% | 23.74% | 2.84%, 6.27%, 10.09% (4380) | 0.28% | 0.09% |  |
| c3_volume__v50__R100 | content_server | 6.02 | 65.4 | 4.15 | 3.88% | 15.53% | 27.23% | 3.61%, 6.17%, 10.05% (438) | 1.96% | 0.37% |  |
| c3_volume__v50__R100 | validator | 6.34 | 81.2 | 4.83 | 3.67% | 14.78% | 25.33% | 3.47%, 5.73%, 8.23% (231) | 0.25% | 0.40% |  |

## Reliability

Per row, the confidence deciles: mean confidence → hit rate.

- c3_coalition__all__R1, validator_with_node [all records]: 3.8 → 3.6; 4.2 → 4.4; 4.5 → 4.0; 4.7 → 4.3; 4.9 → 4.5; 5.2 → 4.9; 5.4 → 5.0; 5.8 → 5.8; 6.3 → 6.3; 7.6 → 6.7
- c3_coalition__all__R1, validator_with_node [C]: 3.8 → 4.0; 4.2 → 4.6; 4.4 → 4.6; 4.7 → 5.4; 4.9 → 5.6; 5.2 → 6.3; 5.4 → 8.5; 5.8 → 9.1; 6.3 → 10.1; 7.6 → 17.0
- c3_coalition__all__R1, validator_with_node [gatekeeper]: 3.9 → 3.6; 4.3 → 4.2; 4.5 → 4.1; 4.8 → 4.4; 5.0 → 4.9; 5.3 → 4.8; 5.5 → 5.6; 5.9 → 5.9; 6.3 → 5.8; 7.5 → 7.8
- c3_coalition__all__R1, validator_with_node [F or I]: 2.8 → 3.5; 3.0 → 3.9; 3.2 → 4.2; 3.3 → 4.8; 3.4 → 5.1; 3.6 → 5.4; 3.7 → 5.5; 3.9 → 5.7; 4.1 → 5.9; 5.0 → 7.2
- c3_coalition__all__R1, validator_with_node [relay only]: 3.8 → 3.6; 4.2 → 4.5; 4.4 → 3.8; 4.7 → 4.3; 4.9 → 4.4; 5.1 → 4.1; 5.4 → 4.8; 5.7 → 5.7; 6.2 → 6.2; 7.5 → 5.7
- c3_coalition__all__R1, validator_with_node [no role]: 3.8 → 3.4; 4.2 → 4.6; 4.4 → 3.9; 4.7 → 3.9; 4.9 → 4.4; 5.1 → 4.8; 5.4 → 4.5; 5.7 → 5.5; 6.3 → 6.3; 7.5 → 5.6
- c3_coalition__all__R1, first_relay_with_destination [credential path, A with C]: 53.5 → 52.8; 70.2 → 68.5; 87.1 → 84.0; 98.6 → 98.4; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, first_relay_with_destination [F content path, D with F]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, first_relay_with_destination [I content path, G with I]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, first_relays_2 [all records]: 3.2 → 3.3; 3.5 → 3.7; 3.7 → 3.6; 3.9 → 4.4; 4.0 → 4.7; 4.2 → 4.7; 4.4 → 5.2; 4.6 → 5.3; 4.9 → 6.2; 5.7 → 6.2
- c3_coalition__all__R1, first_relays_2 [none held]: 3.2 → 3.1; 3.5 → 3.6; 3.7 → 3.3; 3.9 → 3.9; 4.0 → 4.5; 4.2 → 5.1; 4.4 → 5.2; 4.6 → 5.8; 5.0 → 6.3; 5.7 → 6.3
- c3_coalition__all__R1, first_relays_2 [one held]: 3.2 → 3.5; 3.5 → 4.0; 3.7 → 4.4; 3.9 → 5.8; 4.0 → 4.9; 4.2 → 4.0; 4.4 → 5.1; 4.6 → 3.8; 4.9 → 6.2; 5.7 → 5.6
- c3_coalition__all__R1, first_relays_2 [two held]: 3.2 → 9.4; 3.5 → 0.0; 3.7 → 6.5; 3.8 → 6.5; 4.0 → 9.7; 4.2 → 6.5; 4.4 → 6.5; 4.6 → 0.0; 5.0 → 3.2; 5.7 → 9.7
- c3_coalition__all__R1, first_relays_3 [all records]: 3.2 → 2.7; 3.5 → 3.9; 3.7 → 3.3; 3.9 → 4.7; 4.0 → 4.3; 4.2 → 4.6; 4.4 → 4.9; 4.6 → 5.9; 4.9 → 5.8; 5.7 → 6.3
- c3_coalition__all__R1, first_relays_3 [none held]: 3.2 → 2.9; 3.5 → 4.1; 3.7 → 3.1; 3.9 → 5.1; 4.0 → 4.6; 4.2 → 4.6; 4.4 → 5.1; 4.6 → 5.7; 5.0 → 6.1; 5.7 → 6.3
- c3_coalition__all__R1, first_relays_3 [one held]: 3.2 → 2.5; 3.5 → 3.9; 3.7 → 3.8; 3.9 → 3.8; 4.0 → 3.9; 4.2 → 4.5; 4.4 → 4.5; 4.6 → 6.7; 4.9 → 4.6; 5.7 → 5.7
- c3_coalition__all__R1, first_relays_3 [two held]: 3.4 → 2.2; 3.8 → 3.3; 4.1 → 5.5; 4.5 → 5.5; 4.9 → 5.5; 5.5 → 6.7; 6.0 → 3.3; 6.8 → 4.4; 7.8 → 5.6; 10.2 → 8.9
- c3_coalition__all__R1, first_relays_3 [three held]: 3.3 → 0.0; 3.6 → 0.0; 3.7 → 50.0; 4.0 → 0.0; 4.3 → 0.0; 4.5 → 0.0; 4.6 → 0.0; 5.1 → 0.0; 5.3 → 0.0; 5.9 → 0.0
- c3_coalition__all__R1, first_relays_6 [all records]: 3.2 → 3.0; 3.5 → 3.7; 3.7 → 3.5; 3.9 → 4.1; 4.0 → 5.0; 4.2 → 4.4; 4.4 → 5.1; 4.6 → 4.9; 5.0 → 6.6; 5.7 → 6.3
- c3_coalition__all__R1, first_relays_6 [none held]: 3.2 → 2.8; 3.5 → 3.4; 3.7 → 3.9; 3.9 → 5.2; 4.1 → 5.9; 4.2 → 3.4; 4.4 → 5.4; 4.6 → 5.4; 5.0 → 5.9; 5.7 → 6.0
- c3_coalition__all__R1, first_relays_6 [one held]: 3.2 → 3.8; 3.5 → 4.3; 3.7 → 3.4; 3.9 → 3.2; 4.0 → 4.0; 4.2 → 5.1; 4.4 → 4.7; 4.6 → 4.9; 5.0 → 7.1; 5.7 → 6.3
- c3_coalition__all__R1, first_relays_6 [two held]: 3.2 → 1.3; 3.5 → 3.2; 3.7 → 3.2; 3.9 → 4.6; 4.0 → 5.1; 4.2 → 6.5; 4.4 → 4.8; 4.6 → 4.6; 4.9 → 6.7; 5.7 → 6.5
- c3_coalition__all__R1, first_relays_6 [three held]: 3.4 → 0.0; 3.8 → 2.7; 4.1 → 2.7; 4.5 → 2.7; 4.9 → 0.0; 5.4 → 8.1; 6.1 → 2.7; 6.7 → 5.4; 7.7 → 2.8; 9.6 → 5.6
- c3_coalition__all__R1, second_relays_2 [all records]: 3.2 → 3.1; 3.5 → 3.8; 3.7 → 3.6; 3.9 → 4.1; 4.0 → 4.8; 4.2 → 4.5; 4.4 → 4.8; 4.6 → 5.5; 4.9 → 5.9; 5.7 → 6.3
- c3_coalition__all__R1, second_relays_2 [none held]: 3.2 → 3.1; 3.5 → 3.4; 3.7 → 3.8; 3.9 → 4.4; 4.0 → 4.7; 4.2 → 4.2; 4.4 → 4.8; 4.6 → 4.7; 4.9 → 5.4; 5.7 → 6.7
- c3_coalition__all__R1, second_relays_2 [one held]: 3.4 → 2.8; 3.8 → 2.4; 4.1 → 4.5; 4.5 → 6.1; 4.9 → 6.3; 5.4 → 5.5; 6.0 → 4.9; 6.8 → 4.5; 7.7 → 7.3; 9.9 → 5.9
- c3_coalition__all__R1, second_relays_2 [two held]: 3.3 → 5.6; 3.5 → 0.0; 3.7 → 7.5; 3.9 → 3.8; 4.0 → 5.7; 4.2 → 1.9; 4.5 → 5.7; 4.7 → 7.5; 5.0 → 5.7; 5.7 → 5.7
- c3_coalition__all__R1, second_relays_2 [three held]: 3.3 → 0.0; 3.7 → 0.0; 4.1 → 33.3; 4.3 → 0.0; 4.9 → 0.0; 5.3 → 0.0; 5.6 → 0.0; 5.9 → 0.0; 7.7 → 0.0; 10.2 → 0.0
- c3_coalition__all__R1, second_relays_3 [all records]: 3.2 → 2.9; 3.5 → 3.6; 3.7 → 3.4; 3.9 → 4.6; 4.0 → 4.3; 4.2 → 4.3; 4.4 → 4.8; 4.6 → 5.8; 4.9 → 5.7; 5.7 → 6.3
- c3_coalition__all__R1, second_relays_3 [none held]: 3.2 → 2.8; 3.5 → 3.9; 3.7 → 3.4; 3.9 → 4.7; 4.0 → 4.7; 4.2 → 4.3; 4.4 → 4.7; 4.6 → 5.9; 5.0 → 5.8; 5.7 → 6.0
- c3_coalition__all__R1, second_relays_3 [one held]: 3.2 → 3.2; 3.5 → 3.2; 3.7 → 3.8; 3.9 → 3.7; 4.0 → 4.0; 4.2 → 4.6; 4.4 → 4.3; 4.6 → 6.6; 4.9 → 5.7; 5.8 → 6.6
- c3_coalition__all__R1, second_relays_3 [two held]: 3.4 → 3.5; 3.8 → 7.1; 4.2 → 3.5; 4.4 → 4.5; 4.9 → 1.8; 5.4 → 2.7; 6.0 → 5.4; 6.8 → 0.9; 7.7 → 7.1; 9.6 → 5.4
- c3_coalition__all__R1, second_relays_3 [three held]: 3.4 → 0.0; 3.7 → 0.0; 3.9 → 0.0; 4.0 → 0.0; 4.2 → 0.0; 4.3 → 16.7; 4.5 → 0.0; 4.6 → 0.0; 4.9 → 0.0; 5.7 → 16.7
- c3_coalition__all__R1, second_relays_6 [all records]: 3.2 → 2.7; 3.6 → 4.4; 3.7 → 3.6; 3.9 → 3.9; 4.1 → 4.7; 4.2 → 4.6; 4.4 → 5.7; 4.7 → 5.1; 5.0 → 5.3; 5.8 → 6.5
- c3_coalition__all__R1, second_relays_6 [none held]: 3.2 → 2.6; 3.5 → 3.5; 3.7 → 3.1; 3.9 → 4.4; 4.1 → 4.7; 4.2 → 4.9; 4.4 → 5.8; 4.7 → 5.8; 5.0 → 4.8; 5.8 → 5.8
- c3_coalition__all__R1, second_relays_6 [one held]: 3.4 → 3.8; 3.8 → 3.9; 4.1 → 4.7; 4.5 → 4.4; 4.9 → 6.2; 5.5 → 5.5; 6.1 → 3.8; 6.8 → 4.9; 7.7 → 3.9; 9.9 → 6.3
- c3_coalition__all__R1, second_relays_6 [two held]: 4.8 → 3.4; 5.4 → 5.2; 5.8 → 2.4; 6.2 → 3.9; 6.6 → 3.9; 7.0 → 4.7; 7.4 → 4.2; 8.0 → 6.6; 8.8 → 2.9; 10.9 → 8.1
- c3_coalition__all__R1, second_relays_6 [three held]: 3.3 → 1.8; 3.6 → 5.5; 3.7 → 5.5; 3.9 → 5.5; 4.1 → 9.1; 4.3 → 0.0; 4.5 → 5.5; 4.7 → 3.6; 5.0 → 9.1; 5.8 → 3.6
- c3_coalition__all__R1, gatekeepers_2: 3.2 → 3.2; 3.5 → 3.2; 3.7 → 3.7; 3.9 → 3.9; 4.1 → 4.6; 4.2 → 5.0; 4.4 → 5.2; 4.6 → 5.6; 5.0 → 5.2; 5.7 → 6.8
- c3_coalition__all__R1, gatekeepers_3: 3.2 → 2.8; 3.5 → 3.5; 3.7 → 3.6; 3.9 → 3.6; 4.1 → 4.7; 4.2 → 5.1; 4.4 → 5.6; 4.6 → 4.9; 5.0 → 5.4; 5.8 → 6.7
- c3_coalition__all__R1, f_with_i: 3.8 → 4.1; 4.3 → 4.7; 4.5 → 5.2; 4.8 → 5.2; 5.0 → 4.4; 5.3 → 5.5; 5.5 → 6.4; 5.9 → 6.1; 6.4 → 7.3; 7.7 → 8.1
- c3_coalition__all__R1, nodes_1 [all records]: 3.2 → 2.5; 3.5 → 3.7; 3.7 → 3.9; 3.9 → 4.5; 4.0 → 4.3; 4.2 → 5.0; 4.4 → 4.4; 4.6 → 5.3; 4.9 → 6.4; 5.7 → 6.5
- c3_coalition__all__R1, nodes_1 [destination only]: 3.4 → 2.3; 3.8 → 7.3; 4.1 → 5.0; 4.5 → 7.8; 5.0 → 4.6; 5.5 → 0.9; 6.1 → 4.1; 6.9 → 5.5; 7.8 → 7.8; 10.1 → 7.3
- c3_coalition__all__R1, nodes_1 [timing roles only]: 3.2 → 2.4; 3.5 → 4.8; 3.7 → 3.2; 3.9 → 4.1; 4.0 → 3.9; 4.2 → 4.3; 4.4 → 5.2; 4.6 → 5.2; 4.9 → 7.8; 5.7 → 5.9
- c3_coalition__all__R1, nodes_1 [no role]: 3.2 → 2.8; 3.5 → 3.3; 3.7 → 3.6; 3.9 → 5.5; 4.0 → 3.8; 4.2 → 4.9; 4.4 → 3.9; 4.6 → 4.6; 5.0 → 5.7; 5.7 → 7.0
- c3_coalition__all__R1, nodes_2 [all records]: 3.2 → 3.3; 3.5 → 3.4; 3.7 → 4.3; 3.9 → 4.4; 4.1 → 4.2; 4.3 → 5.8; 4.5 → 5.1; 4.7 → 5.6; 5.1 → 5.1; 26.1 → 26.6
- c3_coalition__all__R1, nodes_2 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_2 [credential path held at both ends]: 47.2 → 50.0; 63.2 → 60.0; 82.4 → 90.0; 98.2 → 88.9; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_2 [destination and second relay]: 26.4 → 20.0; 34.7 → 28.0; 39.3 → 41.7; 43.6 → 37.5; 48.8 → 54.2; 52.3 → 54.2; 57.7 → 66.7; 65.6 → 79.2; 78.5 → 75.0; 99.3 → 95.8
- c3_coalition__all__R1, nodes_2 [destination only]: 3.4 → 4.1; 3.8 → 3.2; 4.2 → 5.6; 4.5 → 6.1; 5.0 → 5.0; 5.6 → 4.4; 6.2 → 5.9; 7.0 → 4.7; 8.1 → 4.1; 11.5 → 7.6
- c3_coalition__all__R1, nodes_2 [timing roles only]: 3.2 → 3.5; 3.5 → 2.2; 3.7 → 4.1; 3.9 → 4.5; 4.0 → 5.2; 4.2 → 5.8; 4.4 → 5.0; 4.6 → 5.5; 5.0 → 5.4; 5.8 → 6.7
- c3_coalition__all__R1, nodes_2 [no role]: 3.2 → 1.9; 3.5 → 5.0; 3.7 → 5.4; 3.9 → 4.1; 4.0 → 3.3; 4.2 → 4.6; 4.4 → 4.1; 4.6 → 5.2; 4.9 → 6.3; 5.7 → 5.4
- c3_coalition__all__R1, nodes_3 [all records]: 3.3 → 3.6; 3.6 → 3.4; 3.8 → 4.7; 3.9 → 3.9; 4.1 → 4.5; 4.3 → 5.4; 4.5 → 4.7; 4.8 → 5.9; 5.4 → 5.2; 62.1 → 61.3
- c3_coalition__all__R1, nodes_3 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_3 [credential path held at both ends]: 57.9 → 70.0; 79.7 → 83.3; 95.3 → 86.7; 99.9 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_3 [destination and second relay]: 28.8 → 21.8; 36.3 → 37.0; 40.8 → 50.0; 46.2 → 44.4; 51.4 → 46.3; 55.6 → 40.7; 61.4 → 57.4; 70.8 → 66.7; 82.4 → 79.6; 99.2 → 100.0
- c3_coalition__all__R1, nodes_3 [destination only]: 3.3 → 4.8; 3.6 → 4.6; 3.8 → 4.3; 3.9 → 3.9; 4.1 → 3.4; 4.3 → 4.8; 4.5 → 5.3; 4.8 → 4.1; 5.2 → 5.5; 7.4 → 6.6
- c3_coalition__all__R1, nodes_3 [timing roles only]: 3.2 → 3.5; 3.5 → 3.0; 3.7 → 4.3; 3.9 → 4.2; 4.1 → 5.0; 4.2 → 5.0; 4.4 → 4.9; 4.6 → 5.0; 5.0 → 6.2; 6.1 → 5.3
- c3_coalition__all__R1, nodes_3 [no role]: 3.2 → 1.9; 3.6 → 4.3; 3.7 → 3.8; 3.9 → 4.3; 4.0 → 3.3; 4.2 → 2.4; 4.4 → 7.2; 4.6 → 5.3; 4.9 → 6.2; 5.7 → 6.7
- c3_coalition__all__R1, nodes_4 [all records]: 3.3 → 3.8; 3.6 → 3.3; 3.8 → 3.9; 4.0 → 5.0; 4.2 → 5.0; 4.4 → 5.8; 4.7 → 6.0; 5.2 → 5.4; 24.8 → 24.4; 97.6 → 97.7
- c3_coalition__all__R1, nodes_4 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_4 [credential path held at both ends]: 51.0 → 49.2; 66.2 → 63.9; 83.6 → 77.0; 97.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_4 [destination and second relay]: 28.0 → 17.3; 34.5 → 42.3; 39.3 → 41.3; 43.5 → 43.3; 48.3 → 55.8; 53.7 → 48.1; 60.3 → 68.3; 69.6 → 79.8; 83.5 → 85.6; 99.7 → 100.0
- c3_coalition__all__R1, nodes_4 [destination only]: 3.2 → 4.7; 3.6 → 3.7; 3.8 → 3.5; 3.9 → 6.0; 4.1 → 4.3; 4.3 → 3.7; 4.5 → 6.2; 4.8 → 6.0; 5.3 → 4.9; 8.3 → 7.6
- c3_coalition__all__R1, nodes_4 [timing roles only]: 3.2 → 3.8; 3.5 → 3.0; 3.7 → 3.8; 3.9 → 5.3; 4.1 → 4.5; 4.2 → 5.6; 4.4 → 5.9; 4.7 → 6.0; 5.0 → 5.7; 7.1 → 5.6
- c3_coalition__all__R1, nodes_4 [no role]: 3.2 → 1.2; 3.6 → 1.2; 3.8 → 0.0; 3.9 → 2.4; 4.1 → 6.0; 4.3 → 4.8; 4.5 → 7.1; 4.7 → 4.8; 5.0 → 4.8; 5.7 → 8.3
- c3_coalition__all__R1, nodes_5 [all records]: 3.3 → 3.3; 3.6 → 4.5; 3.9 → 3.2; 4.1 → 4.5; 4.3 → 4.3; 4.6 → 5.6; 5.1 → 6.3; 18.6 → 17.5; 84.0 → 82.8; 100.0 → 100.0
- c3_coalition__all__R1, nodes_5 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_5 [credential path held at both ends]: 52.6 → 51.0; 66.7 → 69.6; 83.2 → 80.4; 98.3 → 97.1; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_5 [destination and second relay]: 28.2 → 22.8; 36.0 → 38.6; 41.1 → 39.9; 45.8 → 51.3; 50.7 → 41.1; 56.2 → 57.6; 62.7 → 62.0; 72.1 → 77.2; 89.0 → 90.4; 100.0 → 100.0
- c3_coalition__all__R1, nodes_5 [destination only]: 3.2 → 2.8; 3.6 → 3.0; 3.8 → 4.7; 3.9 → 3.2; 4.1 → 3.6; 4.3 → 4.1; 4.5 → 7.3; 4.9 → 7.1; 5.4 → 6.7; 8.9 → 6.7
- c3_coalition__all__R1, nodes_5 [timing roles only]: 3.2 → 3.2; 3.6 → 3.9; 3.7 → 4.5; 3.9 → 3.5; 4.1 → 4.8; 4.2 → 4.5; 4.4 → 3.8; 4.7 → 5.4; 5.0 → 5.9; 7.4 → 5.0
- c3_coalition__all__R1, nodes_5 [no role]: 3.4 → 5.1; 3.8 → 2.6; 4.0 → 2.6; 4.5 → 5.1; 4.9 → 5.1; 5.3 → 5.1; 5.8 → 5.1; 6.6 → 12.8; 7.7 → 2.6; 9.6 → 10.5
- c3_coalition__all__R1, nodes_6 [all records]: 3.3 → 3.4; 3.7 → 3.6; 4.0 → 4.1; 4.2 → 4.7; 4.5 → 5.7; 5.0 → 5.8; 15.7 → 16.3; 69.5 → 69.3; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_6 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_6 [credential path held at both ends]: 50.7 → 48.2; 64.3 → 71.6; 79.7 → 87.9; 97.1 → 95.7; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R1, nodes_6 [destination and second relay]: 29.6 → 24.5; 36.3 → 37.5; 41.4 → 49.0; 46.1 → 47.3; 50.7 → 45.9; 55.9 → 59.9; 62.8 → 62.3; 72.6 → 74.9; 87.6 → 88.9; 100.0 → 100.0
- c3_coalition__all__R1, nodes_6 [destination only]: 3.2 → 3.3; 3.6 → 3.5; 3.8 → 3.3; 4.0 → 4.5; 4.1 → 4.7; 4.3 → 5.1; 4.6 → 7.6; 4.9 → 6.8; 5.5 → 6.2; 9.0 → 8.0
- c3_coalition__all__R1, nodes_6 [timing roles only]: 3.3 → 2.8; 3.6 → 4.8; 3.8 → 3.1; 3.9 → 4.0; 4.1 → 3.4; 4.3 → 4.8; 4.5 → 4.8; 4.7 → 6.1; 5.0 → 5.9; 7.2 → 5.9
- c3_coalition__all__R1, nodes_6 [no role]: 3.5 → 7.1; 4.0 → 7.1; 4.4 → 0.0; 5.0 → 0.0; 5.7 → 7.1; 6.1 → 14.3; 6.5 → 0.0; 7.2 → 14.3; 7.9 → 0.0; 10.6 → 0.0
- c3_coalition__all__R100, validator_with_node [all records]: 2.2 → 2.3; 2.4 → 2.7; 2.5 → 2.9; 2.6 → 2.7; 2.8 → 3.0; 2.9 → 2.8; 3.0 → 2.8; 3.2 → 2.8; 3.5 → 2.9; 4.2 → 3.5
- c3_coalition__all__R100, validator_with_node [C]: 2.2 → 2.1; 2.4 → 2.3; 2.5 → 3.3; 2.6 → 2.9; 2.7 → 3.3; 2.9 → 3.2; 3.0 → 4.5; 3.2 → 5.7; 3.5 → 7.6; 4.2 → 12.2
- c3_coalition__all__R100, validator_with_node [gatekeeper]: 2.2 → 2.1; 2.4 → 2.6; 2.6 → 2.8; 2.7 → 2.8; 2.8 → 2.9; 2.9 → 3.0; 3.0 → 2.8; 3.2 → 3.1; 3.4 → 3.2; 4.0 → 3.8
- c3_coalition__all__R100, validator_with_node [F or I]: 1.5 → 2.6; 1.6 → 2.6; 1.7 → 2.9; 1.8 → 2.7; 1.8 → 2.5; 1.9 → 3.1; 2.0 → 3.1; 2.1 → 2.9; 2.2 → 2.9; 2.6 → 3.8
- c3_coalition__all__R100, validator_with_node [relay only]: 2.2 → 2.4; 2.4 → 2.7; 2.5 → 3.0; 2.6 → 2.8; 2.7 → 2.9; 2.9 → 2.6; 3.0 → 2.7; 3.2 → 2.5; 3.5 → 2.5; 4.1 → 2.7
- c3_coalition__all__R100, validator_with_node [no role]: 2.2 → 2.3; 2.4 → 2.6; 2.5 → 2.9; 2.6 → 2.8; 2.7 → 3.1; 2.9 → 2.9; 3.0 → 2.6; 3.2 → 2.5; 3.5 → 2.5; 4.1 → 2.8
- c3_coalition__all__R100, first_relay_with_destination [credential path, A with C]: 46.0 → 43.9; 56.9 → 56.3; 66.1 → 63.8; 76.3 → 74.0; 88.2 → 86.6; 97.6 → 97.1; 100.0 → 99.8; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, first_relay_with_destination [F content path, D with F]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, first_relay_with_destination [I content path, G with I]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, first_relays_2 [all records]: 1.8 → 2.0; 2.0 → 1.8; 2.1 → 2.4; 2.1 → 1.9; 2.2 → 2.5; 2.3 → 2.3; 2.4 → 2.9; 2.5 → 2.7; 2.7 → 2.8; 3.1 → 3.4
- c3_coalition__all__R100, first_relays_2 [none held]: 1.8 → 2.2; 2.0 → 1.7; 2.1 → 2.3; 2.1 → 2.3; 2.2 → 2.3; 2.3 → 2.3; 2.4 → 2.8; 2.5 → 2.8; 2.7 → 2.8; 3.1 → 3.3
- c3_coalition__all__R100, first_relays_2 [one held]: 1.9 → 2.3; 2.1 → 2.3; 2.2 → 2.5; 2.4 → 1.8; 2.7 → 1.9; 3.1 → 1.1; 3.5 → 2.1; 3.9 → 2.7; 4.4 → 2.9; 5.6 → 4.6
- c3_coalition__all__R100, first_relays_2 [two held]: 1.9 → 0.0; 2.1 → 0.0; 2.3 → 4.3; 2.4 → 2.1; 2.7 → 2.1; 3.1 → 0.0; 3.5 → 0.0; 3.9 → 6.5; 4.4 → 2.2; 5.6 → 0.0
- c3_coalition__all__R100, first_relays_3 [all records]: 1.8 → 2.1; 2.0 → 1.7; 2.1 → 2.2; 2.1 → 2.1; 2.2 → 2.3; 2.3 → 2.3; 2.4 → 2.7; 2.5 → 3.1; 2.7 → 2.7; 3.1 → 3.3
- c3_coalition__all__R100, first_relays_3 [none held]: 1.8 → 2.6; 2.0 → 1.7; 2.1 → 2.0; 2.1 → 2.1; 2.2 → 2.3; 2.3 → 2.2; 2.4 → 2.7; 2.5 → 2.7; 2.7 → 2.8; 3.1 → 3.4
- c3_coalition__all__R100, first_relays_3 [one held]: 1.8 → 1.5; 2.0 → 1.8; 2.1 → 2.3; 2.1 → 2.2; 2.2 → 2.3; 2.3 → 2.7; 2.4 → 2.4; 2.5 → 3.6; 2.7 → 2.5; 3.0 → 2.8
- c3_coalition__all__R100, first_relays_3 [two held]: 1.8 → 1.5; 2.0 → 1.5; 2.1 → 2.2; 2.1 → 1.5; 2.2 → 3.7; 2.3 → 0.7; 2.4 → 3.0; 2.5 → 4.4; 2.7 → 3.7; 3.0 → 5.9
- c3_coalition__all__R100, first_relays_3 [three held]: 1.7 → 0.0; 1.9 → 0.0; 2.0 → 0.0; 2.2 → 0.0; 2.2 → 0.0; 2.6 → 0.0; 3.1 → 0.0; 3.5 → 0.0; 5.1 → 0.0; 6.0 → 0.0
- c3_coalition__all__R100, first_relays_6 [all records]: 1.8 → 1.8; 2.0 → 2.0; 2.1 → 2.0; 2.1 → 2.1; 2.2 → 2.2; 2.3 → 2.6; 2.4 → 2.6; 2.5 → 2.8; 2.7 → 3.0; 3.1 → 3.3
- c3_coalition__all__R100, first_relays_6 [none held]: 1.8 → 1.6; 2.0 → 0.9; 2.1 → 1.7; 2.1 → 1.9; 2.2 → 2.3; 2.3 → 3.4; 2.4 → 2.9; 2.5 → 2.9; 2.7 → 2.9; 3.1 → 3.8
- c3_coalition__all__R100, first_relays_6 [one held]: 1.8 → 2.0; 2.0 → 2.5; 2.1 → 2.3; 2.1 → 2.5; 2.2 → 2.4; 2.3 → 1.9; 2.4 → 2.9; 2.5 → 2.8; 2.7 → 3.2; 3.0 → 2.6
- c3_coalition__all__R100, first_relays_6 [two held]: 1.8 → 1.6; 2.0 → 2.3; 2.1 → 1.9; 2.1 → 1.2; 2.2 → 1.6; 2.3 → 2.8; 2.4 → 1.8; 2.5 → 3.2; 2.7 → 3.0; 3.1 → 4.0
- c3_coalition__all__R100, first_relays_6 [three held]: 2.7 → 1.9; 3.1 → 0.0; 3.3 → 7.7; 3.5 → 3.8; 3.7 → 3.8; 4.0 → 1.9; 4.2 → 1.9; 4.4 → 1.9; 4.9 → 0.0; 5.8 → 5.8
- c3_coalition__all__R100, second_relays_2 [all records]: 1.8 → 2.0; 2.0 → 1.7; 2.1 → 2.1; 2.1 → 2.4; 2.2 → 2.3; 2.3 → 2.8; 2.4 → 2.3; 2.5 → 2.8; 2.7 → 2.8; 3.1 → 3.5
- c3_coalition__all__R100, second_relays_2 [none held]: 1.8 → 2.0; 2.0 → 1.7; 2.1 → 2.0; 2.1 → 2.6; 2.2 → 2.6; 2.3 → 2.4; 2.4 → 2.2; 2.5 → 3.1; 2.7 → 2.9; 3.0 → 3.2
- c3_coalition__all__R100, second_relays_2 [one held]: 1.9 → 1.7; 2.1 → 2.0; 2.3 → 2.8; 2.5 → 2.7; 2.7 → 2.4; 3.1 → 3.4; 3.5 → 2.1; 3.8 → 2.3; 4.3 → 2.3; 5.6 → 3.0
- c3_coalition__all__R100, second_relays_2 [two held]: 1.9 → 2.3; 2.1 → 2.3; 2.2 → 1.1; 2.4 → 1.2; 2.7 → 3.5; 3.1 → 1.2; 3.5 → 2.3; 3.8 → 1.2; 4.3 → 3.5; 5.4 → 4.7
- c3_coalition__all__R100, second_relays_2 [three held]: 2.1 → 0.0; 2.3 → 0.0; 3.6 → 0.0; 5.3 → 0.0; 6.3 → 0.0; 7.7 → 0.0; 8.5 → 0.0; 8.8 → 0.0; 12.2 → 0.0; 13.5 → 0.0
- c3_coalition__all__R100, second_relays_3 [all records]: 1.8 → 2.1; 2.0 → 2.3; 2.1 → 2.2; 2.1 → 2.4; 2.2 → 1.9; 2.3 → 2.6; 2.4 → 3.0; 2.5 → 2.5; 2.7 → 3.2; 3.1 → 3.4
- c3_coalition__all__R100, second_relays_3 [none held]: 1.8 → 2.6; 2.0 → 2.1; 2.1 → 2.1; 2.1 → 2.6; 2.2 → 1.6; 2.3 → 2.2; 2.4 → 3.0; 2.5 → 2.7; 2.7 → 3.3; 3.1 → 3.9
- c3_coalition__all__R100, second_relays_3 [one held]: 1.8 → 1.2; 2.0 → 2.5; 2.1 → 2.4; 2.1 → 1.8; 2.2 → 2.4; 2.3 → 2.9; 2.4 → 3.4; 2.5 → 2.3; 2.7 → 2.8; 3.1 → 2.7
- c3_coalition__all__R100, second_relays_3 [two held]: 1.9 → 3.3; 2.1 → 2.7; 2.3 → 2.7; 2.4 → 1.6; 2.7 → 4.9; 3.1 → 2.7; 3.5 → 2.7; 3.9 → 2.2; 4.4 → 2.7; 5.6 → 3.3
- c3_coalition__all__R100, second_relays_3 [three held]: 1.8 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.1 → 0.0; 2.2 → 10.0; 2.3 → 0.0; 2.4 → 11.1; 2.5 → 0.0; 2.8 → 0.0; 3.3 → 0.0
- c3_coalition__all__R100, second_relays_6 [all records]: 1.8 → 1.9; 2.0 → 2.2; 2.1 → 2.3; 2.2 → 2.2; 2.2 → 2.3; 2.3 → 2.4; 2.4 → 3.0; 2.5 → 2.8; 2.7 → 2.9; 3.1 → 3.6
- c3_coalition__all__R100, second_relays_6 [none held]: 1.8 → 2.1; 2.0 → 2.1; 2.1 → 2.4; 2.2 → 2.1; 2.2 → 2.2; 2.3 → 2.3; 2.4 → 2.3; 2.5 → 2.7; 2.7 → 2.6; 3.1 → 3.1
- c3_coalition__all__R100, second_relays_6 [one held]: 1.8 → 2.0; 2.0 → 2.0; 2.1 → 2.5; 2.2 → 2.3; 2.2 → 2.0; 2.3 → 2.9; 2.4 → 3.4; 2.5 → 3.2; 2.7 → 2.7; 3.1 → 3.7
- c3_coalition__all__R100, second_relays_6 [two held]: 2.8 → 1.4; 3.2 → 2.9; 3.4 → 1.2; 3.6 → 2.4; 3.8 → 3.3; 4.0 → 2.6; 4.2 → 3.5; 4.5 → 1.7; 5.0 → 3.6; 6.2 → 4.3
- c3_coalition__all__R100, second_relays_6 [three held]: 2.9 → 2.4; 3.2 → 0.0; 3.4 → 2.4; 3.6 → 1.2; 3.8 → 3.5; 4.0 → 2.4; 4.2 → 0.0; 4.5 → 0.0; 4.9 → 2.4; 6.0 → 4.7
- c3_coalition__all__R100, gatekeepers_2: 1.8 → 2.0; 2.0 → 2.1; 2.1 → 2.2; 2.1 → 1.9; 2.2 → 2.2; 2.3 → 2.1; 2.4 → 2.7; 2.5 → 2.9; 2.7 → 3.2; 3.1 → 3.3
- c3_coalition__all__R100, gatekeepers_3: 1.8 → 1.9; 2.0 → 2.2; 2.1 → 1.7; 2.1 → 2.6; 2.2 → 2.0; 2.3 → 1.9; 2.4 → 3.0; 2.5 → 2.7; 2.7 → 3.1; 3.1 → 3.3
- c3_coalition__all__R100, f_with_i: 2.2 → 2.0; 2.4 → 2.7; 2.6 → 2.6; 2.7 → 2.4; 2.8 → 3.1; 2.9 → 3.0; 3.1 → 2.6; 3.2 → 3.7; 3.5 → 4.0; 4.2 → 3.8
- c3_coalition__all__R100, nodes_1 [all records]: 1.8 → 2.0; 2.0 → 1.9; 2.1 → 2.1; 2.1 → 2.1; 2.2 → 2.4; 2.3 → 2.4; 2.4 → 2.7; 2.5 → 2.8; 2.7 → 2.9; 3.1 → 3.4
- c3_coalition__all__R100, nodes_1 [destination only]: 1.9 → 2.3; 2.1 → 2.3; 2.3 → 3.3; 2.5 → 3.7; 2.8 → 4.0; 3.1 → 3.7; 3.6 → 1.3; 4.0 → 2.3; 4.5 → 2.3; 5.6 → 2.3
- c3_coalition__all__R100, nodes_1 [timing roles only]: 1.8 → 1.7; 2.0 → 1.6; 2.1 → 2.0; 2.1 → 2.3; 2.2 → 1.7; 2.3 → 2.5; 2.4 → 3.2; 2.5 → 2.7; 2.7 → 3.1; 3.1 → 3.5
- c3_coalition__all__R100, nodes_1 [no role]: 1.8 → 2.1; 2.0 → 2.1; 2.0 → 2.3; 2.1 → 1.9; 2.2 → 2.9; 2.3 → 2.0; 2.4 → 2.3; 2.5 → 2.7; 2.7 → 2.7; 3.1 → 3.3
- c3_coalition__all__R100, nodes_2 [all records]: 1.8 → 2.3; 2.0 → 1.8; 2.1 → 2.2; 2.2 → 2.4; 2.2 → 2.3; 2.3 → 2.4; 2.4 → 2.9; 2.5 → 3.0; 2.7 → 3.1; 20.6 → 20.5
- c3_coalition__all__R100, nodes_2 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_2 [credential path held at both ends]: 43.2 → 43.8; 54.6 → 68.8; 61.6 → 62.5; 70.8 → 62.5; 80.7 → 75.0; 92.5 → 100.0; 99.2 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_2 [destination and second relay]: 19.8 → 17.2; 24.6 → 17.2; 28.4 → 27.6; 31.6 → 20.7; 34.3 → 44.8; 37.3 → 21.4; 41.8 → 39.3; 47.0 → 53.6; 54.5 → 57.1; 72.9 → 85.7
- c3_coalition__all__R100, nodes_2 [destination only]: 1.8 → 2.5; 2.0 → 3.1; 2.1 → 2.3; 2.1 → 1.9; 2.2 → 2.9; 2.3 → 1.9; 2.4 → 2.9; 2.6 → 3.3; 2.7 → 3.3; 3.8 → 3.3
- c3_coalition__all__R100, nodes_2 [timing roles only]: 1.8 → 2.2; 2.0 → 1.5; 2.1 → 2.6; 2.1 → 2.6; 2.2 → 2.2; 2.3 → 2.5; 2.4 → 2.5; 2.5 → 3.1; 2.7 → 3.0; 3.1 → 3.3
- c3_coalition__all__R100, nodes_2 [no role]: 1.8 → 1.7; 2.0 → 2.2; 2.0 → 1.1; 2.1 → 2.3; 2.2 → 1.9; 2.3 → 2.3; 2.4 → 4.0; 2.5 → 2.0; 2.6 → 2.6; 3.0 → 3.3
- c3_coalition__all__R100, nodes_3 [all records]: 1.8 → 2.0; 2.0 → 2.2; 2.1 → 1.6; 2.2 → 2.5; 2.3 → 2.4; 2.4 → 2.3; 2.5 → 2.8; 2.6 → 3.0; 3.0 → 3.4; 59.0 → 58.4
- c3_coalition__all__R100, nodes_3 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_3 [credential path held at both ends]: 47.0 → 42.0; 56.8 → 52.0; 64.6 → 64.0; 76.8 → 72.0; 89.0 → 86.0; 97.6 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_3 [destination and second relay]: 20.8 → 24.7; 25.6 → 41.9; 28.9 → 22.6; 31.8 → 29.0; 35.1 → 34.4; 38.7 → 39.8; 42.7 → 40.9; 47.8 → 46.2; 56.2 → 55.9; 76.9 → 72.0
- c3_coalition__all__R100, nodes_3 [destination only]: 1.8 → 1.4; 2.0 → 2.1; 2.1 → 1.4; 2.2 → 2.7; 2.2 → 2.8; 2.3 → 1.7; 2.4 → 2.7; 2.6 → 4.6; 2.8 → 3.4; 4.3 → 3.4
- c3_coalition__all__R100, nodes_3 [timing roles only]: 1.8 → 2.1; 2.0 → 2.4; 2.1 → 1.6; 2.1 → 2.1; 2.2 → 2.3; 2.3 → 2.4; 2.4 → 2.3; 2.5 → 2.4; 2.7 → 3.0; 3.3 → 3.6
- c3_coalition__all__R100, nodes_3 [no role]: 1.8 → 1.9; 2.0 → 2.5; 2.1 → 2.0; 2.1 → 2.2; 2.2 → 1.4; 2.3 → 4.2; 2.4 → 2.5; 2.5 → 3.9; 2.7 → 2.2; 3.1 → 2.5
- c3_coalition__all__R100, nodes_4 [all records]: 1.8 → 1.9; 2.0 → 2.1; 2.1 → 2.2; 2.2 → 2.3; 2.3 → 3.0; 2.4 → 2.9; 2.6 → 2.8; 2.9 → 3.4; 19.5 → 16.9; 93.6 → 92.3
- c3_coalition__all__R100, nodes_4 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_4 [credential path held at both ends]: 46.1 → 46.7; 55.9 → 63.3; 64.2 → 67.8; 72.3 → 76.7; 84.1 → 84.4; 95.3 → 93.3; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_4 [destination and second relay]: 20.7 → 19.3; 25.5 → 22.4; 28.4 → 28.6; 31.2 → 24.8; 34.7 → 36.0; 38.2 → 42.2; 42.1 → 41.6; 47.7 → 44.1; 55.8 → 45.0; 79.3 → 80.0
- c3_coalition__all__R100, nodes_4 [destination only]: 1.8 → 1.9; 2.0 → 2.0; 2.1 → 1.9; 2.2 → 2.8; 2.3 → 2.9; 2.4 → 4.2; 2.5 → 2.4; 2.6 → 2.5; 2.9 → 3.7; 4.7 → 3.6
- c3_coalition__all__R100, nodes_4 [timing roles only]: 1.8 → 2.0; 2.0 → 2.1; 2.1 → 2.3; 2.2 → 2.4; 2.2 → 1.6; 2.3 → 3.4; 2.4 → 2.8; 2.5 → 2.4; 2.7 → 3.7; 6.9 → 2.8
- c3_coalition__all__R100, nodes_4 [no role]: 1.9 → 3.2; 2.1 → 3.2; 2.3 → 3.8; 2.4 → 2.5; 2.7 → 2.5; 3.1 → 1.3; 3.5 → 2.5; 3.9 → 1.9; 4.3 → 4.5; 5.6 → 1.9
- c3_coalition__all__R100, nodes_5 [all records]: 1.9 → 1.8; 2.0 → 2.0; 2.1 → 2.3; 2.3 → 1.9; 2.4 → 2.9; 2.5 → 2.8; 2.8 → 3.2; 12.4 → 11.1; 67.8 → 66.5; 100.0 → 100.0
- c3_coalition__all__R100, nodes_5 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_5 [credential path held at both ends]: 45.0 → 46.6; 55.5 → 56.1; 64.9 → 65.5; 74.2 → 73.0; 85.4 → 88.5; 96.2 → 98.0; 100.0 → 98.6; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_5 [destination and second relay]: 20.5 → 17.6; 25.3 → 24.5; 28.5 → 28.6; 31.4 → 32.7; 34.3 → 33.1; 37.6 → 34.7; 41.4 → 39.6; 46.9 → 49.6; 55.3 → 47.1; 80.8 → 80.3
- c3_coalition__all__R100, nodes_5 [destination only]: 1.8 → 2.2; 2.0 → 2.2; 2.1 → 1.0; 2.2 → 3.2; 2.3 → 2.2; 2.4 → 2.3; 2.5 → 2.3; 2.6 → 3.3; 3.0 → 4.2; 5.3 → 4.5
- c3_coalition__all__R100, nodes_5 [timing roles only]: 1.8 → 1.5; 2.0 → 2.2; 2.1 → 2.4; 2.2 → 2.0; 2.2 → 1.6; 2.3 → 2.6; 2.4 → 2.9; 2.5 → 3.2; 2.7 → 2.5; 6.0 → 3.2
- c3_coalition__all__R100, nodes_5 [no role]: 1.9 → 3.1; 2.1 → 4.7; 2.3 → 1.6; 2.4 → 0.0; 2.7 → 6.2; 3.0 → 0.0; 3.5 → 6.2; 3.9 → 1.6; 4.3 → 1.6; 5.5 → 0.0
- c3_coalition__all__R100, nodes_6 [all records]: 1.9 → 2.1; 2.1 → 1.9; 2.2 → 2.2; 2.3 → 2.7; 2.5 → 3.1; 2.7 → 3.0; 11.2 → 8.7; 49.5 → 45.8; 99.0 → 98.7; 100.0 → 100.0
- c3_coalition__all__R100, nodes_6 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_6 [credential path held at both ends]: 45.0 → 42.4; 56.6 → 57.6; 66.1 → 65.9; 75.8 → 69.4; 87.4 → 83.8; 97.0 → 94.9; 99.9 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R100, nodes_6 [destination and second relay]: 20.5 → 17.9; 25.5 → 22.6; 28.9 → 27.6; 32.0 → 31.7; 35.2 → 34.6; 38.7 → 36.2; 42.9 → 39.6; 48.5 → 39.6; 56.9 → 58.2; 83.8 → 81.8
- c3_coalition__all__R100, nodes_6 [destination only]: 1.8 → 2.0; 2.0 → 2.0; 2.1 → 2.0; 2.2 → 3.0; 2.3 → 2.4; 2.4 → 3.7; 2.5 → 2.0; 2.6 → 2.4; 3.0 → 3.9; 5.3 → 2.7
- c3_coalition__all__R100, nodes_6 [timing roles only]: 1.8 → 2.3; 2.0 → 2.0; 2.1 → 1.6; 2.2 → 2.0; 2.3 → 1.9; 2.3 → 3.0; 2.4 → 3.8; 2.6 → 3.0; 2.8 → 2.7; 8.2 → 2.3
- c3_coalition__all__R100, nodes_6 [no role]: 1.8 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.2 → 0.0; 2.2 → 0.0; 2.3 → 0.0; 2.4 → 3.8; 2.5 → 3.8; 2.7 → 0.0; 3.1 → 3.8
- c3_coalition__all__R300, validator_with_node [all records]: 1.2 → 1.2; 1.3 → 1.4; 1.4 → 1.3; 1.5 → 1.3; 1.5 → 1.3; 1.6 → 1.4; 1.7 → 1.6; 1.8 → 1.6; 1.9 → 1.7; 2.3 → 1.8
- c3_coalition__all__R300, validator_with_node [C]: 1.2 → 1.6; 1.3 → 1.7; 1.4 → 1.5; 1.5 → 1.8; 1.5 → 2.2; 1.6 → 2.2; 1.7 → 2.5; 1.8 → 3.1; 1.9 → 4.5; 2.3 → 7.5
- c3_coalition__all__R300, validator_with_node [gatekeeper]: 1.3 → 1.1; 1.4 → 1.4; 1.4 → 1.5; 1.5 → 1.4; 1.5 → 1.5; 1.6 → 1.4; 1.7 → 1.6; 1.7 → 1.5; 1.9 → 1.6; 2.1 → 2.1
- c3_coalition__all__R300, validator_with_node [F or I]: 0.8 → 1.2; 0.9 → 1.2; 0.9 → 1.2; 0.9 → 1.5; 1.0 → 1.3; 1.0 → 1.4; 1.0 → 1.5; 1.1 → 1.7; 1.1 → 1.7; 1.4 → 1.9
- c3_coalition__all__R300, validator_with_node [relay only]: 1.2 → 1.1; 1.3 → 1.4; 1.4 → 1.2; 1.5 → 1.3; 1.5 → 1.2; 1.6 → 1.3; 1.7 → 1.5; 1.7 → 1.5; 1.9 → 1.5; 2.3 → 1.3
- c3_coalition__all__R300, validator_with_node [no role]: 1.2 → 1.2; 1.3 → 1.3; 1.4 → 1.2; 1.5 → 1.3; 1.5 → 1.2; 1.6 → 1.3; 1.7 → 1.5; 1.7 → 1.5; 1.9 → 1.5; 2.3 → 1.3
- c3_coalition__all__R300, first_relay_with_destination [credential path, A with C]: 36.3 → 34.8; 46.6 → 46.1; 52.8 → 51.1; 58.5 → 56.4; 65.3 → 62.9; 73.0 → 70.5; 82.3 → 78.9; 93.4 → 92.0; 99.6 → 99.1; 100.0 → 100.0
- c3_coalition__all__R300, first_relay_with_destination [F content path, D with F]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, first_relay_with_destination [I content path, G with I]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, first_relays_2 [all records]: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.2; 1.3 → 1.3; 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.7; 1.6 → 1.8
- c3_coalition__all__R300, first_relays_2 [none held]: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.2; 1.3 → 1.1; 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.5; 1.6 → 1.9
- c3_coalition__all__R300, first_relays_2 [one held]: 1.0 → 1.0; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.0; 1.2 → 1.1; 1.3 → 1.5; 1.3 → 1.4; 1.4 → 1.3; 1.4 → 2.1; 1.6 → 1.9
- c3_coalition__all__R300, first_relays_2 [two held]: 1.0 → 0.7; 1.1 → 2.8; 1.2 → 4.1; 1.3 → 2.1; 1.5 → 2.8; 1.7 → 0.7; 2.0 → 2.1; 2.2 → 4.2; 2.5 → 1.4; 3.2 → 0.0
- c3_coalition__all__R300, first_relays_3 [all records]: 1.0 → 1.1; 1.1 → 1.3; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.2; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.5; 1.4 → 1.8; 1.6 → 1.8
- c3_coalition__all__R300, first_relays_3 [none held]: 1.0 → 1.0; 1.1 → 1.3; 1.1 → 1.0; 1.2 → 1.1; 1.2 → 1.2; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.5; 1.4 → 1.8; 1.6 → 1.9
- c3_coalition__all__R300, first_relays_3 [one held]: 1.0 → 1.1; 1.1 → 1.2; 1.1 → 1.4; 1.2 → 1.2; 1.2 → 1.4; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.3; 1.4 → 1.8; 1.6 → 1.5
- c3_coalition__all__R300, first_relays_3 [two held]: 1.0 → 1.2; 1.2 → 0.7; 1.2 → 0.7; 1.3 → 2.0; 1.5 → 2.2; 1.7 → 1.5; 2.0 → 1.2; 2.2 → 1.7; 2.5 → 1.0; 3.2 → 2.0
- c3_coalition__all__R300, first_relays_3 [three held]: 1.1 → 12.5; 1.2 → 0.0; 1.3 → 0.0; 1.5 → 0.0; 1.7 → 0.0; 1.9 → 0.0; 2.0 → 0.0; 2.2 → 0.0; 2.6 → 0.0; 3.4 → 0.0
- c3_coalition__all__R300, first_relays_6 [all records]: 1.0 → 0.9; 1.1 → 1.2; 1.1 → 1.1; 1.2 → 1.2; 1.2 → 1.3; 1.3 → 1.3; 1.3 → 1.2; 1.4 → 1.4; 1.4 → 1.8; 1.6 → 1.9
- c3_coalition__all__R300, first_relays_6 [none held]: 1.0 → 1.3; 1.1 → 0.9; 1.1 → 1.3; 1.2 → 1.4; 1.2 → 1.2; 1.3 → 1.1; 1.3 → 0.9; 1.4 → 1.2; 1.4 → 1.9; 1.6 → 1.8
- c3_coalition__all__R300, first_relays_6 [one held]: 1.0 → 0.8; 1.1 → 1.6; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.4; 1.3 → 1.3; 1.3 → 1.5; 1.4 → 1.7; 1.4 → 2.0; 1.6 → 1.9
- c3_coalition__all__R300, first_relays_6 [two held]: 1.0 → 0.7; 1.1 → 0.9; 1.1 → 0.8; 1.2 → 1.1; 1.2 → 1.6; 1.3 → 1.7; 1.3 → 0.6; 1.4 → 1.4; 1.4 → 1.5; 1.6 → 1.8
- c3_coalition__all__R300, first_relays_6 [three held]: 1.0 → 1.2; 1.1 → 0.6; 1.1 → 1.2; 1.2 → 1.2; 1.2 → 2.5; 1.2 → 0.6; 1.3 → 1.9; 1.3 → 0.0; 1.4 → 0.6; 1.6 → 1.2
- c3_coalition__all__R300, second_relays_2 [all records]: 1.0 → 1.0; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.2; 1.3 → 1.3; 1.3 → 1.2; 1.4 → 1.6; 1.4 → 1.7; 1.6 → 1.9
- c3_coalition__all__R300, second_relays_2 [none held]: 1.0 → 1.0; 1.1 → 1.0; 1.1 → 1.4; 1.2 → 1.0; 1.2 → 1.3; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.8; 1.4 → 1.7; 1.6 → 1.9
- c3_coalition__all__R300, second_relays_2 [one held]: 1.0 → 1.1; 1.1 → 1.2; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.1; 1.3 → 1.4; 1.3 → 1.0; 1.4 → 1.0; 1.4 → 1.6; 1.6 → 1.9
- c3_coalition__all__R300, second_relays_2 [two held]: 1.0 → 0.8; 1.1 → 2.0; 1.1 → 0.0; 1.2 → 2.0; 1.2 → 1.2; 1.3 → 2.4; 1.3 → 1.2; 1.3 → 1.2; 1.4 → 0.4; 1.6 → 1.6
- c3_coalition__all__R300, second_relays_2 [three held]: 1.7 → 0.0; 1.9 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.2 → 0.0; 2.3 → 0.0; 2.5 → 0.0; 2.6 → 0.0; 2.8 → 37.5; 3.3 → 0.0
- c3_coalition__all__R300, second_relays_3 [all records]: 1.0 → 1.2; 1.1 → 1.2; 1.1 → 1.0; 1.2 → 1.4; 1.2 → 1.2; 1.3 → 1.3; 1.3 → 1.3; 1.4 → 1.6; 1.4 → 1.7; 1.6 → 1.8
- c3_coalition__all__R300, second_relays_3 [none held]: 1.0 → 1.1; 1.1 → 1.2; 1.1 → 1.0; 1.2 → 1.4; 1.2 → 1.2; 1.3 → 1.2; 1.3 → 1.4; 1.4 → 1.6; 1.4 → 1.8; 1.6 → 1.8
- c3_coalition__all__R300, second_relays_3 [one held]: 1.0 → 1.2; 1.1 → 1.2; 1.1 → 1.0; 1.2 → 1.5; 1.2 → 1.0; 1.3 → 1.5; 1.3 → 1.1; 1.4 → 1.8; 1.4 → 1.7; 1.6 → 1.9
- c3_coalition__all__R300, second_relays_3 [two held]: 1.0 → 1.5; 1.1 → 1.1; 1.1 → 1.7; 1.2 → 0.6; 1.2 → 1.9; 1.3 → 1.7; 1.3 → 0.6; 1.4 → 1.5; 1.4 → 1.3; 1.6 → 1.5
- c3_coalition__all__R300, second_relays_3 [three held]: 1.0 → 0.0; 1.1 → 3.3; 1.1 → 0.0; 1.2 → 3.3; 1.2 → 0.0; 1.3 → 3.3; 1.3 → 3.3; 1.4 → 0.0; 1.4 → 0.0; 1.6 → 0.0
- c3_coalition__all__R300, second_relays_6 [all records]: 1.0 → 1.0; 1.1 → 1.2; 1.1 → 1.1; 1.2 → 1.4; 1.2 → 1.1; 1.3 → 1.3; 1.3 → 1.2; 1.4 → 1.5; 1.4 → 1.7; 1.6 → 2.0
- c3_coalition__all__R300, second_relays_6 [none held]: 1.0 → 1.2; 1.1 → 0.8; 1.1 → 1.0; 1.2 → 1.4; 1.2 → 1.2; 1.3 → 1.5; 1.3 → 1.2; 1.4 → 1.2; 1.4 → 2.1; 1.6 → 2.0
- c3_coalition__all__R300, second_relays_6 [one held]: 1.0 → 0.8; 1.1 → 1.5; 1.1 → 1.1; 1.2 → 1.5; 1.2 → 1.2; 1.3 → 1.2; 1.3 → 1.2; 1.4 → 1.7; 1.4 → 1.5; 1.6 → 2.0
- c3_coalition__all__R300, second_relays_6 [two held]: 1.0 → 0.9; 1.1 → 0.9; 1.1 → 1.0; 1.2 → 1.1; 1.2 → 0.7; 1.3 → 1.3; 1.3 → 1.3; 1.4 → 1.9; 1.4 → 1.1; 1.6 → 1.6
- c3_coalition__all__R300, second_relays_6 [three held]: 1.0 → 2.8; 1.1 → 2.4; 1.1 → 1.2; 1.2 → 0.0; 1.2 → 2.0; 1.3 → 1.6; 1.3 → 0.4; 1.4 → 0.4; 1.5 → 2.8; 1.6 → 2.8
- c3_coalition__all__R300, gatekeepers_2: 1.0 → 1.1; 1.1 → 1.2; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.3; 1.3 → 1.3; 1.3 → 1.1; 1.4 → 1.7; 1.4 → 1.6; 1.6 → 1.9
- c3_coalition__all__R300, gatekeepers_3: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.2; 1.2 → 1.2; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.6; 1.4 → 1.5; 1.6 → 2.0
- c3_coalition__all__R300, f_with_i: 1.3 → 1.2; 1.4 → 1.4; 1.4 → 1.3; 1.5 → 1.5; 1.6 → 1.6; 1.6 → 1.7; 1.7 → 1.6; 1.8 → 2.0; 1.9 → 1.5; 2.3 → 2.3
- c3_coalition__all__R300, nodes_1 [all records]: 1.0 → 1.1; 1.1 → 1.3; 1.1 → 1.3; 1.2 → 1.0; 1.2 → 1.3; 1.3 → 1.2; 1.3 → 1.2; 1.4 → 1.5; 1.4 → 1.8; 1.6 → 1.8
- c3_coalition__all__R300, nodes_1 [destination only]: 1.1 → 1.1; 1.2 → 1.4; 1.2 → 1.1; 1.3 → 1.4; 1.5 → 1.2; 1.8 → 1.4; 2.0 → 0.9; 2.3 → 1.2; 2.5 → 1.2; 3.2 → 1.3
- c3_coalition__all__R300, nodes_1 [timing roles only]: 1.0 → 1.0; 1.1 → 1.3; 1.1 → 1.3; 1.2 → 1.0; 1.2 → 1.2; 1.3 → 1.4; 1.3 → 1.3; 1.4 → 1.9; 1.4 → 2.1; 1.6 → 2.0
- c3_coalition__all__R300, nodes_1 [no role]: 1.0 → 1.3; 1.1 → 1.2; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.5; 1.3 → 0.9; 1.3 → 1.0; 1.3 → 1.4; 1.4 → 1.4; 1.6 → 1.8
- c3_coalition__all__R300, nodes_2 [all records]: 1.0 → 0.9; 1.1 → 1.1; 1.1 → 1.0; 1.2 → 1.3; 1.2 → 1.4; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.7; 1.5 → 1.6; 18.4 → 18.1
- c3_coalition__all__R300, nodes_2 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_2 [credential path held at both ends]: 38.9 → 40.0; 47.5 → 44.4; 52.0 → 53.3; 57.1 → 66.7; 64.1 → 60.0; 71.8 → 75.6; 81.6 → 84.4; 93.9 → 90.9; 99.8 → 97.7; 100.0 → 100.0
- c3_coalition__all__R300, nodes_2 [destination and second relay]: 14.0 → 16.1; 16.6 → 21.5; 18.1 → 14.0; 19.6 → 24.7; 20.9 → 11.8; 22.7 → 30.1; 24.6 → 22.6; 27.7 → 32.3; 31.9 → 30.4; 41.4 → 34.8
- c3_coalition__all__R300, nodes_2 [destination only]: 1.0 → 0.8; 1.1 → 1.3; 1.1 → 0.8; 1.2 → 1.3; 1.2 → 1.5; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 2.0; 1.5 → 1.5; 2.0 → 1.8
- c3_coalition__all__R300, nodes_2 [timing roles only]: 1.0 → 0.9; 1.1 → 1.1; 1.1 → 1.0; 1.2 → 1.2; 1.2 → 1.2; 1.3 → 1.2; 1.3 → 1.4; 1.3 → 1.4; 1.4 → 1.8; 2.3 → 1.8
- c3_coalition__all__R300, nodes_2 [no role]: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.0; 1.2 → 1.3; 1.2 → 1.5; 1.3 → 1.1; 1.3 → 1.4; 1.4 → 1.3; 1.4 → 1.9; 1.6 → 1.9
- c3_coalition__all__R300, nodes_3 [all records]: 1.0 → 1.2; 1.1 → 1.1; 1.2 → 1.2; 1.2 → 1.3; 1.2 → 1.1; 1.3 → 1.4; 1.3 → 1.3; 1.4 → 1.8; 1.6 → 1.9; 50.3 → 49.4
- c3_coalition__all__R300, nodes_3 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_3 [credential path held at both ends]: 37.1 → 33.8; 48.2 → 54.4; 54.4 → 53.7; 60.2 → 58.1; 66.7 → 59.6; 74.2 → 71.3; 82.6 → 75.0; 93.1 → 89.7; 99.5 → 99.3; 100.0 → 100.0
- c3_coalition__all__R300, nodes_3 [destination and second relay]: 13.8 → 13.2; 16.5 → 16.9; 18.3 → 23.2; 19.7 → 22.1; 21.2 → 23.9; 23.0 → 24.3; 25.1 → 23.9; 28.0 → 27.6; 32.5 → 35.3; 47.3 → 45.2
- c3_coalition__all__R300, nodes_3 [destination only]: 1.0 → 1.3; 1.1 → 1.5; 1.1 → 1.1; 1.2 → 0.8; 1.2 → 1.3; 1.3 → 1.4; 1.3 → 1.2; 1.4 → 1.6; 1.5 → 1.9; 2.4 → 1.6
- c3_coalition__all__R300, nodes_3 [timing roles only]: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.3; 1.2 → 1.2; 1.3 → 1.1; 1.3 → 1.5; 1.4 → 1.4; 1.4 → 1.6; 2.8 → 1.9
- c3_coalition__all__R300, nodes_3 [no role]: 1.0 → 0.9; 1.1 → 1.8; 1.1 → 0.6; 1.2 → 1.6; 1.2 → 1.3; 1.2 → 1.3; 1.3 → 2.0; 1.3 → 1.5; 1.4 → 2.1; 1.6 → 1.7
- c3_coalition__all__R300, nodes_4 [all records]: 1.0 → 1.0; 1.1 → 1.1; 1.2 → 1.3; 1.2 → 1.1; 1.3 → 1.2; 1.3 → 1.5; 1.4 → 1.6; 1.5 → 1.7; 12.9 → 10.5; 87.4 → 87.0
- c3_coalition__all__R300, nodes_4 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_4 [credential path held at both ends]: 36.6 → 37.8; 46.4 → 47.7; 53.1 → 48.4; 58.8 → 60.8; 65.5 → 62.2; 72.7 → 75.3; 81.7 → 80.9; 93.1 → 93.3; 99.5 → 99.3; 100.0 → 100.0
- c3_coalition__all__R300, nodes_4 [destination and second relay]: 13.9 → 12.6; 16.6 → 17.9; 18.4 → 19.3; 20.1 → 18.1; 21.8 → 17.5; 23.6 → 24.4; 25.7 → 25.6; 28.4 → 26.8; 32.7 → 28.5; 49.6 → 45.9
- c3_coalition__all__R300, nodes_4 [destination only]: 1.0 → 1.1; 1.1 → 1.3; 1.1 → 1.2; 1.2 → 1.2; 1.2 → 1.1; 1.3 → 1.3; 1.3 → 1.8; 1.4 → 1.6; 1.5 → 1.7; 2.7 → 2.0
- c3_coalition__all__R300, nodes_4 [timing roles only]: 1.0 → 0.9; 1.1 → 1.0; 1.1 → 1.1; 1.2 → 1.4; 1.2 → 1.0; 1.3 → 1.2; 1.3 → 1.5; 1.4 → 1.7; 1.5 → 1.7; 4.4 → 1.2
- c3_coalition__all__R300, nodes_4 [no role]: 1.0 → 1.4; 1.1 → 0.0; 1.1 → 1.4; 1.2 → 1.2; 1.2 → 1.6; 1.3 → 0.9; 1.3 → 1.4; 1.4 → 1.2; 1.4 → 2.1; 1.6 → 2.3
- c3_coalition__all__R300, nodes_5 [all records]: 1.0 → 1.0; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.0; 1.3 → 1.4; 1.4 → 1.4; 1.5 → 1.8; 8.9 → 6.1; 52.8 → 51.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_5 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_5 [credential path held at both ends]: 36.4 → 34.5; 46.1 → 47.7; 52.6 → 48.6; 58.2 → 57.9; 64.9 → 62.2; 73.2 → 70.7; 82.3 → 80.0; 94.0 → 92.6; 99.7 → 98.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_5 [destination and second relay]: 14.0 → 14.4; 16.6 → 15.5; 18.4 → 16.9; 20.1 → 17.3; 21.8 → 20.3; 23.6 → 25.4; 25.8 → 26.0; 28.6 → 29.5; 33.1 → 32.8; 52.5 → 48.6
- c3_coalition__all__R300, nodes_5 [destination only]: 1.0 → 0.6; 1.1 → 1.2; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 0.9; 1.3 → 1.5; 1.3 → 1.3; 1.4 → 1.6; 1.5 → 1.8; 2.9 → 1.6
- c3_coalition__all__R300, nodes_5 [timing roles only]: 1.0 → 1.2; 1.1 → 1.0; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.2; 1.3 → 1.4; 1.3 → 1.4; 1.4 → 1.5; 1.5 → 1.8; 6.8 → 1.0
- c3_coalition__all__R300, nodes_5 [no role]: 1.7 → 0.0; 1.8 → 1.3; 2.0 → 2.7; 2.1 → 0.0; 2.2 → 0.0; 2.3 → 1.3; 2.4 → 0.7; 2.5 → 2.0; 2.7 → 0.7; 3.3 → 2.0
- c3_coalition__all__R300, nodes_6 [all records]: 1.0 → 0.9; 1.1 → 1.1; 1.2 → 1.3; 1.3 → 1.4; 1.4 → 1.3; 1.5 → 1.8; 8.4 → 5.9; 33.5 → 30.9; 92.9 → 92.4; 100.0 → 100.0
- c3_coalition__all__R300, nodes_6 [content path held at both ends]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_coalition__all__R300, nodes_6 [credential path held at both ends]: 36.6 → 35.3; 47.0 → 45.1; 53.2 → 51.6; 58.6 → 59.5; 65.4 → 66.1; 72.7 → 72.0; 81.7 → 77.5; 92.8 → 91.5; 99.5 → 98.3; 100.0 → 100.0
- c3_coalition__all__R300, nodes_6 [destination and second relay]: 14.0 → 14.4; 16.8 → 17.6; 18.6 → 17.4; 20.4 → 21.6; 22.2 → 21.3; 24.1 → 21.3; 26.4 → 24.0; 29.5 → 29.8; 34.6 → 35.2; 62.1 → 58.5
- c3_coalition__all__R300, nodes_6 [destination only]: 1.0 → 0.7; 1.1 → 1.2; 1.2 → 1.0; 1.2 → 1.1; 1.2 → 1.3; 1.3 → 1.5; 1.3 → 1.5; 1.4 → 1.6; 1.6 → 1.4; 3.1 → 2.1
- c3_coalition__all__R300, nodes_6 [timing roles only]: 1.0 → 0.9; 1.1 → 1.0; 1.2 → 1.2; 1.2 → 1.3; 1.2 → 1.4; 1.3 → 1.2; 1.3 → 1.1; 1.4 → 1.6; 1.6 → 2.1; 9.5 → 0.5
- c3_coalition__all__R300, nodes_6 [no role]: 1.0 → 0.0; 1.1 → 0.0; 1.1 → 0.0; 1.2 → 1.6; 1.2 → 1.6; 1.3 → 0.0; 1.3 → 1.6; 1.4 → 1.6; 1.5 → 0.0; 1.7 → 4.8
- c3_concentration__f25__R1, observer: 21.0 → 0.0; 21.1 → 0.0; 21.2 → 0.0; 21.3 → 0.0; 21.3 → 0.0; 21.4 → 0.0; 21.5 → 0.0; 21.5 → 0.0; 21.6 → 0.0; 21.9 → 0.0
- c3_concentration__f25__R1, observer_discount: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_concentration__f25__R100, observer: 3.6 → 0.0; 3.7 → 0.0; 3.8 → 0.0; 3.9 → 0.0; 3.9 → 0.0; 4.0 → 0.0; 4.1 → 0.0; 4.2 → 0.0; 4.3 → 0.0; 4.5 → 0.0
- c3_concentration__f25__R100, observer_discount: 3.2 → 3.6; 3.5 → 3.6; 3.7 → 3.6; 3.9 → 4.4; 4.0 → 4.3; 4.2 → 4.0; 4.4 → 4.4; 4.6 → 5.1; 5.0 → 5.6; 5.7 → 6.1
- c3_concentration__f5__R1, observer: 5.0 → 0.0; 5.1 → 0.0; 5.1 → 0.0; 5.1 → 0.0; 5.1 → 0.0; 5.1 → 0.0; 5.2 → 0.0; 5.2 → 0.0; 5.2 → 0.0; 5.3 → 0.0
- c3_concentration__f5__R1, observer_discount: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_concentration__f5__R100, observer: 1.8 → 0.0; 1.9 → 0.0; 1.9 → 0.0; 1.9 → 0.0; 2.0 → 0.0; 2.0 → 0.0; 2.0 → 0.0; 2.1 → 0.0; 2.1 → 0.0; 2.3 → 0.0
- c3_concentration__f5__R100, observer_discount: 3.2 → 3.5; 3.5 → 3.9; 3.7 → 3.5; 3.8 → 4.2; 4.0 → 4.7; 4.1 → 3.9; 4.3 → 4.5; 4.6 → 4.9; 4.9 → 5.4; 5.7 → 6.2
- c3_knowledge__both__R1, observer: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, observer_typed: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, first_hop: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, cred_processor [all records]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, cred_processor [C's own transactions]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, gatekeeper: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, combined: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, content_server: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R1, validator: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__both__R100, observer: 3.2 → 3.6; 3.5 → 3.6; 3.7 → 3.6; 3.9 → 4.4; 4.0 → 4.3; 4.2 → 4.0; 4.4 → 4.4; 4.6 → 5.1; 5.0 → 5.6; 5.7 → 6.1
- c3_knowledge__both__R100, observer_typed: 3.2 → 3.3; 3.6 → 3.8; 3.7 → 3.8; 3.9 → 4.2; 4.0 → 4.9; 4.2 → 4.4; 4.4 → 4.0; 4.7 → 5.2; 5.0 → 5.5; 5.8 → 6.1
- c3_knowledge__both__R100, first_hop: 3.2 → 3.6; 3.5 → 3.7; 3.7 → 3.7; 3.9 → 4.3; 4.0 → 4.3; 4.2 → 4.1; 4.4 → 4.5; 4.6 → 5.0; 5.0 → 5.6; 5.7 → 6.1
- c3_knowledge__both__R100, cred_processor [all records]: 3.2 → 3.6; 3.5 → 3.7; 3.7 → 3.5; 3.9 → 4.4; 4.0 → 4.4; 4.2 → 4.0; 4.4 → 4.5; 4.6 → 5.1; 5.0 → 5.6; 5.7 → 6.1
- c3_knowledge__both__R100, cred_processor [C's own transactions]: 3.2 → 3.5; 3.5 → 4.0; 3.7 → 3.5; 3.9 → 4.3; 4.0 → 4.4; 4.2 → 4.0; 4.4 → 4.6; 4.6 → 5.2; 5.0 → 5.4; 5.7 → 6.1
- c3_knowledge__both__R100, gatekeeper: 3.2 → 3.4; 3.5 → 4.0; 3.7 → 3.7; 3.9 → 4.3; 4.0 → 4.3; 4.2 → 4.0; 4.4 → 4.4; 4.6 → 5.1; 5.0 → 5.4; 5.7 → 6.1
- c3_knowledge__both__R100, combined: 3.2 → 3.6; 3.5 → 3.7; 3.7 → 3.9; 3.9 → 4.3; 4.0 → 4.3; 4.2 → 4.1; 4.4 → 4.7; 4.7 → 5.2; 5.0 → 5.5; 5.9 → 6.5
- c3_knowledge__both__R100, content_server: 5.0 → 3.6; 5.8 → 4.1; 6.3 → 4.6; 6.7 → 4.7; 7.2 → 5.0; 7.7 → 5.1; 8.3 → 6.0; 9.1 → 5.8; 10.2 → 6.8; 13.0 → 7.9
- c3_knowledge__both__R100, validator: 3.8 → 3.5; 4.1 → 4.1; 4.4 → 4.3; 4.6 → 4.1; 4.8 → 5.3; 5.0 → 5.0; 5.3 → 5.4; 5.5 → 5.9; 5.9 → 5.6; 7.0 → 7.3
- c3_knowledge__both__R300, observer: 1.3 → 1.4; 1.4 → 1.5; 1.4 → 1.7; 1.5 → 1.5; 1.6 → 1.6; 1.6 → 1.7; 1.7 → 1.8; 1.8 → 1.8; 1.9 → 2.2; 2.1 → 2.4
- c3_knowledge__both__R300, observer_typed: 1.3 → 1.5; 1.4 → 1.3; 1.5 → 1.7; 1.5 → 1.6; 1.6 → 1.6; 1.6 → 1.6; 1.7 → 1.9; 1.8 → 2.0; 1.9 → 2.0; 2.1 → 2.5
- c3_knowledge__both__R300, first_hop: 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.7; 1.5 → 1.6; 1.6 → 1.6; 1.6 → 1.7; 1.7 → 1.8; 1.8 → 1.9; 1.9 → 2.1; 2.1 → 2.4
- c3_knowledge__both__R300, cred_processor [all records]: 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.7; 1.5 → 1.5; 1.6 → 1.6; 1.6 → 1.7; 1.7 → 1.8; 1.8 → 1.8; 1.9 → 2.1; 2.1 → 2.4
- c3_knowledge__both__R300, cred_processor [C's own transactions]: 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.7; 1.5 → 1.5; 1.6 → 1.6; 1.6 → 1.7; 1.7 → 1.8; 1.8 → 1.8; 1.9 → 2.2; 2.1 → 2.4
- c3_knowledge__both__R300, gatekeeper: 1.3 → 1.3; 1.4 → 1.5; 1.4 → 1.7; 1.5 → 1.6; 1.6 → 1.5; 1.6 → 1.8; 1.7 → 1.8; 1.8 → 1.8; 1.9 → 2.2; 2.1 → 2.4
- c3_knowledge__both__R300, combined: 1.3 → 1.4; 1.4 → 1.5; 1.5 → 1.7; 1.5 → 1.5; 1.6 → 1.6; 1.6 → 1.7; 1.7 → 1.8; 1.8 → 2.0; 1.9 → 2.2; 2.2 → 2.5
- c3_knowledge__both__R300, content_server: 1.4 → 1.4; 1.6 → 1.8; 1.8 → 2.1; 2.0 → 2.3; 2.2 → 2.1; 2.5 → 2.2; 2.8 → 2.1; 3.2 → 2.1; 3.6 → 2.2; 4.8 → 2.9
- c3_knowledge__both__R300, validator: 1.5 → 1.5; 1.7 → 1.8; 1.7 → 1.7; 1.8 → 1.9; 1.9 → 1.8; 2.0 → 1.9; 2.0 → 1.8; 2.1 → 2.0; 2.3 → 2.4; 2.6 → 2.7
- c3_knowledge__manufacturer__R1, validator: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_knowledge__manufacturer__R100, validator: 3.8 → 3.5; 4.1 → 4.1; 4.4 → 4.3; 4.6 → 4.1; 4.8 → 5.3; 5.0 → 5.0; 5.3 → 5.4; 5.5 → 5.9; 5.9 → 5.6; 7.0 → 7.3
- c3_knowledge__manufacturer__R300, validator: 1.5 → 1.5; 1.7 → 1.8; 1.7 → 1.7; 1.8 → 1.9; 1.9 → 1.8; 2.0 → 1.9; 2.0 → 1.8; 2.1 → 2.0; 2.3 → 2.4; 2.6 → 2.7
- c3_knowledge__none__R1, observer: 3.2 → 3.2; 3.5 → 3.7; 3.7 → 3.7; 3.9 → 4.5; 4.0 → 4.3; 4.2 → 5.0; 4.4 → 4.8; 4.6 → 5.6; 4.9 → 5.8; 5.7 → 6.2
- c3_knowledge__none__R1, observer_typed: 3.3 → 2.6; 3.6 → 3.3; 3.8 → 4.7; 3.9 → 4.2; 4.1 → 4.4; 4.3 → 4.6; 4.4 → 5.5; 4.7 → 5.1; 5.0 → 5.7; 5.8 → 6.5
- c3_knowledge__none__R1, first_hop: 3.2 → 3.0; 3.5 → 3.6; 3.7 → 3.6; 3.9 → 4.5; 4.0 → 4.3; 4.2 → 4.8; 4.4 → 4.9; 4.6 → 5.5; 4.9 → 5.9; 5.7 → 6.2
- c3_knowledge__none__R1, cred_processor [all records]: 3.2 → 3.2; 3.5 → 3.6; 3.7 → 3.7; 3.9 → 4.5; 4.0 → 4.3; 4.2 → 5.0; 4.4 → 4.9; 4.6 → 5.6; 4.9 → 5.9; 5.7 → 6.2
- c3_knowledge__none__R1, cred_processor [C's own transactions]: 3.2 → 3.2; 3.5 → 3.6; 3.7 → 3.6; 3.9 → 4.6; 4.0 → 4.1; 4.2 → 5.1; 4.4 → 4.9; 4.6 → 5.8; 4.9 → 5.9; 5.7 → 6.1
- c3_knowledge__none__R1, gatekeeper: 3.2 → 3.2; 3.5 → 3.7; 3.7 → 3.8; 3.9 → 3.9; 4.0 → 4.5; 4.2 → 4.7; 4.4 → 5.1; 4.6 → 5.6; 4.9 → 5.6; 5.7 → 6.3
- c3_knowledge__none__R1, combined: 3.2 → 3.0; 3.5 → 3.7; 3.7 → 3.8; 3.9 → 4.3; 4.1 → 4.4; 4.3 → 4.9; 4.4 → 4.8; 4.7 → 5.9; 5.0 → 5.5; 5.9 → 7.0
- c3_knowledge__none__R1, content_server: 3.6 → 3.7; 4.2 → 4.8; 4.6 → 4.8; 5.0 → 5.8; 5.5 → 5.4; 6.1 → 5.4; 6.8 → 5.8; 7.6 → 5.8; 8.7 → 6.1; 11.8 → 8.1
- c3_knowledge__none__R1, validator: 3.7 → 3.4; 4.1 → 4.5; 4.4 → 4.4; 4.6 → 3.5; 4.8 → 4.9; 5.0 → 4.2; 5.3 → 4.6; 5.6 → 5.9; 6.0 → 6.4; 7.1 → 7.4
- c3_knowledge__none__R100, observer: 1.8 → 2.1; 2.0 → 1.6; 2.1 → 2.5; 2.1 → 1.9; 2.2 → 2.4; 2.3 → 2.4; 2.4 → 2.7; 2.5 → 2.5; 2.7 → 2.9; 3.0 → 3.5
- c3_knowledge__none__R100, observer_typed: 1.8 → 1.9; 2.0 → 1.7; 2.1 → 2.4; 2.2 → 2.3; 2.2 → 2.1; 2.3 → 2.2; 2.4 → 2.6; 2.5 → 2.7; 2.7 → 2.9; 3.1 → 3.5
- c3_knowledge__none__R100, first_hop: 1.8 → 2.0; 2.0 → 1.7; 2.1 → 2.4; 2.1 → 2.0; 2.2 → 2.3; 2.3 → 2.5; 2.4 → 2.7; 2.5 → 2.6; 2.7 → 2.9; 3.1 → 3.5
- c3_knowledge__none__R100, cred_processor [all records]: 1.8 → 2.0; 2.0 → 1.6; 2.1 → 2.4; 2.1 → 2.0; 2.2 → 2.2; 2.3 → 2.4; 2.4 → 2.7; 2.5 → 2.5; 2.7 → 2.8; 3.0 → 3.5
- c3_knowledge__none__R100, cred_processor [C's own transactions]: 1.8 → 2.0; 2.0 → 1.6; 2.1 → 2.5; 2.1 → 2.0; 2.2 → 2.3; 2.3 → 2.4; 2.4 → 2.8; 2.5 → 2.5; 2.7 → 2.9; 3.0 → 3.5
- c3_knowledge__none__R100, gatekeeper: 1.8 → 2.0; 2.0 → 1.8; 2.1 → 2.1; 2.1 → 2.1; 2.2 → 2.3; 2.3 → 2.7; 2.4 → 2.5; 2.5 → 2.7; 2.7 → 3.0; 3.1 → 3.4
- c3_knowledge__none__R100, combined: 1.8 → 1.9; 2.0 → 1.8; 2.1 → 2.4; 2.2 → 2.1; 2.2 → 2.3; 2.3 → 2.6; 2.4 → 2.6; 2.5 → 3.0; 2.7 → 3.0; 3.2 → 3.5
- c3_knowledge__none__R100, content_server: 3.0 → 2.1; 3.4 → 2.7; 3.7 → 2.6; 4.0 → 2.7; 4.2 → 2.6; 4.5 → 3.1; 4.8 → 3.4; 5.3 → 3.7; 5.9 → 3.4; 7.5 → 4.1
- c3_knowledge__none__R100, validator: 2.1 → 2.4; 2.3 → 2.6; 2.4 → 2.9; 2.6 → 3.0; 2.7 → 2.7; 2.8 → 3.2; 2.9 → 2.9; 3.0 → 2.8; 3.3 → 3.1; 3.8 → 3.9
- c3_knowledge__none__R300, observer: 1.0 → 1.0; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.4; 1.3 → 1.1; 1.3 → 1.2; 1.4 → 1.6; 1.4 → 1.7; 1.6 → 1.8
- c3_knowledge__none__R300, observer_typed: 1.0 → 1.2; 1.1 → 1.0; 1.1 → 1.3; 1.2 → 1.2; 1.2 → 1.2; 1.3 → 1.1; 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.8; 1.6 → 1.9
- c3_knowledge__none__R300, first_hop: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.3; 1.3 → 1.2; 1.3 → 1.2; 1.4 → 1.5; 1.4 → 1.7; 1.6 → 1.8
- c3_knowledge__none__R300, cred_processor [all records]: 1.0 → 1.0; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.1; 1.2 → 1.4; 1.3 → 1.1; 1.3 → 1.2; 1.4 → 1.6; 1.4 → 1.7; 1.6 → 1.8
- c3_knowledge__none__R300, cred_processor [C's own transactions]: 1.0 → 1.0; 1.1 → 1.1; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.4; 1.3 → 1.1; 1.3 → 1.2; 1.4 → 1.5; 1.4 → 1.7; 1.6 → 1.8
- c3_knowledge__none__R300, gatekeeper: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.3; 1.2 → 1.0; 1.2 → 1.3; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.5; 1.4 → 1.8; 1.6 → 1.8
- c3_knowledge__none__R300, combined: 1.0 → 1.1; 1.1 → 1.1; 1.1 → 1.2; 1.2 → 1.1; 1.2 → 1.3; 1.3 → 1.2; 1.3 → 1.3; 1.4 → 1.6; 1.5 → 1.7; 1.7 → 1.9
- c3_knowledge__none__R300, content_server: 1.1 → 1.1; 1.2 → 1.2; 1.2 → 1.3; 1.3 → 1.6; 1.4 → 1.6; 1.4 → 1.6; 1.5 → 1.6; 1.6 → 1.7; 1.7 → 2.1; 2.0 → 2.3
- c3_knowledge__none__R300, validator: 1.2 → 1.2; 1.3 → 1.4; 1.4 → 1.4; 1.4 → 1.2; 1.5 → 1.4; 1.5 → 1.1; 1.6 → 1.5; 1.7 → 1.7; 1.8 → 1.7; 2.0 → 2.2
- c3_knowledge__one__R1, observer: 5.4 → 5.7; 6.1 → 5.7; 6.5 → 7.8; 6.8 → 7.3; 7.2 → 8.8; 7.6 → 9.5; 8.0 → 8.9; 8.5 → 9.5; 9.2 → 10.7; 11.0 → 11.5
- c3_knowledge__one__R1, observer_typed: 5.5 → 5.7; 6.1 → 5.3; 6.5 → 8.1; 6.9 → 7.8; 7.2 → 8.7; 7.6 → 9.2; 8.0 → 8.9; 8.6 → 9.6; 9.3 → 10.5; 11.1 → 11.9
- c3_knowledge__one__R1, first_hop: 5.4 → 5.5; 6.1 → 5.9; 6.5 → 7.5; 6.8 → 7.7; 7.2 → 8.5; 7.6 → 9.7; 8.0 → 8.8; 8.5 → 9.6; 9.2 → 10.6; 11.0 → 11.6
- c3_knowledge__one__R1, cred_processor [all records]: 5.4 → 5.6; 6.1 → 5.9; 6.5 → 7.6; 6.8 → 7.5; 7.2 → 8.6; 7.6 → 9.6; 8.0 → 8.9; 8.5 → 9.6; 9.2 → 10.6; 11.0 → 11.6
- c3_knowledge__one__R1, cred_processor [C's own transactions]: 5.4 → 5.7; 6.1 → 5.9; 6.5 → 7.5; 6.8 → 7.6; 7.2 → 8.4; 7.6 → 10.1; 8.0 → 8.6; 8.5 → 9.7; 9.2 → 10.6; 11.0 → 11.5
- c3_knowledge__one__R1, gatekeeper: 5.4 → 5.4; 6.1 → 6.6; 6.5 → 7.4; 6.8 → 8.3; 7.2 → 8.7; 7.6 → 9.3; 8.0 → 8.7; 8.5 → 9.7; 9.2 → 10.2; 11.0 → 11.6
- c3_knowledge__one__R1, combined: 5.4 → 5.7; 6.1 → 6.0; 6.5 → 7.5; 6.9 → 7.8; 7.2 → 8.9; 7.6 → 9.5; 8.1 → 8.6; 8.6 → 10.0; 9.4 → 10.7; 11.2 → 12.0
- c3_knowledge__one__R1, content_server: 6.2 → 6.7; 7.2 → 8.8; 8.0 → 8.7; 8.8 → 9.8; 9.5 → 9.6; 10.4 → 10.4; 11.5 → 9.9; 12.8 → 10.3; 14.8 → 11.3; 20.1 → 14.7
- c3_knowledge__one__R1, validator: 6.2 → 6.5; 7.0 → 7.7; 7.5 → 8.4; 8.0 → 8.5; 8.4 → 8.2; 8.9 → 8.5; 9.5 → 8.8; 10.1 → 10.4; 11.1 → 11.8; 13.3 → 14.2
- c3_knowledge__one__R100, observer: 2.3 → 2.5; 2.5 → 2.8; 2.6 → 2.4; 2.7 → 2.6; 2.9 → 3.0; 3.0 → 3.1; 3.1 → 3.2; 3.3 → 3.7; 3.5 → 3.5; 4.0 → 4.6
- c3_knowledge__one__R100, observer_typed: 2.3 → 2.3; 2.5 → 2.9; 2.7 → 2.4; 2.8 → 3.0; 2.9 → 2.9; 3.0 → 3.3; 3.1 → 3.2; 3.3 → 3.7; 3.5 → 3.4; 4.1 → 4.6
- c3_knowledge__one__R100, first_hop: 2.3 → 2.5; 2.5 → 2.7; 2.6 → 2.4; 2.7 → 2.8; 2.9 → 3.0; 3.0 → 3.0; 3.1 → 3.2; 3.3 → 3.7; 3.5 → 3.6; 4.0 → 4.5
- c3_knowledge__one__R100, cred_processor [all records]: 2.3 → 2.4; 2.5 → 2.7; 2.6 → 2.4; 2.7 → 2.6; 2.9 → 3.0; 3.0 → 3.0; 3.1 → 3.2; 3.3 → 3.7; 3.5 → 3.5; 4.0 → 4.5
- c3_knowledge__one__R100, cred_processor [C's own transactions]: 2.3 → 2.5; 2.5 → 2.8; 2.6 → 2.4; 2.7 → 2.7; 2.9 → 3.1; 3.0 → 2.8; 3.1 → 3.2; 3.3 → 3.7; 3.5 → 3.5; 4.0 → 4.6
- c3_knowledge__one__R100, gatekeeper: 2.3 → 2.4; 2.5 → 2.7; 2.6 → 2.6; 2.8 → 2.6; 2.9 → 3.0; 3.0 → 2.9; 3.1 → 3.3; 3.3 → 3.6; 3.5 → 3.6; 4.0 → 4.4
- c3_knowledge__one__R100, combined: 2.3 → 2.5; 2.5 → 2.6; 2.7 → 2.5; 2.8 → 2.9; 2.9 → 3.0; 3.0 → 3.2; 3.1 → 3.2; 3.3 → 3.6; 3.6 → 3.8; 4.1 → 4.7
- c3_knowledge__one__R100, content_server: 3.8 → 2.5; 4.3 → 3.2; 4.7 → 3.7; 5.0 → 2.8; 5.3 → 3.8; 5.7 → 3.8; 6.1 → 4.2; 6.7 → 4.4; 7.5 → 4.7; 9.5 → 5.5
- c3_knowledge__one__R100, validator: 2.7 → 2.8; 3.0 → 3.3; 3.1 → 3.2; 3.3 → 3.9; 3.4 → 3.5; 3.6 → 4.5; 3.7 → 3.8; 3.9 → 4.0; 4.2 → 3.6; 4.9 → 5.5
- c3_knowledge__one__R300, observer: 1.1 → 1.1; 1.2 → 1.4; 1.3 → 1.6; 1.3 → 1.3; 1.4 → 1.2; 1.4 → 1.3; 1.5 → 1.5; 1.5 → 1.7; 1.6 → 2.1; 1.8 → 2.0
- c3_knowledge__one__R300, observer_typed: 1.1 → 1.3; 1.2 → 1.3; 1.3 → 1.3; 1.3 → 1.4; 1.4 → 1.2; 1.4 → 1.4; 1.5 → 1.6; 1.5 → 1.7; 1.6 → 2.0; 1.9 → 2.2
- c3_knowledge__one__R300, first_hop: 1.1 → 1.1; 1.2 → 1.4; 1.3 → 1.5; 1.3 → 1.3; 1.4 → 1.2; 1.4 → 1.4; 1.5 → 1.5; 1.5 → 1.8; 1.6 → 2.0; 1.8 → 2.1
- c3_knowledge__one__R300, cred_processor [all records]: 1.1 → 1.1; 1.2 → 1.4; 1.3 → 1.6; 1.3 → 1.3; 1.4 → 1.2; 1.4 → 1.4; 1.5 → 1.5; 1.5 → 1.8; 1.6 → 2.1; 1.8 → 2.0
- c3_knowledge__one__R300, cred_processor [C's own transactions]: 1.1 → 1.1; 1.2 → 1.3; 1.3 → 1.6; 1.3 → 1.3; 1.4 → 1.2; 1.4 → 1.3; 1.5 → 1.5; 1.5 → 1.8; 1.6 → 2.0; 1.8 → 2.0
- c3_knowledge__one__R300, gatekeeper: 1.1 → 1.1; 1.2 → 1.4; 1.3 → 1.6; 1.3 → 1.3; 1.4 → 1.2; 1.4 → 1.4; 1.5 → 1.6; 1.5 → 1.8; 1.6 → 1.9; 1.8 → 2.1
- c3_knowledge__one__R300, combined: 1.1 → 1.1; 1.2 → 1.4; 1.3 → 1.5; 1.3 → 1.2; 1.4 → 1.3; 1.4 → 1.5; 1.5 → 1.6; 1.5 → 1.8; 1.6 → 2.0; 1.9 → 2.2
- c3_knowledge__one__R300, content_server: 1.2 → 1.3; 1.3 → 1.3; 1.4 → 1.5; 1.5 → 1.7; 1.5 → 1.9; 1.6 → 1.7; 1.7 → 2.0; 1.8 → 2.0; 1.9 → 2.3; 2.3 → 2.8
- c3_knowledge__one__R300, validator: 1.3 → 1.4; 1.4 → 1.5; 1.5 → 1.6; 1.6 → 1.5; 1.6 → 1.6; 1.7 → 1.6; 1.8 → 1.4; 1.9 → 1.9; 2.0 → 2.2; 2.3 → 2.3
- c3_validators__v3__R1, observer: 3.2 → 3.2; 3.5 → 3.7; 3.7 → 3.7; 3.9 → 4.5; 4.0 → 4.3; 4.2 → 5.0; 4.4 → 4.8; 4.6 → 5.6; 4.9 → 5.8; 5.7 → 6.2
- c3_validators__v3__R1, cred_processor [all records]: 3.2 → 3.2; 3.5 → 3.6; 3.7 → 3.7; 3.9 → 4.5; 4.0 → 4.3; 4.2 → 5.0; 4.4 → 4.9; 4.6 → 5.7; 4.9 → 5.9; 5.7 → 6.1
- c3_validators__v3__R1, cred_processor [C's own transactions]: 3.2 → 3.2; 3.5 → 3.6; 3.7 → 3.6; 3.9 → 4.5; 4.0 → 4.1; 4.2 → 5.2; 4.4 → 4.9; 4.6 → 5.8; 4.9 → 5.9; 5.7 → 6.0
- c3_validators__v3__R1, cred_processor_keyed [all records]: 3.2 → 3.1; 3.5 → 3.6; 3.7 → 3.9; 3.9 → 4.1; 4.0 → 4.4; 4.2 → 4.8; 4.4 → 5.0; 4.6 → 5.5; 4.9 → 5.7; 5.7 → 6.3
- c3_validators__v3__R1, cred_processor_keyed [C's own transactions]: 3.4 → 3.2; 3.8 → 4.0; 4.1 → 4.3; 4.5 → 5.1; 4.9 → 5.6; 5.4 → 4.9; 6.0 → 4.7; 6.7 → 4.6; 7.6 → 5.2; 9.8 → 6.7
- c3_validators__v3__R1, validator: 3.0 → 3.9; 3.3 → 4.8; 3.6 → 4.4; 3.9 → 4.4; 4.2 → 5.0; 4.6 → 4.1; 5.1 → 5.1; 5.7 → 5.7; 6.5 → 4.4; 8.6 → 4.3
- c3_validators__v3__R1, validator_0 [share 50%, all records]: 6.3 → 4.2; 7.2 → 4.9; 7.7 → 3.0; 8.2 → 5.0; 8.6 → 5.0; 9.1 → 4.6; 9.7 → 4.0; 10.4 → 5.0; 11.4 → 5.2; 13.8 → 4.9
- c3_validators__v3__R1, validator_0 [share 50%, its own devices]: 6.1 → 6.7; 7.0 → 8.2; 7.5 → 6.2; 7.9 → 7.0; 8.4 → 8.8; 8.8 → 10.3; 9.3 → 9.2; 10.0 → 10.3; 11.0 → 10.2; 13.3 → 13.0
- c3_validators__v3__R1, validator_0 [other keys' devices]: 6.5 → 0.0; 7.4 → 0.0; 8.0 → 0.0; 8.4 → 0.0; 8.9 → 0.0; 9.4 → 0.0; 10.0 → 0.0; 10.7 → 0.0; 11.8 → 0.0; 14.3 → 0.0
- c3_validators__v3__R1, validator_1 [share 30%, all records]: 8.8 → 3.8; 10.3 → 3.3; 11.2 → 3.2; 12.0 → 3.8; 12.9 → 3.6; 13.7 → 3.3; 14.7 → 4.2; 15.9 → 4.9; 17.7 → 4.7; 22.0 → 6.1
- c3_validators__v3__R1, validator_1 [share 30%, its own devices]: 8.6 → 10.9; 10.1 → 10.9; 11.0 → 9.1; 11.8 → 10.9; 12.5 → 11.9; 13.4 → 12.6; 14.4 → 13.6; 15.5 → 15.4; 17.2 → 16.7; 21.3 → 23.6
- c3_validators__v3__R1, validator_1 [other keys' devices]: 8.8 → 0.0; 10.3 → 0.0; 11.3 → 0.0; 12.1 → 0.0; 13.0 → 0.0; 13.8 → 0.0; 14.8 → 0.0; 16.1 → 0.0; 17.9 → 0.0; 22.2 → 0.0
- c3_validators__v3__R1, validator_2 [share 20%, all records]: 11.5 → 2.3; 13.6 → 2.9; 14.9 → 2.9; 16.1 → 2.3; 17.3 → 4.5; 18.6 → 3.9; 20.2 → 4.1; 22.1 → 3.5; 24.8 → 3.3; 31.6 → 3.4
- c3_validators__v3__R1, validator_2 [share 20%, its own devices]: 11.3 → 9.4; 13.2 → 12.5; 14.4 → 14.4; 15.4 → 9.7; 16.5 → 18.0; 17.6 → 19.8; 18.9 → 19.3; 20.5 → 22.2; 22.9 → 21.1; 28.5 → 28.3
- c3_validators__v3__R1, validator_2 [other keys' devices]: 11.6 → 0.0; 13.7 → 0.0; 15.1 → 0.0; 16.3 → 0.0; 17.5 → 0.0; 18.9 → 0.0; 20.5 → 0.0; 22.5 → 0.0; 25.2 → 0.0; 32.2 → 0.0
- c3_validators__v3__R100, observer: 1.8 → 2.1; 2.0 → 1.6; 2.1 → 2.5; 2.1 → 1.9; 2.2 → 2.4; 2.3 → 2.4; 2.4 → 2.7; 2.5 → 2.5; 2.7 → 2.9; 3.0 → 3.5
- c3_validators__v3__R100, cred_processor [all records]: 1.8 → 2.0; 2.0 → 1.6; 2.1 → 2.4; 2.1 → 2.0; 2.2 → 2.2; 2.3 → 2.4; 2.4 → 2.7; 2.5 → 2.6; 2.7 → 2.8; 3.0 → 3.5
- c3_validators__v3__R100, cred_processor [C's own transactions]: 1.8 → 2.0; 2.0 → 1.6; 2.1 → 2.5; 2.1 → 2.0; 2.2 → 2.3; 2.3 → 2.4; 2.4 → 2.8; 2.5 → 2.5; 2.7 → 2.9; 3.0 → 3.5
- c3_validators__v3__R100, cred_processor_keyed [all records]: 1.8 → 1.9; 2.0 → 1.9; 2.1 → 2.3; 2.1 → 2.1; 2.2 → 2.3; 2.3 → 2.5; 2.4 → 2.6; 2.5 → 2.8; 2.7 → 3.0; 3.1 → 3.4
- c3_validators__v3__R100, cred_processor_keyed [C's own transactions]: 1.8 → 1.8; 2.0 → 1.9; 2.1 → 2.3; 2.1 → 2.3; 2.2 → 2.4; 2.3 → 2.2; 2.4 → 2.7; 2.5 → 2.9; 2.7 → 3.2; 3.1 → 3.5
- c3_validators__v3__R100, validator: 1.6 → 2.6; 1.7 → 2.8; 1.8 → 2.8; 1.9 → 2.3; 2.0 → 2.6; 2.0 → 2.9; 2.1 → 3.2; 2.2 → 2.9; 2.4 → 2.7; 2.8 → 2.4
- c3_validators__v3__R100, validator_0 [share 50%, all records]: 3.6 → 2.0; 4.0 → 1.7; 4.3 → 2.7; 4.5 → 2.5; 4.7 → 2.8; 5.0 → 3.4; 5.2 → 2.7; 5.5 → 3.1; 6.0 → 2.6; 7.2 → 3.3
- c3_validators__v3__R100, validator_0 [share 50%, its own devices]: 3.6 → 3.7; 4.0 → 3.2; 4.3 → 5.0; 4.5 → 5.0; 4.7 → 5.0; 4.9 → 6.8; 5.2 → 5.1; 5.5 → 6.0; 5.9 → 6.0; 7.1 → 6.6
- c3_validators__v3__R100, validator_0 [other keys' devices]: 3.6 → 0.0; 4.1 → 0.0; 4.3 → 0.0; 4.5 → 0.0; 4.8 → 0.0; 5.0 → 0.0; 5.3 → 0.0; 5.6 → 0.0; 6.1 → 0.0; 7.2 → 0.0
- c3_validators__v3__R100, validator_1 [share 30%, all records]: 5.4 → 2.4; 6.1 → 2.0; 6.5 → 2.4; 6.9 → 2.8; 7.3 → 2.5; 7.7 → 2.3; 8.2 → 2.7; 8.8 → 2.4; 9.5 → 2.9; 11.5 → 3.1
- c3_validators__v3__R100, validator_1 [share 30%, its own devices]: 5.4 → 7.2; 6.0 → 7.2; 6.5 → 6.9; 6.9 → 8.4; 7.2 → 9.1; 7.6 → 6.8; 8.0 → 9.3; 8.6 → 8.8; 9.3 → 10.0; 11.3 → 11.7
- c3_validators__v3__R100, validator_1 [other keys' devices]: 5.5 → 0.0; 6.1 → 0.0; 6.6 → 0.0; 7.0 → 0.0; 7.3 → 0.0; 7.7 → 0.0; 8.2 → 0.0; 8.8 → 0.0; 9.6 → 0.0; 11.6 → 0.0
- c3_validators__v3__R100, validator_2 [share 20%, all records]: 7.5 → 1.7; 8.5 → 1.5; 9.2 → 2.5; 9.9 → 1.8; 10.5 → 2.2; 11.1 → 2.2; 11.9 → 1.9; 12.9 → 2.7; 14.4 → 2.0; 18.2 → 3.0
- c3_validators__v3__R100, validator_2 [share 20%, its own devices]: 7.3 → 7.1; 8.3 → 7.1; 9.0 → 10.3; 9.6 → 10.1; 10.1 → 9.6; 10.8 → 11.8; 11.5 → 10.1; 12.4 → 13.5; 13.9 → 13.5; 17.5 → 18.4
- c3_validators__v3__R100, validator_2 [other keys' devices]: 7.5 → 0.0; 8.6 → 0.0; 9.3 → 0.0; 9.9 → 0.0; 10.6 → 0.0; 11.2 → 0.0; 12.0 → 0.0; 13.0 → 0.0; 14.6 → 0.0; 18.4 → 0.0
- c3_volume__v0__R1, observer: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, observer_typed: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, first_hop: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, cred_processor [all records]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, cred_processor [C's own transactions]: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, gatekeeper: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, combined: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, content_server: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R1, validator: 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0; 100.0 → 100.0
- c3_volume__v0__R100, observer: 3.2 → 3.6; 3.5 → 3.6; 3.7 → 3.6; 3.9 → 4.4; 4.0 → 4.3; 4.2 → 4.0; 4.4 → 4.4; 4.6 → 5.1; 5.0 → 5.6; 5.7 → 6.1
- c3_volume__v0__R100, observer_typed: 3.2 → 3.3; 3.6 → 3.8; 3.7 → 3.8; 3.9 → 4.2; 4.0 → 4.9; 4.2 → 4.4; 4.4 → 4.0; 4.7 → 5.2; 5.0 → 5.5; 5.8 → 6.1
- c3_volume__v0__R100, first_hop: 3.2 → 3.6; 3.5 → 3.7; 3.7 → 3.7; 3.9 → 4.3; 4.0 → 4.3; 4.2 → 4.1; 4.4 → 4.5; 4.6 → 5.0; 5.0 → 5.6; 5.7 → 6.1
- c3_volume__v0__R100, cred_processor [all records]: 3.2 → 3.5; 3.5 → 3.7; 3.7 → 3.5; 3.9 → 4.4; 4.0 → 4.3; 4.2 → 4.1; 4.4 → 4.5; 4.6 → 5.1; 5.0 → 5.5; 5.7 → 6.1
- c3_volume__v0__R100, cred_processor [C's own transactions]: 3.2 → 3.5; 3.5 → 4.0; 3.7 → 3.5; 3.9 → 4.2; 4.0 → 4.4; 4.2 → 4.1; 4.4 → 4.5; 4.6 → 5.0; 5.0 → 5.4; 5.7 → 6.1
- c3_volume__v0__R100, gatekeeper: 3.2 → 3.5; 3.5 → 4.0; 3.7 → 3.6; 3.9 → 4.4; 4.0 → 4.1; 4.2 → 4.1; 4.4 → 4.5; 4.6 → 5.0; 5.0 → 5.5; 5.7 → 6.1
- c3_volume__v0__R100, combined: 3.2 → 3.6; 3.5 → 3.6; 3.7 → 3.9; 3.9 → 4.3; 4.0 → 4.3; 4.2 → 4.1; 4.4 → 4.7; 4.7 → 5.2; 5.0 → 5.5; 5.9 → 6.4
- c3_volume__v0__R100, content_server: 5.0 → 3.6; 5.8 → 4.1; 6.3 → 4.6; 6.7 → 4.7; 7.2 → 5.0; 7.7 → 5.1; 8.3 → 6.0; 9.1 → 5.8; 10.2 → 6.8; 13.0 → 7.9
- c3_volume__v0__R100, validator: 3.8 → 3.5; 4.1 → 4.1; 4.4 → 4.3; 4.6 → 4.1; 4.8 → 5.3; 5.0 → 5.0; 5.3 → 5.4; 5.5 → 5.9; 5.9 → 5.6; 7.0 → 7.3
- c3_volume__v10__R1, observer: 16.9 → 17.4; 19.3 → 20.2; 20.9 → 21.9; 22.3 → 24.2; 23.8 → 25.4; 25.3 → 26.4; 26.9 → 30.3; 29.1 → 33.3; 32.1 → 35.0; 39.7 → 42.6
- c3_volume__v10__R1, observer_typed: 17.0 → 17.8; 19.4 → 21.1; 21.0 → 21.8; 22.5 → 22.9; 24.0 → 26.0; 25.5 → 26.2; 27.1 → 31.0; 29.3 → 32.9; 32.5 → 34.3; 40.2 → 42.8
- c3_volume__v10__R1, first_hop: 16.9 → 17.3; 19.3 → 20.2; 20.9 → 22.0; 22.3 → 23.8; 23.8 → 25.6; 25.3 → 26.7; 26.9 → 30.2; 29.1 → 33.0; 32.2 → 34.6; 39.7 → 42.7
- c3_volume__v10__R1, cred_processor [all records]: 16.9 → 17.4; 19.3 → 20.3; 20.9 → 21.9; 22.3 → 23.7; 23.7 → 25.8; 25.2 → 26.8; 26.9 → 30.1; 29.0 → 33.0; 32.1 → 34.7; 39.6 → 42.7
- c3_volume__v10__R1, cred_processor [C's own transactions]: 16.8 → 17.1; 19.2 → 19.9; 20.8 → 21.3; 22.2 → 24.5; 23.6 → 25.3; 25.1 → 27.3; 26.8 → 28.8; 28.9 → 33.9; 31.9 → 34.6; 39.4 → 42.3
- c3_volume__v10__R1, gatekeeper: 16.9 → 17.9; 19.3 → 20.6; 20.9 → 21.8; 22.4 → 24.1; 23.8 → 25.5; 25.3 → 27.7; 27.0 → 29.5; 29.2 → 33.4; 32.3 → 34.3; 40.0 → 42.6
- c3_volume__v10__R1, combined: 16.9 → 17.8; 19.4 → 20.4; 21.0 → 21.9; 22.4 → 24.2; 23.9 → 26.2; 25.4 → 27.3; 27.1 → 30.4; 29.3 → 33.1; 32.5 → 35.0; 40.4 → 43.8
- c3_volume__v10__R1, content_server: 21.5 → 19.4; 25.6 → 23.3; 28.3 → 25.5; 30.9 → 26.2; 33.4 → 29.2; 36.2 → 30.6; 39.3 → 33.5; 43.3 → 36.1; 49.0 → 40.1; 61.8 → 50.2
- c3_volume__v10__R1, validator: 18.5 → 19.6; 21.4 → 22.3; 23.3 → 24.4; 25.1 → 24.6; 26.8 → 28.5; 28.7 → 29.3; 30.9 → 31.1; 33.6 → 35.0; 37.4 → 37.7; 46.6 → 46.0
- c3_volume__v10__R100, observer: 3.0 → 3.1; 3.2 → 3.4; 3.4 → 3.3; 3.5 → 3.5; 3.7 → 4.0; 3.8 → 4.0; 4.0 → 4.5; 4.2 → 4.3; 4.5 → 4.9; 5.2 → 5.9
- c3_volume__v10__R100, observer_typed: 3.0 → 3.2; 3.3 → 3.0; 3.4 → 3.6; 3.6 → 4.0; 3.7 → 4.2; 3.9 → 3.7; 4.1 → 4.3; 4.3 → 4.4; 4.6 → 5.0; 5.3 → 5.8
- c3_volume__v10__R100, first_hop: 3.0 → 3.1; 3.2 → 3.5; 3.4 → 3.4; 3.5 → 3.6; 3.7 → 3.9; 3.8 → 4.0; 4.0 → 4.3; 4.2 → 4.3; 4.5 → 5.0; 5.2 → 5.8
- c3_volume__v10__R100, cred_processor [all records]: 3.0 → 3.1; 3.2 → 3.5; 3.4 → 3.4; 3.5 → 3.6; 3.7 → 3.9; 3.8 → 4.0; 4.0 → 4.4; 4.2 → 4.3; 4.5 → 4.9; 5.2 → 5.8
- c3_volume__v10__R100, cred_processor [C's own transactions]: 3.0 → 3.2; 3.2 → 3.5; 3.4 → 3.3; 3.5 → 3.6; 3.7 → 3.8; 3.8 → 3.9; 4.0 → 4.5; 4.2 → 4.3; 4.5 → 4.8; 5.2 → 5.9
- c3_volume__v10__R100, gatekeeper: 3.0 → 3.2; 3.2 → 3.6; 3.4 → 3.3; 3.6 → 3.8; 3.7 → 3.8; 3.8 → 4.1; 4.0 → 4.0; 4.2 → 4.4; 4.5 → 5.0; 5.2 → 5.8
- c3_volume__v10__R100, combined: 3.0 → 3.1; 3.3 → 3.5; 3.4 → 3.5; 3.6 → 3.7; 3.7 → 4.0; 3.9 → 4.1; 4.1 → 4.3; 4.3 → 4.6; 4.6 → 5.1; 5.4 → 5.9
- c3_volume__v10__R100, content_server: 4.7 → 3.6; 5.4 → 3.8; 5.9 → 4.2; 6.3 → 4.3; 6.7 → 4.6; 7.2 → 5.0; 7.7 → 5.0; 8.4 → 5.5; 9.4 → 6.2; 12.1 → 7.2
- c3_volume__v10__R100, validator: 3.5 → 3.1; 3.8 → 3.8; 4.1 → 4.2; 4.2 → 4.0; 4.4 → 4.7; 4.6 → 4.9; 4.8 → 4.5; 5.1 → 5.7; 5.5 → 5.1; 6.5 → 6.6
- c3_volume__v50__R1, observer: 5.5 → 6.5; 6.2 → 7.5; 6.5 → 8.2; 6.9 → 7.2; 7.2 → 6.3; 7.5 → 9.7; 7.9 → 9.3; 8.3 → 9.6; 9.0 → 10.9; 10.6 → 10.8
- c3_volume__v50__R1, observer_typed: 5.6 → 5.4; 6.2 → 8.2; 6.6 → 7.7; 6.9 → 8.0; 7.2 → 6.6; 7.6 → 9.0; 8.0 → 10.1; 8.4 → 9.3; 9.1 → 10.2; 10.7 → 11.3
- c3_volume__v50__R1, first_hop: 5.5 → 6.2; 6.2 → 7.6; 6.5 → 8.3; 6.9 → 7.2; 7.2 → 6.6; 7.5 → 9.3; 7.9 → 9.2; 8.3 → 9.7; 9.0 → 10.8; 10.6 → 10.8
- c3_volume__v50__R1, cred_processor [all records]: 5.5 → 6.2; 6.1 → 7.7; 6.5 → 8.3; 6.8 → 7.3; 7.2 → 6.4; 7.5 → 9.3; 7.9 → 9.3; 8.3 → 9.8; 9.0 → 10.7; 10.6 → 10.8
- c3_volume__v50__R1, cred_processor [C's own transactions]: 5.5 → 6.1; 6.1 → 7.4; 6.5 → 8.4; 6.8 → 7.5; 7.2 → 6.3; 7.5 → 9.9; 7.9 → 9.0; 8.3 → 9.7; 9.0 → 10.7; 10.6 → 10.9
- c3_volume__v50__R1, gatekeeper: 5.5 → 5.7; 6.2 → 7.7; 6.5 → 7.9; 6.9 → 7.1; 7.2 → 6.7; 7.5 → 8.8; 7.9 → 10.1; 8.3 → 9.1; 9.0 → 10.8; 10.6 → 10.9
- c3_volume__v50__R1, combined: 5.5 → 6.0; 6.2 → 7.7; 6.6 → 8.2; 6.9 → 7.2; 7.2 → 6.9; 7.6 → 9.3; 8.0 → 9.6; 8.4 → 9.7; 9.1 → 10.7; 10.9 → 11.5
- c3_volume__v50__R1, content_server: 8.2 → 6.7; 9.5 → 7.0; 10.4 → 7.5; 11.2 → 8.5; 12.0 → 9.4; 12.9 → 9.9; 14.0 → 11.1; 15.3 → 11.9; 17.2 → 11.4; 22.2 → 15.5
- c3_volume__v50__R1, validator: 6.3 → 6.7; 7.1 → 7.4; 7.6 → 7.7; 8.0 → 9.0; 8.4 → 8.1; 8.8 → 8.4; 9.3 → 9.3; 10.0 → 11.3; 10.8 → 11.2; 12.9 → 12.7
- c3_volume__v50__R100, observer: 2.3 → 2.7; 2.5 → 2.9; 2.6 → 2.9; 2.7 → 2.7; 2.8 → 2.8; 3.0 → 3.2; 3.1 → 3.4; 3.2 → 3.9; 3.5 → 3.5; 4.0 → 4.1
- c3_volume__v50__R100, observer_typed: 2.3 → 2.4; 2.5 → 2.8; 2.6 → 2.9; 2.8 → 3.3; 2.9 → 2.7; 3.0 → 2.9; 3.1 → 3.2; 3.3 → 3.9; 3.5 → 3.8; 4.0 → 4.1
- c3_volume__v50__R100, first_hop: 2.3 → 2.7; 2.5 → 3.0; 2.6 → 2.9; 2.7 → 2.8; 2.8 → 2.9; 3.0 → 3.0; 3.1 → 3.4; 3.2 → 3.8; 3.5 → 3.6; 4.0 → 4.2
- c3_volume__v50__R100, cred_processor [all records]: 2.3 → 2.7; 2.5 → 3.0; 2.6 → 3.0; 2.7 → 2.7; 2.8 → 2.9; 3.0 → 3.0; 3.1 → 3.4; 3.2 → 3.8; 3.5 → 3.6; 4.0 → 4.2
- c3_volume__v50__R100, cred_processor [C's own transactions]: 2.3 → 2.8; 2.5 → 2.9; 2.6 → 2.9; 2.7 → 2.7; 2.8 → 2.8; 3.0 → 3.0; 3.1 → 3.6; 3.2 → 3.7; 3.5 → 3.5; 4.0 → 4.2
- c3_volume__v50__R100, gatekeeper: 2.3 → 2.8; 2.5 → 2.9; 2.6 → 2.9; 2.7 → 2.8; 2.8 → 2.9; 3.0 → 2.7; 3.1 → 3.7; 3.2 → 3.7; 3.5 → 3.7; 4.0 → 4.1
- c3_volume__v50__R100, combined: 2.3 → 2.7; 2.5 → 2.9; 2.6 → 3.0; 2.7 → 2.7; 2.9 → 2.9; 3.0 → 3.1; 3.1 → 3.5; 3.3 → 3.8; 3.5 → 3.8; 4.1 → 4.3
- c3_volume__v50__R100, content_server: 3.7 → 2.9; 4.3 → 3.0; 4.6 → 3.6; 5.0 → 3.4; 5.3 → 3.6; 5.7 → 4.1; 6.1 → 3.9; 6.6 → 4.3; 7.4 → 4.9; 9.5 → 5.2
- c3_volume__v50__R100, validator: 2.7 → 3.1; 3.0 → 3.2; 3.1 → 3.0; 3.3 → 3.3; 3.4 → 3.6; 3.6 → 4.0; 3.7 → 3.7; 3.9 → 4.1; 4.2 → 3.5; 4.9 → 5.1
