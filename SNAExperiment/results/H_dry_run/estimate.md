# What the full H run needs, from a dry run

This machine: 4 processors, 4 workers, 13 GB for the runs. The seeds are dry-run seeds. No rate here is a result.

- **Time:** about 6 h 17 min. 19 h 15 min of work for one worker, and 8 minutes for the models.
- **Memory:** 10.6 GB for the largest run.
- **Disk:** about 0.9 GB, of which the models are 39 MB. The tables add a few MB.

| Cell | Devices | Runs | Seconds a run | Peak GB | At a time | Minutes | Disk, MB |
|---|---|---|---|---|---|---|---|
| `H1_single` | 10 | 400 | 0.4 | 0.1 | 4 | 1 | 5 |
| `H1_single` | 30 | 400 | 0.5 | 0.1 | 4 | 1 | 4 |
| `H1_single` | 100 | 1000 | 1.0 | 0.2 | 4 | 4 | 19 |
| `H1_single` | 300 | 400 | 2.7 | 0.5 | 4 | 5 | 24 |
| `H1_decoys` | 10 | 200 | 1.8 | 0.3 | 4 | 1 | 3 |
| `H1_decoys` | 30 | 200 | 1.3 | 0.5 | 4 | 1 | 3 |
| `H1_delay` | 10 | 100 | 0.4 | 0.5 | 4 | 0 | 2 |
| `H1_delay` | 30 | 100 | 1.2 | 0.6 | 4 | 0 | 6 |
| `H1_delay` | 100 | 100 | 4.6 | 1.6 | 4 | 2 | 18 |
| `H1_delay` | 300 | 30 | 15.7 | 5.0 | 2 | 4 | 17 |
| `H2_off5_7d` | 30 | 100 | 7.6 | 0.9 | 4 | 3 | 29 |
| `H2_off5_7d` | 100 | 100 | 19.9 | 2.9 | 4 | 8 | 89 |
| `H2_off5_7d` | 300 | 30 | 57.7 | 8.3 | 1 | 29 | 81 |
| `H2_delay_off5_7d` | 30 | 100 | 8.3 | 1.2 | 4 | 3 | 27 |
| `H2_delay_off5_7d` | 100 | 100 | 24.3 | 3.5 | 3 | 14 | 74 |
| `H2_delay_off5_7d` | 300 | 30 | 73.0 | 10.6 | 1 | 37 | 78 |
| `H2_delay_off20_7d` | 30 | 100 | 7.0 | 1.0 | 4 | 3 | 25 |
| `H2_delay_off20_7d` | 100 | 100 | 20.6 | 3.0 | 3 | 11 | 72 |
| `H2_delay_off20_7d` | 300 | 30 | 63.5 | 10.6 | 1 | 32 | 74 |
| `H3_filler` | 100 | 1000 | 4.1 | 0.2 | 4 | 17 | 11 |
| `H3_filler` | 300 | 400 | 14.5 | 0.5 | 4 | 24 | 15 |
| `H3_control` | 100 | 200 | 0.9 | 0.3 | 4 | 1 | 3 |
| `H3_control` | 300 | 200 | 2.3 | 0.6 | 4 | 2 | 11 |
| `H3_plant_split` | 100 | 400 | 4.1 | 0.6 | 4 | 7 | 4 |
| `H3_plant_size` | 100 | 400 | 4.2 | 0.6 | 4 | 7 | 4 |
| `H3_plant_order` | 100 | 1000 | 4.3 | 0.5 | 4 | 18 | 11 |
| `H3_plant_hold` | 100 | 400 | 4.0 | 0.6 | 4 | 7 | 4 |
| `H3_none` | 10 | 400 | 0.3 | 0.5 | 4 | 0 | 11 |
| `H3_none` | 30 | 400 | 0.4 | 0.5 | 4 | 1 | 11 |
| `H3_none` | 100 | 400 | 1.6 | 0.5 | 4 | 3 | 11 |
| `H3_none` | 300 | 400 | 18.8 | 0.6 | 4 | 31 | 26 |
| `H3_no_mark` | 10 | 400 | 3.9 | 0.5 | 4 | 6 | 6 |
| `H3_no_mark` | 30 | 400 | 4.2 | 0.5 | 4 | 7 | 5 |
| `H3_no_mark` | 100 | 400 | 9.7 | 0.5 | 4 | 16 | 9 |
| `H3_no_mark` | 300 | 400 | 38.2 | 1.1 | 4 | 64 | 29 |
