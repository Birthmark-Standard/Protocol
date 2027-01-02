# What the full H5 run needs, from a dry run

This machine: 4 processors, 3 workers, 12 GB for the runs. The seeds are dry-run seeds. No rate here is a result.

- **Time:** about 4 h 33 min, of which the models are 8 minutes.

| Cell | Devices | Runs | Seconds a run | Peak GB | At a time | Minutes |
|---|---|---|---|---|---|---|
| `H5_now_off5_7d` | 30 | 100 | 9.0 | 1.2 | 3 | 5 |
| `H5_now_off5_7d` | 100 | 100 | 24.6 | 3.9 | 2 | 20 |
| `H5_now_off5_7d` | 300 | 30 | 73.0 | 10.9 | 1 | 37 |
| `H5_seg6_off5_7d` | 30 | 100 | 7.9 | 1.2 | 3 | 4 |
| `H5_seg6_off5_7d` | 100 | 100 | 24.1 | 3.9 | 2 | 20 |
| `H5_seg6_off5_7d` | 300 | 30 | 74.7 | 10.9 | 1 | 37 |
| `H5_now_long_7d` | 30 | 100 | 8.9 | 1.3 | 3 | 5 |
| `H5_now_long_7d` | 100 | 100 | 24.3 | 3.9 | 2 | 20 |
| `H5_now_long_7d` | 300 | 30 | 71.7 | 10.9 | 1 | 36 |
| `H5_seg6_long_7d` | 30 | 100 | 8.0 | 1.3 | 3 | 4 |
| `H5_seg6_long_7d` | 100 | 100 | 24.0 | 3.9 | 2 | 20 |
| `H5_seg6_long_7d` | 300 | 30 | 72.3 | 10.9 | 1 | 36 |
| `H5_seg6_single` | 10 | 100 | 1.9 | 1.2 | 3 | 1 |
| `H5_seg6_single` | 30 | 100 | 3.9 | 1.3 | 3 | 2 |
| `H5_seg6_single` | 100 | 100 | 12.0 | 1.8 | 3 | 7 |
| `H5_seg6_single` | 300 | 30 | 37.9 | 5.3 | 2 | 9 |
| `H2_delay_off5_7d` | 30 | on file | 8.2 | 1.2 | 3 | 0 |
| `H2_delay_off5_7d` | 100 | on file | 24.2 | 3.8 | 2 | 0 |
| `H2_delay_off5_7d` | 300 | on file | 70.6 | 10.7 | 1 | 0 |
