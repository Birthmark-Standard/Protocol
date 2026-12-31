# What the full H4 run needs, from a dry run

This machine: 4 processors, 3 workers, 13 GB for the runs. The seeds are dry-run seeds. No rate here is a result.

- **Time:** about 33 minutes, of which the models are 2.

| Cell | Devices | Runs | Seconds a run | Peak GB | At a time | Minutes |
|---|---|---|---|---|---|---|
| `H4_none_off5_7d` | 30 | 100 | 1.2 | 0.5 | 3 | 1 |
| `H4_none_off5_7d` | 100 | 100 | 3.7 | 1.5 | 3 | 2 |
| `H4_none_off5_7d` | 300 | 30 | 12.9 | 4.6 | 1 | 6 |
| `H4_log_off5_7d` | 30 | 100 | 2.6 | 1.5 | 3 | 1 |
| `H4_log_off5_7d` | 100 | 100 | 9.1 | 3.2 | 3 | 5 |
| `H4_log_off5_7d` | 300 | 30 | 31.5 | 8.5 | 1 | 16 |
| `H2_off5_7d` | 30 | on file | 14.2 | 1.0 | 3 | 0 |
| `H2_off5_7d` | 100 | on file | 34.1 | 3.1 | 3 | 0 |
| `H2_off5_7d` | 300 | on file | 68.3 | 8.8 | 1 | 0 |
