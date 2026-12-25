# F1 groups at R = 100 and R = 300

Built from the raw outputs of the F1 full run by `python -m sna.fgroups` (`sna/fgroups.py`). Read only: no simulation and no rerun. These tables are new. They do not replace `TABLES_F.md` or `TABLES_F.json`.

## Definitions

- **At R = 1** a run has one real device, so the F1 tables group whole runs.
- **At R = 100 and R = 300** a run has about 103 and 308 real devices. Each scored record goes to its own device's group.
- **Realized rate:** a real device's captures over its run's horizon, in an hour.
- **Rate tertiles:** cut points over the cell's real devices, pooled over all runs, by realized rate (sna/f.py, `_group_sets`). Tertile 1 is at or below the first cut point, tertile 3 above the second.
- **Sessions:** the device's own sessions flag. W0 cells have no sessions, so they get no sessions rows.
- **Deciles, top 5% and top 1%:** cut points over the same pooled devices.
- **Rows of a vantage:** all of the vantage's records, as in F1's E1-style rows. For the node vantages, that is every node's view of every record.
- **Interval:** 95%, resampling whole runs (runs with records in the group), as the existing tables.
- **Unstable:** fewer than 50 right or 50 wrong decisions.
- **Shares:** the group's share of the cell's records and of its right decisions, at that vantage.
- **Runs:** the runs with at least one record in the group. **Devices:** the group's real devices over all runs, with or without records.
- **The JSON file** also holds the R = 1 rows this code builds for the R = 1 check.

Code commit of the run: `9bf908bfeb78116cf0202b44350ec6681c93914a`. Seed set: evaluation.

## Stage A: what the raw files hold

The vantage tables store each record's device relabeled through the run's tie-break permutation (attacks.compute, `_relabel`). The permutation is rebuilt from its seed and the run's identities, and checked: every decoded record is a real device, and no device has more scored records than it posted.

| Cell | R | Device behind every scored record | Realized rate and sessions | Sessions defined | Permutation rebuilt over | Missing |
|---|---|---|---|---|---|---|
| `F1_main` | 1 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_off_mixed` | 1 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_w0_bridge` | 1 | yes | yes | no | identities with a transaction or a packet | none |
| `F1_off_w0` | 1 | yes | yes | no | identities with a transaction or a packet | none |
| `F1_ctl_no_holds` | 1 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_cred` | 1 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_content` | 1 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_f` | 1 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_main` | 100 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_off_mixed` | 100 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_w0_bridge` | 100 | yes | yes | no | identities with a transaction or a packet | none |
| `F1_off_w0` | 100 | yes | yes | no | identities with a transaction or a packet | none |
| `F1_ctl_no_holds` | 100 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_cred` | 100 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_content` | 100 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_f` | 100 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_main` | 300 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_off_mixed` | 300 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_w0_bridge` | 300 | yes | yes | no | identities with a transaction or a packet | none |
| `F1_off_w0` | 300 | yes | yes | no | identities with a transaction or a packet | none |
| `F1_ctl_no_holds` | 300 | yes | yes | yes | identities with a transaction or a packet | none |
| `F1_ctl_first_relay_cred` | 300 | yes | yes | yes | identities with a transaction or a packet | none |

## Sum check

The three tertiles must add up to the cell: the same right decisions and records, so the record-weighted tertile rate equals the cell's rate. The cell's counts must equal the E1-style rows of `TABLES_F.json`.

| Cell | R | Vantage | Cell rate | Tertiles, weighted | TABLES_F.json | Add up | Equal to TABLES_F |
|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | Combined | 7.37% (48653 of 660280) | 7.37% | 7.37% | yes | yes |
| `F1_main` | 100 | Content server | 8.62% (5693 of 66028) | 8.62% | 8.62% | yes | yes |
| `F1_main` | 100 | Credential processor | 7.23% (40573 of 561238) | 7.23% | 7.23% | yes | yes |
| `F1_main` | 100 | First hop, content | 7.23% (47732 of 660280) | 7.23% | 7.23% | yes | yes |
| `F1_main` | 100 | First hop, credential | 7.23% (47732 of 660280) | 7.23% | 7.23% | yes | yes |
| `F1_main` | 100 | Gatekeeper | 7.23% (7159 of 99042) | 7.23% | 7.23% | yes | yes |
| `F1_main` | 100 | Passive observer | 7.23% (2387 of 33014) | 7.23% | 7.23% | yes | yes |
| `F1_main` | 100 | Validator | 7.16% (2364 of 33014) | 7.16% | 7.16% | yes | yes |
| `F1_off_mixed` | 100 | Combined | 8.18% (51858 of 634160) | 8.18% | 8.18% | yes | yes |
| `F1_off_mixed` | 100 | Content server | 8.42% (5340 of 63416) | 8.42% | 8.42% | yes | yes |
| `F1_off_mixed` | 100 | Credential processor | 8.15% (43936 of 539036) | 8.15% | 8.15% | yes | yes |
| `F1_off_mixed` | 100 | First hop, content | 8.15% (51701 of 634160) | 8.15% | 8.15% | yes | yes |
| `F1_off_mixed` | 100 | First hop, credential | 8.15% (51701 of 634160) | 8.15% | 8.15% | yes | yes |
| `F1_off_mixed` | 100 | Gatekeeper | 8.14% (7741 of 95124) | 8.14% | 8.14% | yes | yes |
| `F1_off_mixed` | 100 | Passive observer | 8.15% (2585 of 31708) | 8.15% | 8.15% | yes | yes |
| `F1_off_mixed` | 100 | Validator | 8.21% (2602 of 31708) | 8.21% | 8.21% | yes | yes |
| `F1_w0_bridge` | 100 | Combined | 1.35% (8222 of 610980) | 1.35% | 1.35% | yes | yes |
| `F1_w0_bridge` | 100 | Content server | 2.51% (1531 of 61098) | 2.51% | 2.51% | yes | yes |
| `F1_w0_bridge` | 100 | Credential processor | 1.22% (6349 of 519333) | 1.22% | 1.22% | yes | yes |
| `F1_w0_bridge` | 100 | First hop, content | 1.22% (7435 of 610980) | 1.22% | 1.22% | yes | yes |
| `F1_w0_bridge` | 100 | First hop, credential | 1.22% (7435 of 610980) | 1.22% | 1.22% | yes | yes |
| `F1_w0_bridge` | 100 | Gatekeeper | 1.23% (1125 of 91647) | 1.23% | 1.23% | yes | yes |
| `F1_w0_bridge` | 100 | Passive observer | 1.21% (371 of 30549) | 1.21% | 1.21% | yes | yes |
| `F1_w0_bridge` | 100 | Validator | 1.15% (351 of 30549) | 1.15% | 1.15% | yes | yes |
| `F1_off_w0` | 100 | Combined | 2.58% (15756 of 609820) | 2.58% | 2.58% | yes | yes |
| `F1_off_w0` | 100 | Content server | 3.05% (1863 of 60982) | 3.05% | 3.05% | yes | yes |
| `F1_off_w0` | 100 | Credential processor | 2.53% (13132 of 518347) | 2.53% | 2.53% | yes | yes |
| `F1_off_w0` | 100 | First hop, content | 2.53% (15424 of 609820) | 2.53% | 2.53% | yes | yes |
| `F1_off_w0` | 100 | First hop, credential | 2.53% (15424 of 609820) | 2.53% | 2.53% | yes | yes |
| `F1_off_w0` | 100 | Gatekeeper | 2.52% (2307 of 91473) | 2.52% | 2.52% | yes | yes |
| `F1_off_w0` | 100 | Passive observer | 2.54% (774 of 30491) | 2.54% | 2.54% | yes | yes |
| `F1_off_w0` | 100 | Validator | 2.70% (824 of 30491) | 2.70% | 2.70% | yes | yes |
| `F1_ctl_no_holds` | 100 | Combined | 10.34% (66984 of 647520) | 10.34% | 10.34% | yes | yes |
| `F1_ctl_no_holds` | 100 | Content server | 36.13% (23393 of 64752) | 36.13% | 36.13% | yes | yes |
| `F1_ctl_no_holds` | 100 | Credential processor | 7.48% (41157 of 550392) | 7.48% | 7.48% | yes | yes |
| `F1_ctl_no_holds` | 100 | First hop, content | 7.48% (48420 of 647520) | 7.48% | 7.48% | yes | yes |
| `F1_ctl_no_holds` | 100 | First hop, credential | 7.48% (48420 of 647520) | 7.48% | 7.48% | yes | yes |
| `F1_ctl_no_holds` | 100 | Gatekeeper | 7.49% (7276 of 97128) | 7.49% | 7.49% | yes | yes |
| `F1_ctl_no_holds` | 100 | Passive observer | 7.48% (2421 of 32376) | 7.48% | 7.48% | yes | yes |
| `F1_ctl_no_holds` | 100 | Validator | 7.47% (2420 of 32376) | 7.47% | 7.47% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | Combined | 5.29% (33009 of 623940) | 5.29% | 5.29% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | Content server | 7.33% (4576 of 62394) | 7.33% | 7.33% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | 5.06% (26862 of 530349) | 5.06% | 5.06% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | 5.06% (31600 of 623940) | 5.06% | 5.06% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | 5.06% (31600 of 623940) | 5.06% | 5.06% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | 5.07% (4742 of 93591) | 5.07% | 5.07% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | 5.06% (1580 of 31197) | 5.06% | 5.06% | yes | yes |
| `F1_ctl_first_relay_cred` | 100 | Validator | 5.16% (1611 of 31197) | 5.16% | 5.16% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | Combined | 4.35% (3218 of 73900) | 4.35% | 4.35% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | Content server | 4.82% (356 of 7390) | 4.82% | 4.82% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | Credential processor | 4.30% (2703 of 62815) | 4.30% | 4.30% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | First hop, content | 4.30% (3180 of 73900) | 4.30% | 4.30% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | 4.30% (3180 of 73900) | 4.30% | 4.30% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | 4.30% (477 of 11085) | 4.30% | 4.30% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | Passive observer | 4.30% (159 of 3695) | 4.30% | 4.30% | yes | yes |
| `F1_ctl_first_relay_content` | 100 | Validator | 4.22% (156 of 3695) | 4.22% | 4.22% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | Combined | 4.55% (3364 of 73900) | 4.55% | 4.55% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | Content server | 5.83% (431 of 7390) | 5.83% | 5.83% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | Credential processor | 4.41% (2770 of 62815) | 4.41% | 4.41% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | First hop, content | 4.41% (3258 of 73900) | 4.41% | 4.41% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | 4.41% (3258 of 73900) | 4.41% | 4.41% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | 4.44% (492 of 11085) | 4.44% | 4.44% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | Passive observer | 4.44% (164 of 3695) | 4.44% | 4.44% | yes | yes |
| `F1_ctl_first_relay_f` | 100 | Validator | 4.47% (165 of 3695) | 4.47% | 4.47% | yes | yes |
| `F1_main` | 300 | Combined | 3.24% (64793 of 2000820) | 3.24% | 3.24% | yes | yes |
| `F1_main` | 300 | Content server | 4.22% (8453 of 200082) | 4.22% | 4.22% | yes | yes |
| `F1_main` | 300 | Credential processor | 3.13% (53220 of 1700697) | 3.13% | 3.13% | yes | yes |
| `F1_main` | 300 | First hop, content | 3.13% (62609 of 2000820) | 3.13% | 3.13% | yes | yes |
| `F1_main` | 300 | First hop, credential | 3.13% (62609 of 2000820) | 3.13% | 3.13% | yes | yes |
| `F1_main` | 300 | Gatekeeper | 3.13% (9390 of 300123) | 3.13% | 3.13% | yes | yes |
| `F1_main` | 300 | Passive observer | 3.13% (3131 of 100041) | 3.13% | 3.13% | yes | yes |
| `F1_main` | 300 | Validator | 3.18% (3186 of 100041) | 3.18% | 3.18% | yes | yes |
| `F1_off_mixed` | 300 | Combined | 5.37% (107612 of 2004300) | 5.37% | 5.37% | yes | yes |
| `F1_off_mixed` | 300 | Content server | 5.54% (11104 of 200430) | 5.54% | 5.54% | yes | yes |
| `F1_off_mixed` | 300 | Credential processor | 5.35% (91138 of 1703655) | 5.35% | 5.35% | yes | yes |
| `F1_off_mixed` | 300 | First hop, content | 5.35% (107209 of 2004300) | 5.35% | 5.35% | yes | yes |
| `F1_off_mixed` | 300 | First hop, credential | 5.35% (107209 of 2004300) | 5.35% | 5.35% | yes | yes |
| `F1_off_mixed` | 300 | Gatekeeper | 5.35% (16079 of 300645) | 5.35% | 5.35% | yes | yes |
| `F1_off_mixed` | 300 | Passive observer | 5.35% (5359 of 100215) | 5.35% | 5.35% | yes | yes |
| `F1_off_mixed` | 300 | Validator | 5.37% (5386 of 100215) | 5.37% | 5.37% | yes | yes |
| `F1_w0_bridge` | 300 | Combined | 0.76% (14030 of 1852820) | 0.76% | 0.76% | yes | yes |
| `F1_w0_bridge` | 300 | Content server | 1.32% (2447 of 185282) | 1.32% | 1.32% | yes | yes |
| `F1_w0_bridge` | 300 | Credential processor | 0.69% (10888 of 1574897) | 0.69% | 0.69% | yes | yes |
| `F1_w0_bridge` | 300 | First hop, content | 0.70% (12881 of 1852820) | 0.70% | 0.70% | yes | yes |
| `F1_w0_bridge` | 300 | First hop, credential | 0.70% (12881 of 1852820) | 0.70% | 0.70% | yes | yes |
| `F1_w0_bridge` | 300 | Gatekeeper | 0.69% (1923 of 277923) | 0.69% | 0.69% | yes | yes |
| `F1_w0_bridge` | 300 | Passive observer | 0.69% (640 of 92641) | 0.69% | 0.69% | yes | yes |
| `F1_w0_bridge` | 300 | Validator | 0.71% (656 of 92641) | 0.71% | 0.71% | yes | yes |
| `F1_off_w0` | 300 | Combined | 1.36% (25139 of 1847680) | 1.36% | 1.36% | yes | yes |
| `F1_off_w0` | 300 | Content server | 1.58% (2919 of 184768) | 1.58% | 1.58% | yes | yes |
| `F1_off_w0` | 300 | Credential processor | 1.33% (20929 of 1570528) | 1.33% | 1.33% | yes | yes |
| `F1_off_w0` | 300 | First hop, content | 1.33% (24663 of 1847680) | 1.33% | 1.33% | yes | yes |
| `F1_off_w0` | 300 | First hop, credential | 1.33% (24663 of 1847680) | 1.33% | 1.33% | yes | yes |
| `F1_off_w0` | 300 | Gatekeeper | 1.35% (3750 of 277152) | 1.35% | 1.35% | yes | yes |
| `F1_off_w0` | 300 | Passive observer | 1.33% (1232 of 92384) | 1.33% | 1.33% | yes | yes |
| `F1_off_w0` | 300 | Validator | 1.57% (1448 of 92384) | 1.57% | 1.57% | yes | yes |
| `F1_ctl_no_holds` | 300 | Combined | 5.13% (103256 of 2011580) | 5.13% | 5.13% | yes | yes |
| `F1_ctl_no_holds` | 300 | Content server | 19.66% (39542 of 201158) | 19.66% | 19.66% | yes | yes |
| `F1_ctl_no_holds` | 300 | Credential processor | 3.52% (60231 of 1709843) | 3.52% | 3.52% | yes | yes |
| `F1_ctl_no_holds` | 300 | First hop, content | 3.52% (70860 of 2011580) | 3.52% | 3.52% | yes | yes |
| `F1_ctl_no_holds` | 300 | First hop, credential | 3.52% (70860 of 2011580) | 3.52% | 3.52% | yes | yes |
| `F1_ctl_no_holds` | 300 | Gatekeeper | 3.50% (10561 of 301737) | 3.50% | 3.50% | yes | yes |
| `F1_ctl_no_holds` | 300 | Passive observer | 3.52% (3543 of 100579) | 3.52% | 3.52% | yes | yes |
| `F1_ctl_no_holds` | 300 | Validator | 3.49% (3511 of 100579) | 3.49% | 3.49% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | Combined | 4.05% (80529 of 1986120) | 4.05% | 4.05% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | Content server | 5.06% (10053 of 198612) | 5.06% | 5.06% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | 3.94% (66551 of 1688202) | 3.94% | 3.94% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | 3.94% (78327 of 1986120) | 3.94% | 3.94% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | 3.94% (78327 of 1986120) | 3.94% | 3.94% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | 3.93% (11710 of 297918) | 3.93% | 3.93% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | 3.94% (3909 of 99306) | 3.94% | 3.94% | yes | yes |
| `F1_ctl_first_relay_cred` | 300 | Validator | 3.83% (3799 of 99306) | 3.83% | 3.83% | yes | yes |

## R = 1 check

At R = 1 this code's per-device groups must give the counts of the F1 tables' own group rows. 288 of 288 rows are equal.

## Group rows: passive observer and content server

### `F1_main`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | Passive observer | all | 100 | 10300 | 33014 | 2387 | 7.23% [5.42%, 9.10%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3820 | 2362 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | Passive observer | rate tertile 2 | 100 | 3280 | 6633 | 8 | 0.12% [0.00%, 0.37%], unstable | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3200 | 24019 | 2379 | 9.90% [7.55%, 12.37%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | Passive observer | sessions | 100 | 2057 | 9703 | 1917 | 19.76% [14.46%, 25.11%] | 0.49% | 29.39% | 80.31% |
| `F1_main` | 100 | Passive observer | no sessions | 100 | 8243 | 23311 | 470 | 2.02% [0.91%, 3.22%] | 0.49% | 70.61% | 19.69% |
| `F1_main` | 100 | Content server | all | 100 | 10300 | 66028 | 5693 | 8.62% [6.97%, 10.29%] | 0.54% | 100.00% | 100.00% |
| `F1_main` | 100 | Content server | rate tertile 1 (low) | 100 | 3820 | 4724 | 4 | 0.08% [0.00%, 0.26%], unstable | 0.56% | 7.15% | 0.07% |
| `F1_main` | 100 | Content server | rate tertile 2 | 100 | 3280 | 13266 | 28 | 0.21% [0.04%, 0.46%], unstable | 0.55% | 20.09% | 0.49% |
| `F1_main` | 100 | Content server | rate tertile 3 (high) | 100 | 3200 | 48038 | 5661 | 11.78% [9.49%, 14.25%] | 0.54% | 72.75% | 99.44% |
| `F1_main` | 100 | Content server | sessions | 100 | 2057 | 19406 | 4557 | 23.48% [18.57%, 28.25%] | 0.54% | 29.39% | 80.05% |
| `F1_main` | 100 | Content server | no sessions | 100 | 8243 | 46622 | 1136 | 2.44% [1.49%, 3.55%] | 0.54% | 70.61% | 19.95% |

### `F1_off_mixed`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 100 | Passive observer | all | 100 | 10300 | 31708 | 2585 | 8.15% [5.91%, 11.17%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Passive observer | rate tertile 1 (low) | 100 | 4429 | 2798 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | rate tertile 2 | 100 | 2702 | 5710 | 2 | 0.04% [0.00%, 0.09%], unstable | 0.73% | 18.01% | 0.08% |
| `F1_off_mixed` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3169 | 23200 | 2583 | 11.13% [8.16%, 15.32%] | 0.67% | 73.17% | 99.92% |
| `F1_off_mixed` | 100 | Passive observer | sessions | 100 | 2057 | 8779 | 1828 | 20.82% [14.12%, 29.35%] | 0.69% | 27.69% | 70.72% |
| `F1_off_mixed` | 100 | Passive observer | no sessions | 100 | 8243 | 22929 | 757 | 3.30% [2.21%, 4.46%] | 0.69% | 72.31% | 29.28% |
| `F1_off_mixed` | 100 | Content server | all | 100 | 10300 | 63416 | 5340 | 8.42% [6.24%, 11.40%] | 0.71% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Content server | rate tertile 1 (low) | 100 | 4429 | 5596 | 2 | 0.04% [0.00%, 0.09%], unstable | 0.81% | 8.82% | 0.04% |
| `F1_off_mixed` | 100 | Content server | rate tertile 2 | 100 | 2702 | 11420 | 16 | 0.14% [0.03%, 0.28%], unstable | 0.75% | 18.01% | 0.30% |
| `F1_off_mixed` | 100 | Content server | rate tertile 3 (high) | 100 | 3169 | 46400 | 5322 | 11.47% [8.54%, 15.36%] | 0.69% | 73.17% | 99.66% |
| `F1_off_mixed` | 100 | Content server | sessions | 100 | 2057 | 17558 | 3729 | 21.24% [14.45%, 29.84%] | 0.71% | 27.69% | 69.83% |
| `F1_off_mixed` | 100 | Content server | no sessions | 100 | 8243 | 45858 | 1611 | 3.51% [2.42%, 4.67%] | 0.71% | 72.31% | 30.17% |

### `F1_w0_bridge`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_w0_bridge` | 100 | Passive observer | all | 100 | 10300 | 30549 | 371 | 1.21% [0.96%, 1.49%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3575 | 7494 | 6 | 0.08% [0.00%, 0.25%], unstable | 0.49% | 24.53% | 1.62% |
| `F1_w0_bridge` | 100 | Passive observer | rate tertile 2 | 100 | 3303 | 9615 | 47 | 0.49% [0.16%, 0.91%], unstable | 0.49% | 31.47% | 12.67% |
| `F1_w0_bridge` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3422 | 13440 | 318 | 2.37% [1.81%, 2.90%] | 0.49% | 43.99% | 85.71% |
| `F1_w0_bridge` | 100 | Content server | all | 100 | 10300 | 61098 | 1531 | 2.51% [2.31%, 2.71%] | 0.51% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Content server | rate tertile 1 (low) | 100 | 3575 | 14988 | 95 | 0.63% [0.43%, 0.85%] | 0.51% | 24.53% | 6.21% |
| `F1_w0_bridge` | 100 | Content server | rate tertile 2 | 100 | 3303 | 19230 | 355 | 1.85% [1.44%, 2.29%] | 0.51% | 31.47% | 23.19% |
| `F1_w0_bridge` | 100 | Content server | rate tertile 3 (high) | 100 | 3422 | 26880 | 1081 | 4.02% [3.65%, 4.40%] | 0.51% | 43.99% | 70.61% |

### `F1_off_w0`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_w0` | 100 | Passive observer | all | 100 | 10300 | 30491 | 774 | 2.54% [2.33%, 2.74%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Passive observer | rate tertile 1 (low) | 100 | 4238 | 8212 | 24 | 0.29% [0.13%, 0.49%], unstable | 0.55% | 26.93% | 3.10% |
| `F1_off_w0` | 100 | Passive observer | rate tertile 2 | 100 | 2808 | 8571 | 140 | 1.63% [1.23%, 2.06%] | 0.55% | 28.11% | 18.09% |
| `F1_off_w0` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3254 | 13708 | 610 | 4.45% [4.00%, 4.89%] | 0.55% | 44.96% | 78.81% |
| `F1_off_w0` | 100 | Content server | all | 100 | 10300 | 60982 | 1863 | 3.05% [2.88%, 3.25%] | 0.56% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Content server | rate tertile 1 (low) | 100 | 4238 | 16424 | 119 | 0.72% [0.55%, 0.92%] | 0.56% | 26.93% | 6.39% |
| `F1_off_w0` | 100 | Content server | rate tertile 2 | 100 | 2808 | 17142 | 390 | 2.28% [1.87%, 2.69%] | 0.56% | 28.11% | 20.93% |
| `F1_off_w0` | 100 | Content server | rate tertile 3 (high) | 100 | 3254 | 27416 | 1354 | 4.94% [4.55%, 5.33%] | 0.56% | 44.96% | 72.68% |

### `F1_ctl_no_holds`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 100 | Passive observer | all | 100 | 10300 | 32376 | 2421 | 7.48% [4.40%, 11.45%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3651 | 1878 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | rate tertile 2 | 100 | 3485 | 6837 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3164 | 23661 | 2421 | 10.23% [6.15%, 15.72%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | sessions | 100 | 2057 | 9160 | 1847 | 20.16% [10.61%, 31.77%] | 0.50% | 28.29% | 76.29% |
| `F1_ctl_no_holds` | 100 | Passive observer | no sessions | 100 | 8243 | 23216 | 574 | 2.47% [1.33%, 3.82%] | 0.50% | 71.71% | 23.71% |
| `F1_ctl_no_holds` | 100 | Content server | all | 100 | 10300 | 64752 | 23393 | 36.13% [34.06%, 38.92%] | 32.46% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Content server | rate tertile 1 (low) | 100 | 3651 | 3756 | 1523 | 40.55% [37.37%, 43.57%] | 39.36% | 5.80% | 6.51% |
| `F1_ctl_no_holds` | 100 | Content server | rate tertile 2 | 100 | 3485 | 13674 | 4937 | 36.11% [33.77%, 38.50%] | 35.78% | 21.12% | 21.10% |
| `F1_ctl_no_holds` | 100 | Content server | rate tertile 3 (high) | 100 | 3164 | 47322 | 16933 | 35.78% [33.31%, 39.32%] | 30.95% | 73.08% | 72.38% |
| `F1_ctl_no_holds` | 100 | Content server | sessions | 100 | 2057 | 18320 | 7694 | 42.00% [36.84%, 49.56%] | 32.58% | 28.29% | 32.89% |
| `F1_ctl_no_holds` | 100 | Content server | no sessions | 100 | 8243 | 46432 | 15699 | 33.81% [32.23%, 35.62%] | 32.41% | 71.71% | 67.11% |

### `F1_ctl_first_relay_cred`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 100 | Passive observer | all | 100 | 10300 | 31197 | 1580 | 5.06% [3.85%, 6.42%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3772 | 2334 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | rate tertile 2 | 100 | 3306 | 6378 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3222 | 22485 | 1580 | 7.03% [5.29%, 8.91%] | 0.49% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | sessions | 100 | 2057 | 8413 | 976 | 11.60% [7.76%, 15.53%] | 0.49% | 26.97% | 61.77% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | no sessions | 100 | 8243 | 22784 | 604 | 2.65% [1.49%, 4.00%] | 0.49% | 73.03% | 38.23% |
| `F1_ctl_first_relay_cred` | 100 | Content server | all | 100 | 10300 | 62394 | 4576 | 7.33% [6.08%, 8.74%] | 0.66% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Content server | rate tertile 1 (low) | 100 | 3772 | 4668 | 11 | 0.24% [0.04%, 0.51%], unstable | 0.70% | 7.48% | 0.24% |
| `F1_ctl_first_relay_cred` | 100 | Content server | rate tertile 2 | 100 | 3306 | 12756 | 43 | 0.34% [0.13%, 0.59%], unstable | 0.68% | 20.44% | 0.94% |
| `F1_ctl_first_relay_cred` | 100 | Content server | rate tertile 3 (high) | 100 | 3222 | 44970 | 4522 | 10.06% [8.25%, 11.96%] | 0.65% | 72.07% | 98.82% |
| `F1_ctl_first_relay_cred` | 100 | Content server | sessions | 100 | 2057 | 16826 | 2867 | 17.04% [13.00%, 21.10%] | 0.65% | 26.97% | 62.65% |
| `F1_ctl_first_relay_cred` | 100 | Content server | no sessions | 100 | 8243 | 45568 | 1709 | 3.75% [2.66%, 5.01%] | 0.66% | 73.03% | 37.35% |

### `F1_ctl_first_relay_content`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_content` | 100 | Passive observer | all | 10 | 1030 | 3695 | 159 | 4.30% [1.75%, 7.83%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | rate tertile 1 (low) | 10 | 345 | 270 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | rate tertile 2 | 10 | 347 | 788 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | rate tertile 3 (high) | 10 | 338 | 2637 | 159 | 6.03% [2.46%, 11.37%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | sessions | 10 | 209 | 1010 | 95 | 9.41% [1.28%, 22.67%] | 0.49% | 27.33% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | no sessions | 10 | 821 | 2685 | 64 | 2.38% [0.00%, 4.93%] | 0.49% | 72.67% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | Content server | all | 10 | 1030 | 7390 | 356 | 4.82% [2.10%, 8.19%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | rate tertile 1 (low) | 10 | 345 | 540 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | rate tertile 2 | 10 | 347 | 1576 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | rate tertile 3 (high) | 10 | 338 | 5274 | 356 | 6.75% [3.02%, 11.86%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | sessions | 10 | 209 | 2020 | 215 | 10.64% [2.69%, 23.22%] | 0.49% | 27.33% | 60.39% |
| `F1_ctl_first_relay_content` | 100 | Content server | no sessions | 10 | 821 | 5370 | 141 | 2.63% [0.56%, 5.08%] | 0.49% | 72.67% | 39.61% |

### `F1_ctl_first_relay_f`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_f` | 100 | Passive observer | all | 10 | 1030 | 3695 | 164 | 4.44% [1.94%, 7.92%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | rate tertile 1 (low) | 10 | 345 | 270 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | rate tertile 2 | 10 | 347 | 788 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | rate tertile 3 (high) | 10 | 338 | 2637 | 164 | 6.22% [2.67%, 11.66%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | sessions | 10 | 209 | 1010 | 97 | 9.60% [1.56%, 22.18%] | 0.49% | 27.33% | 59.15% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | no sessions | 10 | 821 | 2685 | 67 | 2.50% [0.35%, 5.22%] | 0.49% | 72.67% | 40.85% |
| `F1_ctl_first_relay_f` | 100 | Content server | all | 10 | 1030 | 7390 | 431 | 5.83% [3.30%, 8.97%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | rate tertile 1 (low) | 10 | 345 | 540 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | rate tertile 2 | 10 | 347 | 1576 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | rate tertile 3 (high) | 10 | 338 | 5274 | 431 | 8.17% [4.58%, 13.06%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | sessions | 10 | 209 | 2020 | 293 | 14.50% [6.86%, 24.50%] | 0.49% | 27.33% | 67.98% |
| `F1_ctl_first_relay_f` | 100 | Content server | no sessions | 10 | 821 | 5370 | 138 | 2.57% [0.73%, 4.89%] | 0.49% | 72.67% | 32.02% |

### `F1_main`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 300 | Passive observer | all | 100 | 30800 | 100041 | 3131 | 3.13% [2.47%, 3.84%] | 0.24% | 100.00% | 100.00% |
| `F1_main` | 300 | Passive observer | rate tertile 1 (low) | 100 | 10515 | 6554 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | Passive observer | rate tertile 2 | 100 | 10028 | 20169 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | Passive observer | rate tertile 3 (high) | 100 | 10257 | 73318 | 3131 | 4.27% [3.38%, 5.24%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | Passive observer | sessions | 100 | 6195 | 25736 | 2367 | 9.20% [6.73%, 11.65%] | 0.24% | 25.73% | 75.60% |
| `F1_main` | 300 | Passive observer | no sessions | 100 | 24605 | 74305 | 764 | 1.03% [0.61%, 1.49%] | 0.24% | 74.27% | 24.40% |
| `F1_main` | 300 | Content server | all | 100 | 30800 | 200082 | 8453 | 4.22% [3.60%, 4.92%] | 0.27% | 100.00% | 100.00% |
| `F1_main` | 300 | Content server | rate tertile 1 (low) | 100 | 10515 | 13108 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 6.55% | 0.00% |
| `F1_main` | 300 | Content server | rate tertile 2 | 100 | 10028 | 40338 | 41 | 0.10% [0.04%, 0.18%], unstable | 0.27% | 20.16% | 0.49% |
| `F1_main` | 300 | Content server | rate tertile 3 (high) | 100 | 10257 | 146636 | 8412 | 5.74% [4.89%, 6.70%] | 0.27% | 73.29% | 99.51% |
| `F1_main` | 300 | Content server | sessions | 100 | 6195 | 51472 | 6630 | 12.88% [10.65%, 15.16%] | 0.27% | 25.73% | 78.43% |
| `F1_main` | 300 | Content server | no sessions | 100 | 24605 | 148610 | 1823 | 1.23% [0.89%, 1.62%] | 0.27% | 74.27% | 21.57% |

### `F1_off_mixed`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 300 | Passive observer | all | 100 | 30800 | 100215 | 5359 | 5.35% [4.43%, 6.58%] | 0.33% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Passive observer | rate tertile 1 (low) | 100 | 12433 | 7955 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | rate tertile 2 | 100 | 9205 | 21115 | 8 | 0.04% [0.00%, 0.08%], unstable | 0.35% | 21.07% | 0.15% |
| `F1_off_mixed` | 300 | Passive observer | rate tertile 3 (high) | 100 | 9162 | 71145 | 5351 | 7.52% [6.21%, 9.27%] | 0.33% | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | Passive observer | sessions | 100 | 6195 | 26733 | 4380 | 16.38% [13.23%, 20.46%] | 0.34% | 26.68% | 81.73% |
| `F1_off_mixed` | 300 | Passive observer | no sessions | 100 | 24605 | 73482 | 979 | 1.33% [0.95%, 1.77%] | 0.33% | 73.32% | 18.27% |
| `F1_off_mixed` | 300 | Content server | all | 100 | 30800 | 200430 | 11104 | 5.54% [4.63%, 6.71%] | 0.35% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Content server | rate tertile 1 (low) | 100 | 12433 | 15910 | 7 | 0.04% [0.00%, 0.12%], unstable | 0.39% | 7.94% | 0.06% |
| `F1_off_mixed` | 300 | Content server | rate tertile 2 | 100 | 9205 | 42230 | 31 | 0.07% [0.03%, 0.13%], unstable | 0.36% | 21.07% | 0.28% |
| `F1_off_mixed` | 300 | Content server | rate tertile 3 (high) | 100 | 9162 | 142290 | 11066 | 7.78% [6.54%, 9.60%] | 0.34% | 70.99% | 99.66% |
| `F1_off_mixed` | 300 | Content server | sessions | 100 | 6195 | 53466 | 8943 | 16.73% [13.49%, 20.52%] | 0.35% | 26.68% | 80.54% |
| `F1_off_mixed` | 300 | Content server | no sessions | 100 | 24605 | 146964 | 2161 | 1.47% [1.12%, 1.89%] | 0.35% | 73.32% | 19.46% |

### `F1_w0_bridge`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_w0_bridge` | 300 | Passive observer | all | 100 | 30800 | 92641 | 640 | 0.69% [0.60%, 0.77%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Passive observer | rate tertile 1 (low) | 100 | 10277 | 21899 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 23.64% | 0.00% |
| `F1_w0_bridge` | 300 | Passive observer | rate tertile 2 | 100 | 12839 | 39484 | 99 | 0.25% [0.12%, 0.39%] | 0.24% | 42.62% | 15.47% |
| `F1_w0_bridge` | 300 | Passive observer | rate tertile 3 (high) | 100 | 7684 | 31258 | 541 | 1.73% [1.47%, 2.01%] | 0.24% | 33.74% | 84.53% |
| `F1_w0_bridge` | 300 | Content server | all | 100 | 30800 | 185282 | 2447 | 1.32% [1.25%, 1.39%] | 0.26% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Content server | rate tertile 1 (low) | 100 | 10277 | 43798 | 161 | 0.37% [0.27%, 0.47%] | 0.26% | 23.64% | 6.58% |
| `F1_w0_bridge` | 300 | Content server | rate tertile 2 | 100 | 12839 | 78968 | 724 | 0.92% [0.81%, 1.03%] | 0.26% | 42.62% | 29.59% |
| `F1_w0_bridge` | 300 | Content server | rate tertile 3 (high) | 100 | 7684 | 62516 | 1562 | 2.50% [2.30%, 2.71%] | 0.26% | 33.74% | 63.83% |

### `F1_off_w0`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_w0` | 300 | Passive observer | all | 100 | 30800 | 92384 | 1232 | 1.33% [1.27%, 1.40%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Passive observer | rate tertile 1 (low) | 100 | 12211 | 23713 | 31 | 0.13% [0.07%, 0.21%], unstable | 0.27% | 25.67% | 2.52% |
| `F1_off_w0` | 300 | Passive observer | rate tertile 2 | 100 | 8658 | 26368 | 153 | 0.58% [0.46%, 0.72%] | 0.27% | 28.54% | 12.42% |
| `F1_off_w0` | 300 | Passive observer | rate tertile 3 (high) | 100 | 9931 | 42303 | 1048 | 2.48% [2.32%, 2.64%] | 0.27% | 45.79% | 85.06% |
| `F1_off_w0` | 300 | Content server | all | 100 | 30800 | 184768 | 2919 | 1.58% [1.51%, 1.65%] | 0.28% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Content server | rate tertile 1 (low) | 100 | 12211 | 47426 | 115 | 0.24% [0.17%, 0.32%] | 0.28% | 25.67% | 3.94% |
| `F1_off_w0` | 300 | Content server | rate tertile 2 | 100 | 8658 | 52736 | 460 | 0.87% [0.74%, 1.01%] | 0.28% | 28.54% | 15.76% |
| `F1_off_w0` | 300 | Content server | rate tertile 3 (high) | 100 | 9931 | 84606 | 2344 | 2.77% [2.60%, 2.93%] | 0.28% | 45.79% | 80.30% |

### `F1_ctl_no_holds`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 300 | Passive observer | all | 100 | 30800 | 100579 | 3543 | 3.52% [2.93%, 4.19%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | rate tertile 1 (low) | 100 | 12477 | 8599 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | rate tertile 2 | 100 | 8191 | 17781 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | rate tertile 3 (high) | 100 | 10132 | 74199 | 3543 | 4.77% [3.94%, 5.60%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | sessions | 100 | 6195 | 26761 | 2909 | 10.87% [8.53%, 13.12%] | 0.25% | 26.61% | 82.11% |
| `F1_ctl_no_holds` | 300 | Passive observer | no sessions | 100 | 24605 | 73818 | 634 | 0.86% [0.46%, 1.30%] | 0.25% | 73.39% | 17.89% |
| `F1_ctl_no_holds` | 300 | Content server | all | 100 | 30800 | 201158 | 39542 | 19.66% [18.85%, 20.56%] | 16.88% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Content server | rate tertile 1 (low) | 100 | 12477 | 17198 | 3505 | 20.38% [18.62%, 22.13%] | 20.79% | 8.55% | 8.86% |
| `F1_ctl_no_holds` | 300 | Content server | rate tertile 2 | 100 | 8191 | 35562 | 6587 | 18.52% [17.14%, 19.96%] | 18.61% | 17.68% | 16.66% |
| `F1_ctl_no_holds` | 300 | Content server | rate tertile 3 (high) | 100 | 10132 | 148398 | 29450 | 19.85% [19.14%, 20.65%] | 16.01% | 73.77% | 74.48% |
| `F1_ctl_no_holds` | 300 | Content server | sessions | 100 | 6195 | 53522 | 12719 | 23.76% [22.50%, 25.13%] | 16.89% | 26.61% | 32.17% |
| `F1_ctl_no_holds` | 300 | Content server | no sessions | 100 | 24605 | 147636 | 26823 | 18.17% [17.25%, 19.19%] | 16.88% | 73.39% | 67.83% |

### `F1_ctl_first_relay_cred`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 300 | Passive observer | all | 100 | 30800 | 99306 | 3909 | 3.94% [3.25%, 4.67%] | 0.24% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | rate tertile 1 (low) | 100 | 10577 | 6613 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | rate tertile 2 | 100 | 10423 | 21443 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | rate tertile 3 (high) | 100 | 9800 | 71250 | 3909 | 5.49% [4.54%, 6.58%] | 0.24% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | sessions | 100 | 6195 | 26247 | 3030 | 11.54% [9.16%, 14.18%] | 0.24% | 26.43% | 77.51% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | no sessions | 100 | 24605 | 73059 | 879 | 1.20% [0.81%, 1.62%] | 0.24% | 73.57% | 22.49% |
| `F1_ctl_first_relay_cred` | 300 | Content server | all | 100 | 30800 | 198612 | 10053 | 5.06% [4.37%, 5.81%] | 0.33% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Content server | rate tertile 1 (low) | 100 | 10577 | 13226 | 2 | 0.02% [0.00%, 0.04%], unstable | 0.35% | 6.66% | 0.02% |
| `F1_ctl_first_relay_cred` | 300 | Content server | rate tertile 2 | 100 | 10423 | 42886 | 67 | 0.16% [0.07%, 0.26%] | 0.33% | 21.59% | 0.67% |
| `F1_ctl_first_relay_cred` | 300 | Content server | rate tertile 3 (high) | 100 | 9800 | 142500 | 9984 | 7.01% [6.08%, 8.08%] | 0.32% | 71.75% | 99.31% |
| `F1_ctl_first_relay_cred` | 300 | Content server | sessions | 100 | 6195 | 52494 | 7996 | 15.23% [12.70%, 17.79%] | 0.33% | 26.43% | 79.54% |
| `F1_ctl_first_relay_cred` | 300 | Content server | no sessions | 100 | 24605 | 146118 | 2057 | 1.41% [1.08%, 1.77%] | 0.33% | 73.57% | 20.46% |

## High tertile: its share of records and of right decisions

| Cell | R | Vantage | Rate, high tertile | Rate, whole cell | Share of records | Share of right |
|---|---|---|---|---|---|---|
| `F1_main` | 100 | Passive observer | 9.90% [7.55%, 12.37%] | 7.23% [5.42%, 9.10%] | 72.75% | 99.66% |
| `F1_main` | 100 | Content server | 11.78% [9.49%, 14.25%] | 8.62% [6.97%, 10.29%] | 72.75% | 99.44% |
| `F1_off_mixed` | 100 | Passive observer | 11.13% [8.16%, 15.32%] | 8.15% [5.91%, 11.17%] | 73.17% | 99.92% |
| `F1_off_mixed` | 100 | Content server | 11.47% [8.54%, 15.36%] | 8.42% [6.24%, 11.40%] | 73.17% | 99.66% |
| `F1_w0_bridge` | 100 | Passive observer | 2.37% [1.81%, 2.90%] | 1.21% [0.96%, 1.49%] | 43.99% | 85.71% |
| `F1_w0_bridge` | 100 | Content server | 4.02% [3.65%, 4.40%] | 2.51% [2.31%, 2.71%] | 43.99% | 70.61% |
| `F1_off_w0` | 100 | Passive observer | 4.45% [4.00%, 4.89%] | 2.54% [2.33%, 2.74%] | 44.96% | 78.81% |
| `F1_off_w0` | 100 | Content server | 4.94% [4.55%, 5.33%] | 3.05% [2.88%, 3.25%] | 44.96% | 72.68% |
| `F1_ctl_no_holds` | 100 | Passive observer | 10.23% [6.15%, 15.72%] | 7.48% [4.40%, 11.45%] | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | Content server | 35.78% [33.31%, 39.32%] | 36.13% [34.06%, 38.92%] | 73.08% | 72.38% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | 7.03% [5.29%, 8.91%] | 5.06% [3.85%, 6.42%] | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Content server | 10.06% [8.25%, 11.96%] | 7.33% [6.08%, 8.74%] | 72.07% | 98.82% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | 6.03% [2.46%, 11.37%] | 4.30% [1.75%, 7.83%] | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | 6.75% [3.02%, 11.86%] | 4.82% [2.10%, 8.19%] | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | 6.22% [2.67%, 11.66%] | 4.44% [1.94%, 7.92%] | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | 8.17% [4.58%, 13.06%] | 5.83% [3.30%, 8.97%] | 71.37% | 100.00% |
| `F1_main` | 300 | Passive observer | 4.27% [3.38%, 5.24%] | 3.13% [2.47%, 3.84%] | 73.29% | 100.00% |
| `F1_main` | 300 | Content server | 5.74% [4.89%, 6.70%] | 4.22% [3.60%, 4.92%] | 73.29% | 99.51% |
| `F1_off_mixed` | 300 | Passive observer | 7.52% [6.21%, 9.27%] | 5.35% [4.43%, 6.58%] | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | Content server | 7.78% [6.54%, 9.60%] | 5.54% [4.63%, 6.71%] | 70.99% | 99.66% |
| `F1_w0_bridge` | 300 | Passive observer | 1.73% [1.47%, 2.01%] | 0.69% [0.60%, 0.77%] | 33.74% | 84.53% |
| `F1_w0_bridge` | 300 | Content server | 2.50% [2.30%, 2.71%] | 1.32% [1.25%, 1.39%] | 33.74% | 63.83% |
| `F1_off_w0` | 300 | Passive observer | 2.48% [2.32%, 2.64%] | 1.33% [1.27%, 1.40%] | 45.79% | 85.06% |
| `F1_off_w0` | 300 | Content server | 2.77% [2.60%, 2.93%] | 1.58% [1.51%, 1.65%] | 45.79% | 80.30% |
| `F1_ctl_no_holds` | 300 | Passive observer | 4.77% [3.94%, 5.60%] | 3.52% [2.93%, 4.19%] | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | Content server | 19.85% [19.14%, 20.65%] | 19.66% [18.85%, 20.56%] | 73.77% | 74.48% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | 5.49% [4.54%, 6.58%] | 3.94% [3.25%, 4.67%] | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Content server | 7.01% [6.08%, 8.08%] | 5.06% [4.37%, 5.81%] | 71.75% | 99.31% |

## Tertile by sessions

### `F1_main`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | Passive observer | tertile 1 (low), sessions | 95 | 615 | 385 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.17% | 0.00% |
| `F1_main` | 100 | Passive observer | tertile 1 (low), no sessions | 100 | 3205 | 1977 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.99% | 0.00% |
| `F1_main` | 100 | Passive observer | tertile 2, sessions | 100 | 603 | 1195 | 8 | 0.67% [0.00%, 2.11%], unstable | 0.49% | 3.62% | 0.34% |
| `F1_main` | 100 | Passive observer | tertile 2, no sessions | 100 | 2677 | 5438 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 16.47% | 0.00% |
| `F1_main` | 100 | Passive observer | tertile 3 (high), sessions | 100 | 839 | 8123 | 1909 | 23.50% [17.20%, 29.72%] | 0.49% | 24.60% | 79.97% |
| `F1_main` | 100 | Passive observer | tertile 3 (high), no sessions | 100 | 2361 | 15896 | 470 | 2.96% [1.44%, 4.71%] | 0.49% | 48.15% | 19.69% |
| `F1_main` | 100 | Content server | tertile 1 (low), sessions | 95 | 615 | 770 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.56% | 1.17% | 0.00% |
| `F1_main` | 100 | Content server | tertile 1 (low), no sessions | 100 | 3205 | 3954 | 4 | 0.10% [0.00%, 0.31%], unstable | 0.56% | 5.99% | 0.07% |
| `F1_main` | 100 | Content server | tertile 2, sessions | 100 | 603 | 2390 | 18 | 0.75% [0.00%, 2.10%], unstable | 0.55% | 3.62% | 0.32% |
| `F1_main` | 100 | Content server | tertile 2, no sessions | 100 | 2677 | 10876 | 10 | 0.09% [0.03%, 0.18%], unstable | 0.55% | 16.47% | 0.18% |
| `F1_main` | 100 | Content server | tertile 3 (high), sessions | 100 | 839 | 16246 | 4539 | 27.94% [22.59%, 33.59%] | 0.54% | 24.60% | 79.73% |
| `F1_main` | 100 | Content server | tertile 3 (high), no sessions | 100 | 2361 | 31792 | 1122 | 3.53% [2.14%, 5.07%] | 0.54% | 48.15% | 19.71% |

### `F1_off_mixed`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 100 | Passive observer | tertile 1 (low), sessions | 94 | 741 | 471 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 1.49% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | tertile 1 (low), no sessions | 100 | 3688 | 2327 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 7.34% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | tertile 2, sessions | 100 | 550 | 1164 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.75% | 3.67% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | tertile 2, no sessions | 100 | 2152 | 4546 | 2 | 0.04% [0.00%, 0.11%], unstable | 0.73% | 14.34% | 0.08% |
| `F1_off_mixed` | 100 | Passive observer | tertile 3 (high), sessions | 99 | 766 | 7144 | 1828 | 25.59% [17.55%, 35.93%] | 0.67% | 22.53% | 70.72% |
| `F1_off_mixed` | 100 | Passive observer | tertile 3 (high), no sessions | 100 | 2403 | 16056 | 755 | 4.70% [3.13%, 6.44%] | 0.66% | 50.64% | 29.21% |
| `F1_off_mixed` | 100 | Content server | tertile 1 (low), sessions | 94 | 741 | 942 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.81% | 1.49% | 0.00% |
| `F1_off_mixed` | 100 | Content server | tertile 1 (low), no sessions | 100 | 3688 | 4654 | 2 | 0.04% [0.00%, 0.11%], unstable | 0.81% | 7.34% | 0.04% |
| `F1_off_mixed` | 100 | Content server | tertile 2, sessions | 100 | 550 | 2328 | 2 | 0.09% [0.00%, 0.22%], unstable | 0.77% | 3.67% | 0.04% |
| `F1_off_mixed` | 100 | Content server | tertile 2, no sessions | 100 | 2152 | 9092 | 14 | 0.15% [0.02%, 0.34%], unstable | 0.75% | 14.34% | 0.26% |
| `F1_off_mixed` | 100 | Content server | tertile 3 (high), sessions | 99 | 766 | 14288 | 3727 | 26.08% [17.99%, 35.81%] | 0.69% | 22.53% | 69.79% |
| `F1_off_mixed` | 100 | Content server | tertile 3 (high), no sessions | 100 | 2403 | 32112 | 1595 | 4.97% [3.52%, 6.71%] | 0.68% | 50.64% | 29.87% |

### `F1_ctl_no_holds`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 100 | Passive observer | tertile 1 (low), sessions | 84 | 579 | 283 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 0.87% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | tertile 1 (low), no sessions | 100 | 3072 | 1595 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 4.93% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | tertile 2, sessions | 99 | 652 | 1249 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 3.86% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | tertile 2, no sessions | 100 | 2833 | 5588 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 17.26% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | tertile 3 (high), sessions | 99 | 826 | 7628 | 1847 | 24.21% [12.95%, 36.85%] | 0.50% | 23.56% | 76.29% |
| `F1_ctl_no_holds` | 100 | Passive observer | tertile 3 (high), no sessions | 100 | 2338 | 16033 | 574 | 3.58% [1.89%, 5.48%] | 0.50% | 49.52% | 23.71% |
| `F1_ctl_no_holds` | 100 | Content server | tertile 1 (low), sessions | 84 | 579 | 566 | 239 | 42.23% [34.92%, 49.81%] | 40.40% | 0.87% | 1.02% |
| `F1_ctl_no_holds` | 100 | Content server | tertile 1 (low), no sessions | 100 | 3072 | 3190 | 1284 | 40.25% [37.37%, 43.13%] | 39.17% | 4.93% | 5.49% |
| `F1_ctl_no_holds` | 100 | Content server | tertile 2, sessions | 99 | 652 | 2498 | 930 | 37.23% [34.29%, 40.54%] | 36.34% | 3.86% | 3.98% |
| `F1_ctl_no_holds` | 100 | Content server | tertile 2, no sessions | 100 | 2833 | 11176 | 4007 | 35.85% [33.56%, 38.43%] | 35.65% | 17.26% | 17.13% |
| `F1_ctl_no_holds` | 100 | Content server | tertile 3 (high), sessions | 99 | 826 | 15256 | 6525 | 42.77% [36.65%, 50.82%] | 31.68% | 23.56% | 27.89% |
| `F1_ctl_no_holds` | 100 | Content server | tertile 3 (high), no sessions | 100 | 2338 | 32066 | 10408 | 32.46% [31.00%, 34.05%] | 30.61% | 49.52% | 44.49% |

### `F1_ctl_first_relay_cred`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 100 | Passive observer | tertile 1 (low), sessions | 89 | 619 | 371 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.19% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | tertile 1 (low), no sessions | 100 | 3153 | 1963 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.29% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | tertile 2, sessions | 99 | 584 | 1161 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.72% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | tertile 2, no sessions | 100 | 2722 | 5217 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 16.72% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | tertile 3 (high), sessions | 100 | 854 | 6881 | 976 | 14.18% [9.43%, 18.82%] | 0.49% | 22.06% | 61.77% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | tertile 3 (high), no sessions | 100 | 2368 | 15604 | 604 | 3.87% [2.16%, 5.93%] | 0.49% | 50.02% | 38.23% |
| `F1_ctl_first_relay_cred` | 100 | Content server | tertile 1 (low), sessions | 89 | 619 | 742 | 3 | 0.40% [0.00%, 0.94%], unstable | 0.70% | 1.19% | 0.07% |
| `F1_ctl_first_relay_cred` | 100 | Content server | tertile 1 (low), no sessions | 100 | 3153 | 3926 | 8 | 0.20% [0.00%, 0.49%], unstable | 0.70% | 6.29% | 0.17% |
| `F1_ctl_first_relay_cred` | 100 | Content server | tertile 2, sessions | 99 | 584 | 2322 | 10 | 0.43% [0.00%, 0.99%], unstable | 0.68% | 3.72% | 0.22% |
| `F1_ctl_first_relay_cred` | 100 | Content server | tertile 2, no sessions | 100 | 2722 | 10434 | 33 | 0.32% [0.11%, 0.56%], unstable | 0.68% | 16.72% | 0.72% |
| `F1_ctl_first_relay_cred` | 100 | Content server | tertile 3 (high), sessions | 100 | 854 | 13762 | 2854 | 20.74% [16.01%, 25.34%] | 0.65% | 22.06% | 62.37% |
| `F1_ctl_first_relay_cred` | 100 | Content server | tertile 3 (high), no sessions | 100 | 2368 | 31208 | 1668 | 5.34% [3.77%, 7.16%] | 0.65% | 50.02% | 36.45% |

### `F1_ctl_first_relay_content`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_content` | 100 | Passive observer | tertile 1 (low), sessions | 10 | 52 | 37 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.00% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | tertile 1 (low), no sessions | 10 | 293 | 233 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | tertile 2, sessions | 10 | 59 | 142 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.84% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | tertile 2, no sessions | 10 | 288 | 646 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.48% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | tertile 3 (high), sessions | 10 | 98 | 831 | 95 | 11.43% [1.76%, 25.80%] | 0.49% | 22.49% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | tertile 3 (high), no sessions | 10 | 240 | 1806 | 64 | 3.54% [0.00%, 7.10%] | 0.49% | 48.88% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | Content server | tertile 1 (low), sessions | 10 | 52 | 74 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.00% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | tertile 1 (low), no sessions | 10 | 293 | 466 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | tertile 2, sessions | 10 | 59 | 284 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.84% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | tertile 2, no sessions | 10 | 288 | 1292 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.48% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | tertile 3 (high), sessions | 10 | 98 | 1662 | 215 | 12.94% [2.69%, 27.75%] | 0.49% | 22.49% | 60.39% |
| `F1_ctl_first_relay_content` | 100 | Content server | tertile 3 (high), no sessions | 10 | 240 | 3612 | 141 | 3.90% [0.92%, 7.49%] | 0.49% | 48.88% | 39.61% |

### `F1_ctl_first_relay_f`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_f` | 100 | Passive observer | tertile 1 (low), sessions | 10 | 52 | 37 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.00% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | tertile 1 (low), no sessions | 10 | 293 | 233 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | tertile 2, sessions | 10 | 59 | 142 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.84% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | tertile 2, no sessions | 10 | 288 | 646 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.48% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | tertile 3 (high), sessions | 10 | 98 | 831 | 97 | 11.67% [2.32%, 27.59%] | 0.49% | 22.49% | 59.15% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | tertile 3 (high), no sessions | 10 | 240 | 1806 | 67 | 3.71% [0.53%, 7.59%] | 0.49% | 48.88% | 40.85% |
| `F1_ctl_first_relay_f` | 100 | Content server | tertile 1 (low), sessions | 10 | 52 | 74 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.00% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | tertile 1 (low), no sessions | 10 | 293 | 466 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | tertile 2, sessions | 10 | 59 | 284 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.84% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | tertile 2, no sessions | 10 | 288 | 1292 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.48% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | tertile 3 (high), sessions | 10 | 98 | 1662 | 293 | 17.63% [8.63%, 30.51%] | 0.49% | 22.49% | 67.98% |
| `F1_ctl_first_relay_f` | 100 | Content server | tertile 3 (high), no sessions | 10 | 240 | 3612 | 138 | 3.82% [1.07%, 7.21%] | 0.49% | 48.88% | 32.02% |

### `F1_main`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 300 | Passive observer | tertile 1 (low), sessions | 100 | 1755 | 1079 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 1.08% | 0.00% |
| `F1_main` | 300 | Passive observer | tertile 1 (low), no sessions | 100 | 8760 | 5475 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 5.47% | 0.00% |
| `F1_main` | 300 | Passive observer | tertile 2, sessions | 100 | 1922 | 3902 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 3.90% | 0.00% |
| `F1_main` | 300 | Passive observer | tertile 2, no sessions | 100 | 8106 | 16267 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 16.26% | 0.00% |
| `F1_main` | 300 | Passive observer | tertile 3 (high), sessions | 100 | 2518 | 20755 | 2367 | 11.40% [8.37%, 14.37%] | 0.24% | 20.75% | 75.60% |
| `F1_main` | 300 | Passive observer | tertile 3 (high), no sessions | 100 | 7739 | 52563 | 764 | 1.45% [0.84%, 2.12%] | 0.24% | 52.54% | 24.40% |
| `F1_main` | 300 | Content server | tertile 1 (low), sessions | 100 | 1755 | 2158 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 1.08% | 0.00% |
| `F1_main` | 300 | Content server | tertile 1 (low), no sessions | 100 | 8760 | 10950 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 5.47% | 0.00% |
| `F1_main` | 300 | Content server | tertile 2, sessions | 100 | 1922 | 7804 | 31 | 0.40% [0.09%, 0.80%], unstable | 0.27% | 3.90% | 0.37% |
| `F1_main` | 300 | Content server | tertile 2, no sessions | 100 | 8106 | 32534 | 10 | 0.03% [0.01%, 0.06%], unstable | 0.27% | 16.26% | 0.12% |
| `F1_main` | 300 | Content server | tertile 3 (high), sessions | 100 | 2518 | 41510 | 6599 | 15.90% [13.19%, 18.71%] | 0.27% | 20.75% | 78.07% |
| `F1_main` | 300 | Content server | tertile 3 (high), no sessions | 100 | 7739 | 105126 | 1813 | 1.72% [1.24%, 2.30%] | 0.27% | 52.54% | 21.45% |

### `F1_off_mixed`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 300 | Passive observer | tertile 1 (low), sessions | 100 | 2190 | 1430 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 1.43% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | tertile 1 (low), no sessions | 100 | 10243 | 6525 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 6.51% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | tertile 2, sessions | 100 | 1729 | 3993 | 5 | 0.13% [0.00%, 0.30%], unstable | 0.35% | 3.98% | 0.09% |
| `F1_off_mixed` | 300 | Passive observer | tertile 2, no sessions | 100 | 7476 | 17122 | 3 | 0.02% [0.00%, 0.05%], unstable | 0.35% | 17.09% | 0.06% |
| `F1_off_mixed` | 300 | Passive observer | tertile 3 (high), sessions | 100 | 2276 | 21310 | 4375 | 20.53% [16.64%, 25.30%] | 0.33% | 21.26% | 81.64% |
| `F1_off_mixed` | 300 | Passive observer | tertile 3 (high), no sessions | 100 | 6886 | 49835 | 976 | 1.96% [1.42%, 2.61%] | 0.32% | 49.73% | 18.21% |
| `F1_off_mixed` | 300 | Content server | tertile 1 (low), sessions | 100 | 2190 | 2860 | 1 | 0.03% [0.00%, 0.10%], unstable | 0.39% | 1.43% | 0.01% |
| `F1_off_mixed` | 300 | Content server | tertile 1 (low), no sessions | 100 | 10243 | 13050 | 6 | 0.05% [0.00%, 0.12%], unstable | 0.39% | 6.51% | 0.05% |
| `F1_off_mixed` | 300 | Content server | tertile 2, sessions | 100 | 1729 | 7986 | 22 | 0.28% [0.07%, 0.52%], unstable | 0.37% | 3.98% | 0.20% |
| `F1_off_mixed` | 300 | Content server | tertile 2, no sessions | 100 | 7476 | 34244 | 9 | 0.03% [0.01%, 0.05%], unstable | 0.36% | 17.09% | 0.08% |
| `F1_off_mixed` | 300 | Content server | tertile 3 (high), sessions | 100 | 2276 | 42620 | 8920 | 20.93% [17.01%, 25.65%] | 0.34% | 21.26% | 80.33% |
| `F1_off_mixed` | 300 | Content server | tertile 3 (high), no sessions | 100 | 6886 | 99670 | 2146 | 2.15% [1.61%, 2.79%] | 0.33% | 49.73% | 19.33% |

### `F1_ctl_no_holds`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 300 | Passive observer | tertile 1 (low), sessions | 100 | 2181 | 1492 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 1.48% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | tertile 1 (low), no sessions | 100 | 10296 | 7107 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 7.07% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | tertile 2, sessions | 100 | 1551 | 3309 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 3.29% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | tertile 2, no sessions | 100 | 6640 | 14472 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 14.39% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | tertile 3 (high), sessions | 100 | 2463 | 21960 | 2909 | 13.25% [10.44%, 16.17%] | 0.25% | 21.83% | 82.11% |
| `F1_ctl_no_holds` | 300 | Passive observer | tertile 3 (high), no sessions | 100 | 7669 | 52239 | 634 | 1.21% [0.65%, 1.87%] | 0.25% | 51.94% | 17.89% |
| `F1_ctl_no_holds` | 300 | Content server | tertile 1 (low), sessions | 100 | 2181 | 2984 | 632 | 21.18% [18.28%, 23.74%] | 21.69% | 1.48% | 1.60% |
| `F1_ctl_no_holds` | 300 | Content server | tertile 1 (low), no sessions | 100 | 10296 | 14214 | 2873 | 20.21% [18.51%, 21.91%] | 20.60% | 7.07% | 7.27% |
| `F1_ctl_no_holds` | 300 | Content server | tertile 2, sessions | 100 | 1551 | 6618 | 1299 | 19.63% [17.81%, 21.55%] | 18.84% | 3.29% | 3.29% |
| `F1_ctl_no_holds` | 300 | Content server | tertile 2, no sessions | 100 | 6640 | 28944 | 5288 | 18.27% [16.83%, 19.79%] | 18.56% | 14.39% | 13.37% |
| `F1_ctl_no_holds` | 300 | Content server | tertile 3 (high), sessions | 100 | 2463 | 43920 | 10788 | 24.56% [23.20%, 26.12%] | 16.27% | 21.83% | 27.28% |
| `F1_ctl_no_holds` | 300 | Content server | tertile 3 (high), no sessions | 100 | 7669 | 104478 | 18662 | 17.86% [17.05%, 18.76%] | 15.91% | 51.94% | 47.20% |

### `F1_ctl_first_relay_cred`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 300 | Passive observer | tertile 1 (low), sessions | 98 | 1750 | 1132 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 1.14% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | tertile 1 (low), no sessions | 100 | 8827 | 5481 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 5.52% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | tertile 2, sessions | 100 | 1958 | 3973 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 4.00% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | tertile 2, no sessions | 100 | 8465 | 17470 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 17.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | tertile 3 (high), sessions | 100 | 2487 | 21142 | 3030 | 14.33% [11.21%, 17.46%] | 0.24% | 21.29% | 77.51% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | tertile 3 (high), no sessions | 100 | 7313 | 50108 | 879 | 1.75% [1.17%, 2.36%] | 0.24% | 50.46% | 22.49% |
| `F1_ctl_first_relay_cred` | 300 | Content server | tertile 1 (low), sessions | 98 | 1750 | 2264 | 1 | 0.04% [0.00%, 0.15%], unstable | 0.35% | 1.14% | 0.01% |
| `F1_ctl_first_relay_cred` | 300 | Content server | tertile 1 (low), no sessions | 100 | 8827 | 10962 | 1 | 0.01% [0.00%, 0.03%], unstable | 0.35% | 5.52% | 0.01% |
| `F1_ctl_first_relay_cred` | 300 | Content server | tertile 2, sessions | 100 | 1958 | 7946 | 41 | 0.52% [0.18%, 0.93%], unstable | 0.34% | 4.00% | 0.41% |
| `F1_ctl_first_relay_cred` | 300 | Content server | tertile 2, no sessions | 100 | 8465 | 34940 | 26 | 0.07% [0.04%, 0.12%], unstable | 0.33% | 17.59% | 0.26% |
| `F1_ctl_first_relay_cred` | 300 | Content server | tertile 3 (high), sessions | 100 | 2487 | 42284 | 7954 | 18.81% [15.98%, 21.71%] | 0.32% | 21.29% | 79.12% |
| `F1_ctl_first_relay_cred` | 300 | Content server | tertile 3 (high), no sessions | 100 | 7313 | 100216 | 2030 | 2.03% [1.54%, 2.57%] | 0.32% | 50.46% | 20.19% |

## Realized-rate deciles, top 5% and top 1%

### `F1_main`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | Passive observer | decile 1 | 65 | 1035 | 136 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 0.41% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 2 | 99 | 1471 | 859 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 2.60% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 3 | 99 | 650 | 603 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.83% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 4 | 100 | 1230 | 1531 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 4.64% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 5 | 100 | 1006 | 1715 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.19% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 6 | 100 | 810 | 1733 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.25% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 7 | 100 | 1147 | 3194 | 8 | 0.25% [0.00%, 0.79%], unstable | 0.49% | 9.67% | 0.34% |
| `F1_main` | 100 | Passive observer | decile 8 | 100 | 928 | 3594 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 10.89% | 0.00% |
| `F1_main` | 100 | Passive observer | decile 9 | 99 | 1033 | 5868 | 45 | 0.77% [0.05%, 1.80%], unstable | 0.49% | 17.77% | 1.89% |
| `F1_main` | 100 | Passive observer | decile 10 | 95 | 990 | 13781 | 2334 | 16.94% [12.97%, 20.96%] | 0.49% | 41.74% | 97.78% |
| `F1_main` | 100 | Passive observer | top 5% by realized rate | 82 | 488 | 9400 | 2214 | 23.55% [17.95%, 28.84%] | 0.49% | 28.47% | 92.75% |
| `F1_main` | 100 | Passive observer | top 1% by realized rate | 57 | 102 | 3889 | 1897 | 48.78% [38.24%, 58.61%] | 0.49% | 11.78% | 79.47% |
| `F1_main` | 100 | Passive observer | the other 95% | 100 | 9812 | 23614 | 173 | 0.73% [0.33%, 1.23%] | 0.49% | 71.53% | 7.25% |
| `F1_main` | 100 | Content server | decile 1 | 65 | 1035 | 272 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.56% | 0.41% | 0.00% |
| `F1_main` | 100 | Content server | decile 2 | 99 | 1471 | 1718 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.56% | 2.60% | 0.00% |
| `F1_main` | 100 | Content server | decile 3 | 99 | 650 | 1206 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.56% | 1.83% | 0.00% |
| `F1_main` | 100 | Content server | decile 4 | 100 | 1230 | 3062 | 4 | 0.13% [0.00%, 0.41%], unstable | 0.55% | 4.64% | 0.07% |
| `F1_main` | 100 | Content server | decile 5 | 100 | 1006 | 3430 | 3 | 0.09% [0.00%, 0.23%], unstable | 0.55% | 5.19% | 0.05% |
| `F1_main` | 100 | Content server | decile 6 | 100 | 810 | 3466 | 4 | 0.12% [0.00%, 0.32%], unstable | 0.55% | 5.25% | 0.07% |
| `F1_main` | 100 | Content server | decile 7 | 100 | 1147 | 6388 | 22 | 0.34% [0.03%, 0.81%], unstable | 0.54% | 9.67% | 0.39% |
| `F1_main` | 100 | Content server | decile 8 | 100 | 928 | 7188 | 29 | 0.40% [0.13%, 0.80%], unstable | 0.54% | 10.89% | 0.51% |
| `F1_main` | 100 | Content server | decile 9 | 99 | 1033 | 11736 | 169 | 1.44% [0.72%, 2.45%] | 0.54% | 17.77% | 2.97% |
| `F1_main` | 100 | Content server | decile 10 | 95 | 990 | 27562 | 5462 | 19.82% [16.17%, 23.74%] | 0.53% | 41.74% | 95.94% |
| `F1_main` | 100 | Content server | top 5% by realized rate | 82 | 488 | 18800 | 5111 | 27.19% [22.08%, 31.91%] | 0.53% | 28.47% | 89.78% |
| `F1_main` | 100 | Content server | top 1% by realized rate | 57 | 102 | 7778 | 4000 | 51.43% [41.96%, 59.41%] | 0.53% | 11.78% | 70.26% |
| `F1_main` | 100 | Content server | the other 95% | 100 | 9812 | 47228 | 582 | 1.23% [0.81%, 1.73%] | 0.54% | 71.53% | 10.22% |

### `F1_off_mixed`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 100 | Passive observer | decile 1 | 99 | 2145 | 508 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.79% | 1.60% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | decile 2 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | decile 3 | 100 | 1215 | 995 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.79% | 3.14% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | decile 4 | 100 | 1069 | 1295 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.76% | 4.08% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | decile 5 | 100 | 893 | 1439 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.75% | 4.54% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | decile 6 | 100 | 1332 | 2904 | 1 | 0.03% [0.00%, 0.11%], unstable | 0.72% | 9.16% | 0.04% |
| `F1_off_mixed` | 100 | Passive observer | decile 7 | 100 | 881 | 2720 | 8 | 0.29% [0.00%, 0.70%], unstable | 0.71% | 8.58% | 0.31% |
| `F1_off_mixed` | 100 | Passive observer | decile 8 | 100 | 903 | 3606 | 12 | 0.33% [0.08%, 0.67%], unstable | 0.69% | 11.37% | 0.46% |
| `F1_off_mixed` | 100 | Passive observer | decile 9 | 99 | 898 | 5154 | 51 | 0.99% [0.37%, 1.90%] | 0.67% | 16.25% | 1.97% |
| `F1_off_mixed` | 100 | Passive observer | decile 10 | 96 | 964 | 13087 | 2513 | 19.20% [14.24%, 25.92%] | 0.65% | 41.27% | 97.21% |
| `F1_off_mixed` | 100 | Passive observer | top 5% by realized rate | 87 | 498 | 9199 | 2429 | 26.41% [19.96%, 34.30%] | 0.65% | 29.01% | 93.97% |
| `F1_off_mixed` | 100 | Passive observer | top 1% by realized rate | 51 | 99 | 3645 | 1922 | 52.73% [41.32%, 64.60%] | 0.65% | 11.50% | 74.35% |
| `F1_off_mixed` | 100 | Passive observer | the other 95% | 100 | 9802 | 22509 | 156 | 0.69% [0.39%, 1.05%] | 0.70% | 70.99% | 6.03% |
| `F1_off_mixed` | 100 | Content server | decile 1 | 99 | 2145 | 1016 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.82% | 1.60% | 0.00% |
| `F1_off_mixed` | 100 | Content server | decile 2 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_mixed` | 100 | Content server | decile 3 | 100 | 1215 | 1990 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.82% | 3.14% | 0.00% |
| `F1_off_mixed` | 100 | Content server | decile 4 | 100 | 1069 | 2590 | 2 | 0.08% [0.00%, 0.20%], unstable | 0.79% | 4.08% | 0.04% |
| `F1_off_mixed` | 100 | Content server | decile 5 | 100 | 893 | 2878 | 2 | 0.07% [0.00%, 0.22%], unstable | 0.78% | 4.54% | 0.04% |
| `F1_off_mixed` | 100 | Content server | decile 6 | 100 | 1332 | 5808 | 6 | 0.10% [0.00%, 0.30%], unstable | 0.75% | 9.16% | 0.11% |
| `F1_off_mixed` | 100 | Content server | decile 7 | 100 | 881 | 5440 | 22 | 0.40% [0.09%, 0.82%], unstable | 0.73% | 8.58% | 0.41% |
| `F1_off_mixed` | 100 | Content server | decile 8 | 100 | 903 | 7212 | 39 | 0.54% [0.22%, 0.92%], unstable | 0.71% | 11.37% | 0.73% |
| `F1_off_mixed` | 100 | Content server | decile 9 | 99 | 898 | 10308 | 119 | 1.15% [0.49%, 2.00%] | 0.69% | 16.25% | 2.23% |
| `F1_off_mixed` | 100 | Content server | decile 10 | 96 | 964 | 26174 | 5150 | 19.68% [14.66%, 26.01%] | 0.67% | 41.27% | 96.44% |
| `F1_off_mixed` | 100 | Content server | top 5% by realized rate | 87 | 498 | 18398 | 4960 | 26.96% [20.69%, 35.22%] | 0.67% | 29.01% | 92.88% |
| `F1_off_mixed` | 100 | Content server | top 1% by realized rate | 51 | 99 | 7290 | 3846 | 52.76% [41.61%, 64.05%] | 0.67% | 11.50% | 72.02% |
| `F1_off_mixed` | 100 | Content server | the other 95% | 100 | 9802 | 45018 | 380 | 0.84% [0.54%, 1.24%] | 0.72% | 70.99% | 7.12% |

### `F1_w0_bridge`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_w0_bridge` | 100 | Passive observer | decile 1 | 100 | 1631 | 2862 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 9.37% | 0.00% |
| `F1_w0_bridge` | 100 | Passive observer | decile 2 | 100 | 908 | 2031 | 6 | 0.30% [0.00%, 0.93%], unstable | 0.49% | 6.65% | 1.62% |
| `F1_w0_bridge` | 100 | Passive observer | decile 3 | 100 | 1036 | 2601 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 8.51% | 0.00% |
| `F1_w0_bridge` | 100 | Passive observer | decile 4 | 100 | 1153 | 3067 | 7 | 0.23% [0.00%, 0.71%], unstable | 0.49% | 10.04% | 1.89% |
| `F1_w0_bridge` | 100 | Passive observer | decile 5 | 100 | 1117 | 3220 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 10.54% | 0.00% |
| `F1_w0_bridge` | 100 | Passive observer | decile 6 | 100 | 1033 | 3328 | 40 | 1.20% [0.25%, 2.30%], unstable | 0.49% | 10.89% | 10.78% |
| `F1_w0_bridge` | 100 | Passive observer | decile 7 | 100 | 911 | 3125 | 7 | 0.22% [0.00%, 0.69%], unstable | 0.49% | 10.23% | 1.89% |
| `F1_w0_bridge` | 100 | Passive observer | decile 8 | 100 | 738 | 2689 | 27 | 1.00% [0.04%, 2.22%], unstable | 0.49% | 8.80% | 7.28% |
| `F1_w0_bridge` | 100 | Passive observer | decile 9 | 100 | 1031 | 4179 | 108 | 2.58% [1.39%, 4.02%] | 0.49% | 13.68% | 29.11% |
| `F1_w0_bridge` | 100 | Passive observer | decile 10 | 100 | 742 | 3447 | 176 | 5.11% [3.38%, 6.94%] | 0.49% | 11.28% | 47.44% |
| `F1_w0_bridge` | 100 | Passive observer | top 5% by realized rate | 98 | 457 | 2211 | 102 | 4.61% [2.36%, 7.18%] | 0.49% | 7.24% | 27.49% |
| `F1_w0_bridge` | 100 | Passive observer | top 1% by realized rate | 60 | 81 | 412 | 27 | 6.55% [0.00%, 14.61%], unstable | 0.49% | 1.35% | 7.28% |
| `F1_w0_bridge` | 100 | Passive observer | the other 95% | 100 | 9843 | 28338 | 269 | 0.95% [0.70%, 1.22%] | 0.49% | 92.76% | 72.51% |
| `F1_w0_bridge` | 100 | Content server | decile 1 | 100 | 1631 | 5724 | 21 | 0.37% [0.16%, 0.59%], unstable | 0.51% | 9.37% | 1.37% |
| `F1_w0_bridge` | 100 | Content server | decile 2 | 100 | 908 | 4062 | 33 | 0.81% [0.43%, 1.28%], unstable | 0.51% | 6.65% | 2.16% |
| `F1_w0_bridge` | 100 | Content server | decile 3 | 100 | 1036 | 5202 | 41 | 0.79% [0.36%, 1.30%], unstable | 0.51% | 8.51% | 2.68% |
| `F1_w0_bridge` | 100 | Content server | decile 4 | 100 | 1153 | 6134 | 102 | 1.66% [1.08%, 2.27%] | 0.51% | 10.04% | 6.66% |
| `F1_w0_bridge` | 100 | Content server | decile 5 | 100 | 1117 | 6440 | 94 | 1.46% [1.01%, 1.97%] | 0.51% | 10.54% | 6.14% |
| `F1_w0_bridge` | 100 | Content server | decile 6 | 100 | 1033 | 6656 | 159 | 2.39% [1.64%, 3.25%] | 0.51% | 10.89% | 10.39% |
| `F1_w0_bridge` | 100 | Content server | decile 7 | 100 | 911 | 6250 | 175 | 2.80% [2.09%, 3.58%] | 0.51% | 10.23% | 11.43% |
| `F1_w0_bridge` | 100 | Content server | decile 8 | 100 | 738 | 5378 | 166 | 3.09% [2.39%, 3.84%] | 0.51% | 8.80% | 10.84% |
| `F1_w0_bridge` | 100 | Content server | decile 9 | 100 | 1031 | 8358 | 344 | 4.12% [3.37%, 4.85%] | 0.51% | 13.68% | 22.47% |
| `F1_w0_bridge` | 100 | Content server | decile 10 | 100 | 742 | 6894 | 396 | 5.74% [4.63%, 6.94%] | 0.51% | 11.28% | 25.87% |
| `F1_w0_bridge` | 100 | Content server | top 5% by realized rate | 98 | 457 | 4422 | 258 | 5.83% [4.62%, 7.16%] | 0.51% | 7.24% | 16.85% |
| `F1_w0_bridge` | 100 | Content server | top 1% by realized rate | 60 | 81 | 824 | 39 | 4.73% [2.43%, 7.19%], unstable | 0.51% | 1.35% | 2.55% |
| `F1_w0_bridge` | 100 | Content server | the other 95% | 100 | 9843 | 56676 | 1273 | 2.25% [2.04%, 2.46%] | 0.51% | 92.76% | 83.15% |

### `F1_off_w0`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_w0` | 100 | Passive observer | decile 1 | 100 | 1493 | 1991 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.55% | 6.53% | 0.00% |
| `F1_off_w0` | 100 | Passive observer | decile 2 | 100 | 1217 | 2570 | 11 | 0.43% [0.11%, 0.87%], unstable | 0.55% | 8.43% | 1.42% |
| `F1_off_w0` | 100 | Passive observer | decile 3 | 100 | 1528 | 3651 | 13 | 0.36% [0.08%, 0.71%], unstable | 0.55% | 11.97% | 1.68% |
| `F1_off_w0` | 100 | Passive observer | decile 4 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_w0` | 100 | Passive observer | decile 5 | 100 | 1451 | 4134 | 49 | 1.19% [0.73%, 1.70%], unstable | 0.55% | 13.56% | 6.33% |
| `F1_off_w0` | 100 | Passive observer | decile 6 | 100 | 1357 | 4437 | 91 | 2.05% [1.42%, 2.74%] | 0.55% | 14.55% | 11.76% |
| `F1_off_w0` | 100 | Passive observer | decile 7 | 100 | 1125 | 4138 | 121 | 2.92% [2.06%, 3.86%] | 0.55% | 13.57% | 15.63% |
| `F1_off_w0` | 100 | Passive observer | decile 8 | 100 | 866 | 3412 | 132 | 3.87% [3.09%, 4.74%] | 0.55% | 11.19% | 17.05% |
| `F1_off_w0` | 100 | Passive observer | decile 9 | 100 | 591 | 2684 | 121 | 4.51% [3.50%, 5.56%] | 0.55% | 8.80% | 15.63% |
| `F1_off_w0` | 100 | Passive observer | decile 10 | 100 | 672 | 3474 | 236 | 6.79% [5.49%, 8.13%] | 0.55% | 11.39% | 30.49% |
| `F1_off_w0` | 100 | Passive observer | top 5% by realized rate | 96 | 337 | 1880 | 153 | 8.14% [6.28%, 10.17%] | 0.55% | 6.17% | 19.77% |
| `F1_off_w0` | 100 | Passive observer | top 1% by realized rate | 56 | 73 | 440 | 46 | 10.45% [6.33%, 14.76%], unstable | 0.55% | 1.44% | 5.94% |
| `F1_off_w0` | 100 | Passive observer | the other 95% | 100 | 9963 | 28611 | 621 | 2.17% [1.96%, 2.38%] | 0.55% | 93.83% | 80.23% |
| `F1_off_w0` | 100 | Content server | decile 1 | 100 | 1493 | 3982 | 8 | 0.20% [0.05%, 0.39%], unstable | 0.56% | 6.53% | 0.43% |
| `F1_off_w0` | 100 | Content server | decile 2 | 100 | 1217 | 5140 | 38 | 0.74% [0.43%, 1.07%], unstable | 0.56% | 8.43% | 2.04% |
| `F1_off_w0` | 100 | Content server | decile 3 | 100 | 1528 | 7302 | 73 | 1.00% [0.69%, 1.33%] | 0.56% | 11.97% | 3.92% |
| `F1_off_w0` | 100 | Content server | decile 4 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_w0` | 100 | Content server | decile 5 | 100 | 1451 | 8268 | 159 | 1.92% [1.41%, 2.48%] | 0.56% | 13.56% | 8.53% |
| `F1_off_w0` | 100 | Content server | decile 6 | 100 | 1357 | 8874 | 231 | 2.60% [2.00%, 3.24%] | 0.56% | 14.55% | 12.40% |
| `F1_off_w0` | 100 | Content server | decile 7 | 100 | 1125 | 8276 | 288 | 3.48% [2.73%, 4.26%] | 0.56% | 13.57% | 15.46% |
| `F1_off_w0` | 100 | Content server | decile 8 | 100 | 866 | 6824 | 287 | 4.21% [3.46%, 4.97%] | 0.56% | 11.19% | 15.41% |
| `F1_off_w0` | 100 | Content server | decile 9 | 100 | 591 | 5368 | 265 | 4.94% [4.07%, 5.83%] | 0.56% | 8.80% | 14.22% |
| `F1_off_w0` | 100 | Content server | decile 10 | 100 | 672 | 6948 | 514 | 7.40% [6.32%, 8.50%] | 0.56% | 11.39% | 27.59% |
| `F1_off_w0` | 100 | Content server | top 5% by realized rate | 96 | 337 | 3760 | 332 | 8.83% [7.11%, 10.60%] | 0.56% | 6.17% | 17.82% |
| `F1_off_w0` | 100 | Content server | top 1% by realized rate | 56 | 73 | 880 | 96 | 10.91% [7.36%, 14.40%] | 0.56% | 1.44% | 5.15% |
| `F1_off_w0` | 100 | Content server | the other 95% | 100 | 9963 | 57222 | 1531 | 2.68% [2.48%, 2.88%] | 0.56% | 93.83% | 82.18% |

### `F1_ctl_no_holds`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 100 | Passive observer | decile 1 | 89 | 1669 | 324 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 1.00% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 2 | 99 | 1029 | 642 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 1.98% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 3 | 99 | 953 | 912 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 2.82% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 4 | 100 | 810 | 1104 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 3.41% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 5 | 100 | 728 | 1150 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 3.55% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 6 | 100 | 1079 | 2251 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 6.95% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 7 | 100 | 1218 | 3543 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 10.94% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 8 | 100 | 940 | 3796 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 11.72% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 9 | 97 | 848 | 4816 | 11 | 0.23% [0.00%, 0.75%], unstable | 0.50% | 14.88% | 0.45% |
| `F1_ctl_no_holds` | 100 | Passive observer | decile 10 | 96 | 1026 | 13838 | 2410 | 17.42% [11.07%, 25.61%] | 0.50% | 42.74% | 99.55% |
| `F1_ctl_no_holds` | 100 | Passive observer | top 5% by realized rate | 82 | 507 | 9411 | 2312 | 24.57% [15.53%, 35.81%] | 0.50% | 29.07% | 95.50% |
| `F1_ctl_no_holds` | 100 | Passive observer | top 1% by realized rate | 51 | 100 | 3762 | 2003 | 53.24% [35.17%, 68.43%] | 0.50% | 11.62% | 82.73% |
| `F1_ctl_no_holds` | 100 | Passive observer | the other 95% | 100 | 9793 | 22965 | 109 | 0.47% [0.17%, 0.81%] | 0.50% | 70.93% | 4.50% |
| `F1_ctl_no_holds` | 100 | Content server | decile 1 | 89 | 1669 | 648 | 272 | 41.98% [35.38%, 49.03%] | 42.32% | 1.00% | 1.16% |
| `F1_ctl_no_holds` | 100 | Content server | decile 2 | 99 | 1029 | 1284 | 515 | 40.11% [35.90%, 44.11%] | 39.89% | 1.98% | 2.20% |
| `F1_ctl_no_holds` | 100 | Content server | decile 3 | 99 | 953 | 1824 | 736 | 40.35% [36.12%, 44.65%] | 37.93% | 2.82% | 3.15% |
| `F1_ctl_no_holds` | 100 | Content server | decile 4 | 100 | 810 | 2208 | 888 | 40.22% [36.42%, 43.92%] | 38.12% | 3.41% | 3.80% |
| `F1_ctl_no_holds` | 100 | Content server | decile 5 | 100 | 728 | 2300 | 831 | 36.13% [32.69%, 39.47%] | 35.37% | 3.55% | 3.55% |
| `F1_ctl_no_holds` | 100 | Content server | decile 6 | 100 | 1079 | 4502 | 1599 | 35.52% [32.95%, 38.19%] | 36.12% | 6.95% | 6.84% |
| `F1_ctl_no_holds` | 100 | Content server | decile 7 | 100 | 1218 | 7086 | 2391 | 33.74% [31.48%, 36.17%] | 33.87% | 10.94% | 10.22% |
| `F1_ctl_no_holds` | 100 | Content server | decile 8 | 100 | 940 | 7592 | 2496 | 32.88% [30.90%, 35.20%] | 32.81% | 11.72% | 10.67% |
| `F1_ctl_no_holds` | 100 | Content server | decile 9 | 97 | 848 | 9632 | 3176 | 32.97% [31.18%, 34.87%] | 31.60% | 14.88% | 13.58% |
| `F1_ctl_no_holds` | 100 | Content server | decile 10 | 96 | 1026 | 27676 | 10489 | 37.90% [34.16%, 43.55%] | 30.07% | 42.74% | 44.84% |
| `F1_ctl_no_holds` | 100 | Content server | top 5% by realized rate | 82 | 507 | 18822 | 7537 | 40.04% [34.70%, 47.54%] | 29.64% | 29.07% | 32.22% |
| `F1_ctl_no_holds` | 100 | Content server | top 1% by realized rate | 51 | 100 | 7524 | 3853 | 51.21% [40.16%, 63.69%] | 29.47% | 11.62% | 16.47% |
| `F1_ctl_no_holds` | 100 | Content server | the other 95% | 100 | 9793 | 45930 | 15856 | 34.52% [32.71%, 36.41%] | 33.61% | 70.93% | 67.78% |

### `F1_ctl_first_relay_cred`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 1 | 87 | 1347 | 324 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.04% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 2 | 98 | 1295 | 867 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 2.78% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 3 | 94 | 566 | 521 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.67% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 4 | 100 | 1120 | 1382 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 4.43% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 5 | 100 | 876 | 1361 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 4.36% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 6 | 100 | 1066 | 2181 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.99% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 7 | 100 | 1026 | 2779 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 8.91% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 8 | 100 | 991 | 3736 | 2 | 0.05% [0.00%, 0.17%], unstable | 0.49% | 11.98% | 0.13% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 9 | 98 | 984 | 5531 | 44 | 0.80% [0.20%, 1.59%], unstable | 0.49% | 17.73% | 2.78% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | decile 10 | 96 | 1029 | 12515 | 1534 | 12.26% [9.23%, 15.57%] | 0.49% | 40.12% | 97.09% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | top 5% by realized rate | 85 | 509 | 8252 | 1507 | 18.26% [13.94%, 22.74%] | 0.49% | 26.45% | 95.38% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | top 1% by realized rate | 54 | 102 | 2881 | 1108 | 38.46% [28.32%, 47.79%] | 0.49% | 9.23% | 70.13% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | the other 95% | 100 | 9791 | 22945 | 73 | 0.32% [0.13%, 0.56%] | 0.49% | 73.55% | 4.62% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 1 | 87 | 1347 | 648 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.72% | 1.04% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 2 | 98 | 1295 | 1734 | 3 | 0.17% [0.00%, 0.53%], unstable | 0.71% | 2.78% | 0.07% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 3 | 94 | 566 | 1042 | 5 | 0.48% [0.00%, 1.07%], unstable | 0.69% | 1.67% | 0.11% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 4 | 100 | 1120 | 2764 | 12 | 0.43% [0.07%, 0.91%], unstable | 0.69% | 4.43% | 0.26% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 5 | 100 | 876 | 2722 | 11 | 0.40% [0.07%, 0.88%], unstable | 0.68% | 4.36% | 0.24% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 6 | 100 | 1066 | 4362 | 10 | 0.23% [0.02%, 0.50%], unstable | 0.68% | 6.99% | 0.22% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 7 | 100 | 1026 | 5558 | 25 | 0.45% [0.15%, 0.86%], unstable | 0.67% | 8.91% | 0.55% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 8 | 100 | 991 | 7472 | 41 | 0.55% [0.20%, 0.97%], unstable | 0.66% | 11.98% | 0.90% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 9 | 98 | 984 | 11062 | 232 | 2.10% [1.11%, 3.32%] | 0.65% | 17.73% | 5.07% |
| `F1_ctl_first_relay_cred` | 100 | Content server | decile 10 | 96 | 1029 | 25030 | 4237 | 16.93% [14.02%, 20.16%] | 0.64% | 40.12% | 92.59% |
| `F1_ctl_first_relay_cred` | 100 | Content server | top 5% by realized rate | 85 | 509 | 16504 | 3787 | 22.95% [18.72%, 27.45%] | 0.64% | 26.45% | 82.76% |
| `F1_ctl_first_relay_cred` | 100 | Content server | top 1% by realized rate | 54 | 102 | 5762 | 2522 | 43.77% [34.39%, 52.05%] | 0.64% | 9.23% | 55.11% |
| `F1_ctl_first_relay_cred` | 100 | Content server | the other 95% | 100 | 9791 | 45890 | 789 | 1.72% [1.26%, 2.24%] | 0.66% | 73.55% | 17.24% |

### `F1_ctl_first_relay_content`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 1 | 10 | 124 | 52 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.41% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 2 | 10 | 84 | 68 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.84% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 3 | 10 | 115 | 123 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 4 | 10 | 108 | 186 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.03% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 5 | 10 | 95 | 196 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.30% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 6 | 10 | 92 | 226 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.12% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 7 | 10 | 106 | 311 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 8.42% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 8 | 10 | 100 | 495 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 13.40% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 9 | 10 | 103 | 628 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.00% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | decile 10 | 10 | 103 | 1410 | 159 | 11.28% [4.71%, 21.96%] | 0.49% | 38.16% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | top 5% by realized rate | 10 | 52 | 896 | 159 | 17.75% [7.51%, 31.40%] | 0.49% | 24.25% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | top 1% by realized rate | 7 | 11 | 303 | 134 | 44.22% [19.01%, 69.42%] | 0.49% | 8.20% | 84.28% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | the other 95% | 10 | 978 | 2799 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 75.75% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 1 | 10 | 124 | 104 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.41% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 2 | 10 | 84 | 136 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.84% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 3 | 10 | 115 | 246 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 4 | 10 | 108 | 372 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.03% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 5 | 10 | 95 | 392 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.30% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 6 | 10 | 92 | 452 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.12% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 7 | 10 | 106 | 622 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 8.42% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 8 | 10 | 100 | 990 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 13.40% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 9 | 10 | 103 | 1256 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.00% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | decile 10 | 10 | 103 | 2820 | 356 | 12.62% [5.76%, 22.48%] | 0.49% | 38.16% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | top 5% by realized rate | 10 | 52 | 1792 | 353 | 19.70% [9.48%, 34.61%] | 0.49% | 24.25% | 99.16% |
| `F1_ctl_first_relay_content` | 100 | Content server | top 1% by realized rate | 7 | 11 | 606 | 289 | 47.69% [23.58%, 74.38%] | 0.49% | 8.20% | 81.18% |
| `F1_ctl_first_relay_content` | 100 | Content server | the other 95% | 10 | 978 | 5598 | 3 | 0.05% [0.00%, 0.12%], unstable | 0.49% | 75.75% | 0.84% |

### `F1_ctl_first_relay_f`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 1 | 10 | 124 | 52 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.41% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 2 | 10 | 84 | 68 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.84% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 3 | 10 | 115 | 123 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 4 | 10 | 108 | 186 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.03% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 5 | 10 | 95 | 196 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.30% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 6 | 10 | 92 | 226 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.12% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 7 | 10 | 106 | 311 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 8.42% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 8 | 10 | 100 | 495 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 13.40% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 9 | 10 | 103 | 628 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 17.00% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | decile 10 | 10 | 103 | 1410 | 164 | 11.63% [4.82%, 22.24%] | 0.49% | 38.16% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | top 5% by realized rate | 10 | 52 | 896 | 162 | 18.08% [7.71%, 32.63%] | 0.49% | 24.25% | 98.78% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | top 1% by realized rate | 7 | 11 | 303 | 138 | 45.54% [19.66%, 72.06%] | 0.49% | 8.20% | 84.15% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | the other 95% | 10 | 978 | 2799 | 2 | 0.07% [0.00%, 0.20%], unstable | 0.49% | 75.75% | 1.22% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 1 | 10 | 124 | 104 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.41% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 2 | 10 | 84 | 136 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 1.84% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 3 | 10 | 115 | 246 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 3.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 4 | 10 | 108 | 372 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.03% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 5 | 10 | 95 | 392 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 5.30% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 6 | 10 | 92 | 452 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 6.12% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 7 | 10 | 106 | 622 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 8.42% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 8 | 10 | 100 | 990 | 8 | 0.81% [0.00%, 1.65%], unstable | 0.49% | 13.40% | 1.86% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 9 | 10 | 103 | 1256 | 2 | 0.16% [0.00%, 0.44%], unstable | 0.49% | 17.00% | 0.46% |
| `F1_ctl_first_relay_f` | 100 | Content server | decile 10 | 10 | 103 | 2820 | 421 | 14.93% [8.58%, 24.36%] | 0.49% | 38.16% | 97.68% |
| `F1_ctl_first_relay_f` | 100 | Content server | top 5% by realized rate | 10 | 52 | 1792 | 376 | 20.98% [10.69%, 35.31%] | 0.49% | 24.25% | 87.24% |
| `F1_ctl_first_relay_f` | 100 | Content server | top 1% by realized rate | 7 | 11 | 606 | 264 | 43.56% [20.73%, 69.74%] | 0.49% | 8.20% | 61.25% |
| `F1_ctl_first_relay_f` | 100 | Content server | the other 95% | 10 | 978 | 5598 | 55 | 0.98% [0.24%, 2.00%] | 0.49% | 75.75% | 12.76% |

### `F1_main`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 300 | Passive observer | decile 1 | 100 | 4659 | 1283 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 1.28% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 2 | 100 | 1990 | 1320 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 1.32% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 3 | 100 | 3866 | 3951 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 3.95% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 4 | 100 | 1835 | 2527 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 2.53% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 5 | 100 | 4281 | 7641 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 7.64% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 6 | 100 | 2164 | 5122 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 5.12% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 7 | 100 | 3123 | 9388 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 9.38% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 8 | 100 | 3045 | 12605 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 12.60% | 0.00% |
| `F1_main` | 300 | Passive observer | decile 9 | 100 | 2908 | 17689 | 47 | 0.27% [0.01%, 0.61%], unstable | 0.24% | 17.68% | 1.50% |
| `F1_main` | 300 | Passive observer | decile 10 | 100 | 2929 | 38515 | 3084 | 8.01% [6.32%, 9.76%] | 0.24% | 38.50% | 98.50% |
| `F1_main` | 300 | Passive observer | top 5% by realized rate | 97 | 1482 | 25486 | 3011 | 11.81% [9.24%, 14.50%] | 0.24% | 25.48% | 96.17% |
| `F1_main` | 300 | Passive observer | top 1% by realized rate | 76 | 299 | 8773 | 2351 | 26.80% [20.72%, 32.79%] | 0.24% | 8.77% | 75.09% |
| `F1_main` | 300 | Passive observer | the other 95% | 100 | 29318 | 74555 | 120 | 0.16% [0.06%, 0.29%] | 0.24% | 74.52% | 3.83% |
| `F1_main` | 300 | Content server | decile 1 | 100 | 4659 | 2566 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 1.28% | 0.00% |
| `F1_main` | 300 | Content server | decile 2 | 100 | 1990 | 2640 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 1.32% | 0.00% |
| `F1_main` | 300 | Content server | decile 3 | 100 | 3866 | 7902 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 3.95% | 0.00% |
| `F1_main` | 300 | Content server | decile 4 | 100 | 1835 | 5054 | 2 | 0.04% [0.00%, 0.12%], unstable | 0.28% | 2.53% | 0.02% |
| `F1_main` | 300 | Content server | decile 5 | 100 | 4281 | 15282 | 8 | 0.05% [0.00%, 0.14%], unstable | 0.27% | 7.64% | 0.09% |
| `F1_main` | 300 | Content server | decile 6 | 100 | 2164 | 10244 | 21 | 0.20% [0.03%, 0.46%], unstable | 0.27% | 5.12% | 0.25% |
| `F1_main` | 300 | Content server | decile 7 | 100 | 3123 | 18776 | 19 | 0.10% [0.03%, 0.20%], unstable | 0.27% | 9.38% | 0.22% |
| `F1_main` | 300 | Content server | decile 8 | 100 | 3045 | 25210 | 65 | 0.26% [0.09%, 0.48%] | 0.27% | 12.60% | 0.77% |
| `F1_main` | 300 | Content server | decile 9 | 100 | 2908 | 35378 | 318 | 0.90% [0.46%, 1.42%] | 0.27% | 17.68% | 3.76% |
| `F1_main` | 300 | Content server | decile 10 | 100 | 2929 | 77030 | 8020 | 10.41% [8.80%, 12.18%] | 0.27% | 38.50% | 94.88% |
| `F1_main` | 300 | Content server | top 5% by realized rate | 97 | 1482 | 50972 | 7548 | 14.81% [12.50%, 17.28%] | 0.27% | 25.48% | 89.29% |
| `F1_main` | 300 | Content server | top 1% by realized rate | 76 | 299 | 17546 | 5344 | 30.46% [24.53%, 36.46%] | 0.27% | 8.77% | 63.22% |
| `F1_main` | 300 | Content server | the other 95% | 100 | 29318 | 149110 | 905 | 0.61% [0.43%, 0.80%] | 0.27% | 74.52% | 10.71% |

### `F1_off_mixed`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 300 | Passive observer | decile 1 | 100 | 5932 | 1413 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.39% | 1.41% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | decile 2 | 100 | 3446 | 2795 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 2.79% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | decile 3 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | decile 4 | 100 | 3055 | 3747 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 3.74% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | decile 5 | 100 | 4720 | 8624 | 2 | 0.02% [0.00%, 0.07%], unstable | 0.35% | 8.61% | 0.04% |
| `F1_off_mixed` | 300 | Passive observer | decile 6 | 100 | 1789 | 4334 | 1 | 0.02% [0.00%, 0.07%], unstable | 0.35% | 4.32% | 0.02% |
| `F1_off_mixed` | 300 | Passive observer | decile 7 | 100 | 2696 | 8157 | 5 | 0.06% [0.00%, 0.15%], unstable | 0.34% | 8.14% | 0.09% |
| `F1_off_mixed` | 300 | Passive observer | decile 8 | 100 | 3611 | 14925 | 22 | 0.15% [0.05%, 0.27%], unstable | 0.34% | 14.89% | 0.41% |
| `F1_off_mixed` | 300 | Passive observer | decile 9 | 100 | 2621 | 15864 | 54 | 0.34% [0.09%, 0.68%] | 0.33% | 15.83% | 1.01% |
| `F1_off_mixed` | 300 | Passive observer | decile 10 | 100 | 2930 | 40356 | 5275 | 13.07% [10.85%, 15.90%] | 0.32% | 40.27% | 98.43% |
| `F1_off_mixed` | 300 | Passive observer | top 5% by realized rate | 96 | 1446 | 27166 | 5093 | 18.75% [15.68%, 22.82%] | 0.32% | 27.11% | 95.04% |
| `F1_off_mixed` | 300 | Passive observer | top 1% by realized rate | 75 | 296 | 10735 | 4322 | 40.26% [33.91%, 47.84%] | 0.33% | 10.71% | 80.65% |
| `F1_off_mixed` | 300 | Passive observer | the other 95% | 100 | 29354 | 73049 | 266 | 0.36% [0.23%, 0.53%] | 0.34% | 72.89% | 4.96% |
| `F1_off_mixed` | 300 | Content server | decile 1 | 100 | 5932 | 2826 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.40% | 1.41% | 0.00% |
| `F1_off_mixed` | 300 | Content server | decile 2 | 100 | 3446 | 5590 | 1 | 0.02% [0.00%, 0.06%], unstable | 0.39% | 2.79% | 0.01% |
| `F1_off_mixed` | 300 | Content server | decile 3 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_mixed` | 300 | Content server | decile 4 | 100 | 3055 | 7494 | 6 | 0.08% [0.00%, 0.22%], unstable | 0.38% | 3.74% | 0.05% |
| `F1_off_mixed` | 300 | Content server | decile 5 | 100 | 4720 | 17248 | 6 | 0.03% [0.00%, 0.09%], unstable | 0.37% | 8.61% | 0.05% |
| `F1_off_mixed` | 300 | Content server | decile 6 | 100 | 1789 | 8668 | 5 | 0.06% [0.01%, 0.12%], unstable | 0.36% | 4.32% | 0.05% |
| `F1_off_mixed` | 300 | Content server | decile 7 | 100 | 2696 | 16314 | 20 | 0.12% [0.02%, 0.24%], unstable | 0.35% | 8.14% | 0.18% |
| `F1_off_mixed` | 300 | Content server | decile 8 | 100 | 3611 | 29850 | 75 | 0.25% [0.11%, 0.44%] | 0.35% | 14.89% | 0.68% |
| `F1_off_mixed` | 300 | Content server | decile 9 | 100 | 2621 | 31728 | 142 | 0.45% [0.20%, 0.81%] | 0.34% | 15.83% | 1.28% |
| `F1_off_mixed` | 300 | Content server | decile 10 | 100 | 2930 | 80712 | 10849 | 13.44% [11.37%, 16.51%] | 0.33% | 40.27% | 97.70% |
| `F1_off_mixed` | 300 | Content server | top 5% by realized rate | 96 | 1446 | 54332 | 10415 | 19.17% [15.98%, 23.21%] | 0.33% | 27.11% | 93.80% |
| `F1_off_mixed` | 300 | Content server | top 1% by realized rate | 75 | 296 | 21470 | 8734 | 40.68% [34.18%, 48.50%] | 0.34% | 10.71% | 78.66% |
| `F1_off_mixed` | 300 | Content server | the other 95% | 100 | 29354 | 146098 | 689 | 0.47% [0.31%, 0.65%] | 0.35% | 72.89% | 6.20% |

### `F1_w0_bridge`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_w0_bridge` | 300 | Passive observer | decile 1 | 100 | 4693 | 8373 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 9.04% | 0.00% |
| `F1_w0_bridge` | 300 | Passive observer | decile 2 | 100 | 2456 | 5638 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.09% | 0.00% |
| `F1_w0_bridge` | 300 | Passive observer | decile 3 | 100 | 3128 | 7888 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 8.51% | 0.00% |
| `F1_w0_bridge` | 300 | Passive observer | decile 4 | 100 | 3370 | 9273 | 12 | 0.13% [0.00%, 0.38%], unstable | 0.24% | 10.01% | 1.88% |
| `F1_w0_bridge` | 300 | Passive observer | decile 5 | 100 | 3484 | 10290 | 17 | 0.17% [0.00%, 0.42%], unstable | 0.24% | 11.11% | 2.66% |
| `F1_w0_bridge` | 300 | Passive observer | decile 6 | 100 | 3120 | 10096 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 10.90% | 0.00% |
| `F1_w0_bridge` | 300 | Passive observer | decile 7 | 100 | 2865 | 9825 | 70 | 0.71% [0.27%, 1.21%] | 0.24% | 10.61% | 10.94% |
| `F1_w0_bridge` | 300 | Passive observer | decile 8 | 100 | 2220 | 8126 | 79 | 0.97% [0.42%, 1.61%] | 0.24% | 8.77% | 12.34% |
| `F1_w0_bridge` | 300 | Passive observer | decile 9 | 100 | 3160 | 12401 | 133 | 1.07% [0.58%, 1.58%] | 0.24% | 13.39% | 20.78% |
| `F1_w0_bridge` | 300 | Passive observer | decile 10 | 100 | 2304 | 10731 | 329 | 3.07% [2.31%, 3.84%] | 0.24% | 11.58% | 51.41% |
| `F1_w0_bridge` | 300 | Passive observer | top 5% by realized rate | 100 | 1424 | 6851 | 219 | 3.20% [2.15%, 4.30%] | 0.24% | 7.40% | 34.22% |
| `F1_w0_bridge` | 300 | Passive observer | top 1% by realized rate | 95 | 265 | 1459 | 128 | 8.77% [5.02%, 12.80%] | 0.24% | 1.57% | 20.00% |
| `F1_w0_bridge` | 300 | Passive observer | the other 95% | 100 | 29376 | 85790 | 421 | 0.49% [0.40%, 0.59%] | 0.24% | 92.60% | 65.78% |
| `F1_w0_bridge` | 300 | Content server | decile 1 | 100 | 4693 | 16746 | 22 | 0.13% [0.07%, 0.20%], unstable | 0.26% | 9.04% | 0.90% |
| `F1_w0_bridge` | 300 | Content server | decile 2 | 100 | 2456 | 11276 | 55 | 0.49% [0.26%, 0.80%] | 0.26% | 6.09% | 2.25% |
| `F1_w0_bridge` | 300 | Content server | decile 3 | 100 | 3128 | 15776 | 84 | 0.53% [0.33%, 0.76%] | 0.26% | 8.51% | 3.43% |
| `F1_w0_bridge` | 300 | Content server | decile 4 | 100 | 3370 | 18546 | 127 | 0.68% [0.46%, 0.94%] | 0.26% | 10.01% | 5.19% |
| `F1_w0_bridge` | 300 | Content server | decile 5 | 100 | 3484 | 20580 | 176 | 0.86% [0.64%, 1.09%] | 0.26% | 11.11% | 7.19% |
| `F1_w0_bridge` | 300 | Content server | decile 6 | 100 | 3120 | 20192 | 158 | 0.78% [0.57%, 1.04%] | 0.26% | 10.90% | 6.46% |
| `F1_w0_bridge` | 300 | Content server | decile 7 | 100 | 2865 | 19650 | 263 | 1.34% [1.06%, 1.62%] | 0.26% | 10.61% | 10.75% |
| `F1_w0_bridge` | 300 | Content server | decile 8 | 100 | 2220 | 16252 | 268 | 1.65% [1.26%, 2.09%] | 0.26% | 8.77% | 10.95% |
| `F1_w0_bridge` | 300 | Content server | decile 9 | 100 | 3160 | 24802 | 552 | 2.23% [1.87%, 2.62%] | 0.26% | 13.39% | 22.56% |
| `F1_w0_bridge` | 300 | Content server | decile 10 | 100 | 2304 | 21462 | 742 | 3.46% [3.00%, 3.96%] | 0.26% | 11.58% | 30.32% |
| `F1_w0_bridge` | 300 | Content server | top 5% by realized rate | 100 | 1424 | 13702 | 547 | 3.99% [3.34%, 4.74%] | 0.26% | 7.40% | 22.35% |
| `F1_w0_bridge` | 300 | Content server | top 1% by realized rate | 95 | 265 | 2918 | 157 | 5.38% [3.78%, 7.20%] | 0.26% | 1.57% | 6.42% |
| `F1_w0_bridge` | 300 | Content server | the other 95% | 100 | 29376 | 171580 | 1900 | 1.11% [1.03%, 1.19%] | 0.26% | 92.60% | 77.65% |

### `F1_off_w0`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_w0` | 300 | Passive observer | decile 1 | 100 | 4361 | 5958 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.27% | 6.45% | 0.00% |
| `F1_off_w0` | 300 | Passive observer | decile 2 | 100 | 3551 | 7366 | 10 | 0.14% [0.01%, 0.32%], unstable | 0.27% | 7.97% | 0.81% |
| `F1_off_w0` | 300 | Passive observer | decile 3 | 100 | 4299 | 10389 | 21 | 0.20% [0.11%, 0.31%], unstable | 0.27% | 11.25% | 1.70% |
| `F1_off_w0` | 300 | Passive observer | decile 4 | 100 | 4481 | 12839 | 49 | 0.38% [0.25%, 0.53%], unstable | 0.27% | 13.90% | 3.98% |
| `F1_off_w0` | 300 | Passive observer | decile 5 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_w0` | 300 | Passive observer | decile 6 | 100 | 4177 | 13529 | 104 | 0.77% [0.57%, 0.99%] | 0.27% | 14.64% | 8.44% |
| `F1_off_w0` | 300 | Passive observer | decile 7 | 100 | 3525 | 12932 | 141 | 1.09% [0.84%, 1.36%] | 0.27% | 14.00% | 11.44% |
| `F1_off_w0` | 300 | Passive observer | decile 8 | 100 | 2521 | 10290 | 172 | 1.67% [1.33%, 2.05%] | 0.27% | 11.14% | 13.96% |
| `F1_off_w0` | 300 | Passive observer | decile 9 | 100 | 1628 | 7254 | 189 | 2.61% [2.03%, 3.18%] | 0.27% | 7.85% | 15.34% |
| `F1_off_w0` | 300 | Passive observer | decile 10 | 100 | 2257 | 11827 | 546 | 4.62% [4.12%, 5.12%] | 0.27% | 12.80% | 44.32% |
| `F1_off_w0` | 300 | Passive observer | top 5% by realized rate | 100 | 1177 | 6606 | 361 | 5.46% [4.64%, 6.26%] | 0.27% | 7.15% | 29.30% |
| `F1_off_w0` | 300 | Passive observer | top 1% by realized rate | 91 | 245 | 1525 | 118 | 7.74% [5.66%, 9.91%] | 0.27% | 1.65% | 9.58% |
| `F1_off_w0` | 300 | Passive observer | the other 95% | 100 | 29623 | 85778 | 871 | 1.02% [0.93%, 1.10%] | 0.27% | 92.85% | 70.70% |
| `F1_off_w0` | 300 | Content server | decile 1 | 100 | 4361 | 11916 | 3 | 0.03% [0.00%, 0.06%], unstable | 0.28% | 6.45% | 0.10% |
| `F1_off_w0` | 300 | Content server | decile 2 | 100 | 3551 | 14732 | 34 | 0.23% [0.12%, 0.38%], unstable | 0.28% | 7.97% | 1.16% |
| `F1_off_w0` | 300 | Content server | decile 3 | 100 | 4299 | 20778 | 78 | 0.38% [0.26%, 0.50%] | 0.28% | 11.25% | 2.67% |
| `F1_off_w0` | 300 | Content server | decile 4 | 100 | 4481 | 25678 | 171 | 0.67% [0.52%, 0.82%] | 0.28% | 13.90% | 5.86% |
| `F1_off_w0` | 300 | Content server | decile 5 | 0 | 0 | 0 | 0 | n/a, unstable | n/a | 0.00% | 0.00% |
| `F1_off_w0` | 300 | Content server | decile 6 | 100 | 4177 | 27058 | 289 | 1.07% [0.86%, 1.28%] | 0.28% | 14.64% | 9.90% |
| `F1_off_w0` | 300 | Content server | decile 7 | 100 | 3525 | 25864 | 364 | 1.41% [1.19%, 1.65%] | 0.28% | 14.00% | 12.47% |
| `F1_off_w0` | 300 | Content server | decile 8 | 100 | 2521 | 20580 | 401 | 1.95% [1.62%, 2.31%] | 0.28% | 11.14% | 13.74% |
| `F1_off_w0` | 300 | Content server | decile 9 | 100 | 1628 | 14508 | 443 | 3.05% [2.54%, 3.59%] | 0.28% | 7.85% | 15.18% |
| `F1_off_w0` | 300 | Content server | decile 10 | 100 | 2257 | 23654 | 1136 | 4.80% [4.37%, 5.24%] | 0.28% | 12.80% | 38.92% |
| `F1_off_w0` | 300 | Content server | top 5% by realized rate | 100 | 1177 | 13212 | 706 | 5.34% [4.68%, 6.07%] | 0.28% | 7.15% | 24.19% |
| `F1_off_w0` | 300 | Content server | top 1% by realized rate | 91 | 245 | 3050 | 210 | 6.89% [5.25%, 8.48%] | 0.28% | 1.65% | 7.19% |
| `F1_off_w0` | 300 | Content server | the other 95% | 100 | 29623 | 171556 | 2213 | 1.29% [1.21%, 1.37%] | 0.28% | 92.85% | 75.81% |

### `F1_ctl_no_holds`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 300 | Passive observer | decile 1 | 100 | 4420 | 830 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 0.83% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 2 | 100 | 2897 | 1877 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 1.87% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 3 | 100 | 2658 | 2606 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 2.59% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 4 | 100 | 2502 | 3286 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 3.27% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 5 | 100 | 4030 | 7099 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 7.06% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 6 | 100 | 2988 | 7313 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 7.27% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 7 | 100 | 2175 | 6649 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 6.61% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 8 | 100 | 2976 | 11894 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 11.83% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 9 | 100 | 3290 | 19548 | 62 | 0.32% [0.05%, 0.70%] | 0.25% | 19.44% | 1.75% |
| `F1_ctl_no_holds` | 300 | Passive observer | decile 10 | 100 | 2864 | 39477 | 3481 | 8.82% [7.20%, 10.42%] | 0.25% | 39.25% | 98.25% |
| `F1_ctl_no_holds` | 300 | Passive observer | top 5% by realized rate | 98 | 1449 | 26433 | 3356 | 12.70% [10.57%, 14.92%] | 0.25% | 26.28% | 94.72% |
| `F1_ctl_no_holds` | 300 | Passive observer | top 1% by realized rate | 75 | 307 | 10150 | 2961 | 29.17% [23.78%, 34.48%] | 0.25% | 10.09% | 83.57% |
| `F1_ctl_no_holds` | 300 | Passive observer | the other 95% | 100 | 29351 | 74146 | 187 | 0.25% [0.11%, 0.43%] | 0.25% | 73.72% | 5.28% |
| `F1_ctl_no_holds` | 300 | Content server | decile 1 | 100 | 4420 | 1660 | 354 | 21.33% [17.58%, 24.81%] | 22.79% | 0.83% | 0.90% |
| `F1_ctl_no_holds` | 300 | Content server | decile 2 | 100 | 2897 | 3754 | 780 | 20.78% [18.03%, 23.65%] | 21.65% | 1.87% | 1.97% |
| `F1_ctl_no_holds` | 300 | Content server | decile 3 | 100 | 2658 | 5212 | 1042 | 19.99% [17.97%, 22.07%] | 20.45% | 2.59% | 2.64% |
| `F1_ctl_no_holds` | 300 | Content server | decile 4 | 100 | 2502 | 6572 | 1329 | 20.22% [18.10%, 22.36%] | 20.05% | 3.27% | 3.36% |
| `F1_ctl_no_holds` | 300 | Content server | decile 5 | 100 | 4030 | 14198 | 2792 | 19.66% [17.94%, 21.23%] | 19.21% | 7.06% | 7.06% |
| `F1_ctl_no_holds` | 300 | Content server | decile 6 | 100 | 2988 | 14626 | 2691 | 18.40% [16.74%, 20.11%] | 18.44% | 7.27% | 6.81% |
| `F1_ctl_no_holds` | 300 | Content server | decile 7 | 100 | 2175 | 13298 | 2284 | 17.18% [15.79%, 18.66%] | 17.54% | 6.61% | 5.78% |
| `F1_ctl_no_holds` | 300 | Content server | decile 8 | 100 | 2976 | 23788 | 4101 | 17.24% [16.18%, 18.49%] | 17.19% | 11.83% | 10.37% |
| `F1_ctl_no_holds` | 300 | Content server | decile 9 | 100 | 3290 | 39096 | 6976 | 17.84% [16.79%, 18.94%] | 16.37% | 19.44% | 17.64% |
| `F1_ctl_no_holds` | 300 | Content server | decile 10 | 100 | 2864 | 78954 | 17193 | 21.78% [20.89%, 22.70%] | 15.37% | 39.25% | 43.48% |
| `F1_ctl_no_holds` | 300 | Content server | top 5% by realized rate | 98 | 1449 | 52866 | 12627 | 23.88% [22.85%, 25.05%] | 15.12% | 26.28% | 31.93% |
| `F1_ctl_no_holds` | 300 | Content server | top 1% by realized rate | 75 | 307 | 20300 | 6191 | 30.50% [28.19%, 33.10%] | 14.82% | 10.09% | 15.66% |
| `F1_ctl_no_holds` | 300 | Content server | the other 95% | 100 | 29351 | 148292 | 26915 | 18.15% [17.10%, 19.31%] | 17.51% | 73.72% | 68.07% |

### `F1_ctl_first_relay_cred`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 1 | 100 | 3773 | 882 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 0.89% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 2 | 100 | 3511 | 2238 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 2.25% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 3 | 100 | 3293 | 3493 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 3.52% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 4 | 100 | 2838 | 3992 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 4.02% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 5 | 100 | 2409 | 4400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 4.43% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 6 | 100 | 2927 | 6642 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.69% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 7 | 100 | 2871 | 8426 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 8.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 8 | 100 | 3158 | 12332 | 17 | 0.14% [0.00%, 0.40%], unstable | 0.24% | 12.42% | 0.43% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 9 | 100 | 3079 | 18057 | 27 | 0.15% [0.02%, 0.35%], unstable | 0.24% | 18.18% | 0.69% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | decile 10 | 100 | 2941 | 38844 | 3865 | 9.95% [8.20%, 11.79%] | 0.24% | 39.12% | 98.87% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | top 5% by realized rate | 93 | 1486 | 25815 | 3708 | 14.36% [11.67%, 16.95%] | 0.24% | 26.00% | 94.86% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | top 1% by realized rate | 72 | 298 | 9274 | 2994 | 32.28% [26.68%, 37.99%] | 0.24% | 9.34% | 76.59% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | the other 95% | 100 | 29314 | 73491 | 201 | 0.27% [0.13%, 0.44%] | 0.24% | 74.00% | 5.14% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 1 | 100 | 3773 | 1764 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.36% | 0.89% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 2 | 100 | 3511 | 4476 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.35% | 2.25% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 3 | 100 | 3293 | 6986 | 2 | 0.03% [0.00%, 0.07%], unstable | 0.35% | 3.52% | 0.02% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 4 | 100 | 2838 | 7984 | 5 | 0.06% [0.00%, 0.18%], unstable | 0.34% | 4.02% | 0.05% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 5 | 100 | 2409 | 8800 | 13 | 0.15% [0.02%, 0.35%], unstable | 0.34% | 4.43% | 0.13% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 6 | 100 | 2927 | 13284 | 19 | 0.14% [0.04%, 0.27%], unstable | 0.33% | 6.69% | 0.19% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 7 | 100 | 2871 | 16852 | 39 | 0.23% [0.08%, 0.41%], unstable | 0.33% | 8.48% | 0.39% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 8 | 100 | 3158 | 24664 | 112 | 0.45% [0.23%, 0.73%] | 0.33% | 12.42% | 1.11% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 9 | 100 | 3079 | 36114 | 270 | 0.75% [0.45%, 1.11%] | 0.32% | 18.18% | 2.69% |
| `F1_ctl_first_relay_cred` | 300 | Content server | decile 10 | 100 | 2941 | 77688 | 9593 | 12.35% [10.62%, 14.19%] | 0.32% | 39.12% | 95.42% |
| `F1_ctl_first_relay_cred` | 300 | Content server | top 5% by realized rate | 93 | 1486 | 51630 | 8831 | 17.10% [14.74%, 19.77%] | 0.32% | 26.00% | 87.84% |
| `F1_ctl_first_relay_cred` | 300 | Content server | top 1% by realized rate | 72 | 298 | 18548 | 6196 | 33.41% [27.78%, 39.23%] | 0.32% | 9.34% | 61.63% |
| `F1_ctl_first_relay_cred` | 300 | Content server | the other 95% | 100 | 29314 | 146982 | 1222 | 0.83% [0.62%, 1.09%] | 0.33% | 74.00% | 12.16% |

## Concentration over devices

Every real device of the cell, all runs pooled. Naming rate: a device's right decisions over its rows. The naming-rate columns and the rank correlation use devices with at least 10 rows.

| Cell | R | Vantage | Devices | Named at least once | Right held by top 1% / 5% / 10% of devices | Naming rate p50 / p90 / p99 / max | Devices named on half their rows or more | Rank correlation, realized rate and naming rate |
|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | Content server | 10300 | 225 (2.90% of those with rows) | 93.87% / 100.00% / 100.00% | 0.00% / 0.00% / 82.95% / 100.00% | 3.49% | 0.298 |
| `F1_main` | 100 | Passive observer | 10300 | 80 (1.03% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 5.02% / 100.00% / 100.00% | 7.54% | 0.352 |
| `F1_off_mixed` | 100 | Content server | 10300 | 272 (3.51% of those with rows) | 90.69% / 100.00% / 100.00% | 0.00% / 6.25% / 80.85% / 100.00% | 2.78% | 0.381 |
| `F1_off_mixed` | 100 | Passive observer | 10300 | 185 (2.38% of those with rows) | 93.50% / 100.00% / 100.00% | 0.00% / 45.61% / 97.07% / 100.00% | 9.11% | 0.392 |
| `F1_w0_bridge` | 100 | Content server | 10300 | 551 (5.65% of those with rows) | 42.52% / 97.65% / 100.00% | 0.00% / 21.43% / 57.17% / 83.33% | 2.05% | 0.126 |
| `F1_w0_bridge` | 100 | Passive observer | 10300 | 54 (0.55% of those with rows) | 100.00% / 100.00% / 100.00% | 90.00% / 100.00% / 100.00% / 100.00% | 90.00% | -0.006 |
| `F1_off_w0` | 100 | Content server | 10300 | 815 (8.34% of those with rows) | 33.92% / 83.90% / 100.00% | 0.00% / 25.00% / 60.00% / 83.33% | 2.94% | 0.107 |
| `F1_off_w0` | 100 | Passive observer | 10300 | 383 (3.92% of those with rows) | 47.80% / 100.00% / 100.00% | 40.00% / 57.27% / 59.73% / 60.00% | 33.33% | 0.157 |
| `F1_ctl_no_holds` | 100 | Content server | 10300 | 5054 (65.30% of those with rows) | 19.11% / 38.16% / 52.67% | 33.33% / 60.00% / 83.33% / 100.00% | 20.16% | 0.026 |
| `F1_ctl_no_holds` | 100 | Passive observer | 10300 | 64 (0.83% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 0.00% / 100.00% / 100.00% | 7.23% | 0.294 |
| `F1_ctl_first_relay_cred` | 100 | Content server | 10300 | 320 (4.11% of those with rows) | 86.32% / 100.00% / 100.00% | 0.00% / 9.42% / 76.75% / 100.00% | 3.00% | 0.325 |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | 10300 | 71 (0.91% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 0.00% / 100.00% / 100.00% | 7.40% | 0.319 |
| `F1_ctl_first_relay_content` | 100 | Content server | 1030 | 19 (2.30% of those with rows) | 94.38% / 100.00% / 100.00% | 0.00% / 0.00% / 69.11% / 100.00% | 2.03% | 0.427 |
| `F1_ctl_first_relay_content` | 100 | Passive observer | 1030 | 11 (1.33% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 13.47% / 100.00% / 100.00% | 4.44% | 0.474 |
| `F1_ctl_first_relay_f` | 100 | Content server | 1030 | 35 (4.23% of those with rows) | 80.28% / 100.00% / 100.00% | 0.00% / 8.48% / 62.48% / 95.10% | 1.63% | 0.483 |
| `F1_ctl_first_relay_f` | 100 | Passive observer | 1030 | 14 (1.69% of those with rows) | 96.34% / 100.00% / 100.00% | 0.00% / 13.25% / 100.00% / 100.00% | 5.56% | 0.527 |
| `F1_main` | 300 | Content server | 30800 | 365 (1.54% of those with rows) | 99.30% / 100.00% / 100.00% | 0.00% / 0.00% / 62.39% / 100.00% | 1.47% | 0.243 |
| `F1_main` | 300 | Passive observer | 30800 | 120 (0.51% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 0.00% / 100.00% / 100.00% | 3.09% | 0.267 |
| `F1_off_mixed` | 300 | Content server | 30800 | 499 (2.10% of those with rows) | 97.28% / 100.00% / 100.00% | 0.00% / 0.00% / 66.67% / 100.00% | 1.65% | 0.303 |
| `F1_off_mixed` | 300 | Passive observer | 30800 | 316 (1.33% of those with rows) | 99.85% / 100.00% / 100.00% | 0.00% / 19.05% / 86.61% / 100.00% | 5.32% | 0.360 |
| `F1_w0_bridge` | 300 | Content server | 30800 | 912 (3.12% of those with rows) | 64.00% / 100.00% / 100.00% | 0.00% / 8.33% / 50.00% / 90.00% | 1.30% | 0.115 |
| `F1_w0_bridge` | 300 | Passive observer | 30800 | 86 (0.29% of those with rows) | 100.00% / 100.00% / 100.00% | 90.00% / 100.00% / 100.00% / 100.00% | 68.42% | 0.040 |
| `F1_off_w0` | 300 | Content server | 30800 | 1301 (4.44% of those with rows) | 52.28% / 100.00% / 100.00% | 0.00% / 10.00% / 50.00% / 80.00% | 1.06% | 0.161 |
| `F1_off_w0` | 300 | Passive observer | 30800 | 608 (2.08% of those with rows) | 72.89% / 100.00% / 100.00% | 25.00% / 59.00% / 68.03% / 70.00% | 18.75% | -0.012 |
| `F1_ctl_no_holds` | 300 | Content server | 30800 | 10718 (45.14% of those with rows) | 19.17% / 41.96% / 57.99% | 16.67% / 40.00% / 60.00% / 87.50% | 4.31% | 0.083 |
| `F1_ctl_no_holds` | 300 | Passive observer | 30800 | 100 (0.42% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 0.00% / 100.00% / 100.00% | 3.51% | 0.232 |
| `F1_ctl_first_relay_cred` | 300 | Content server | 30800 | 495 (2.10% of those with rows) | 97.30% / 100.00% / 100.00% | 0.00% / 0.00% / 60.53% / 100.00% | 1.49% | 0.229 |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | 30800 | 128 (0.54% of those with rows) | 100.00% / 100.00% / 100.00% | 0.00% / 0.00% / 100.00% / 100.00% | 4.87% | 0.261 |

## Mechanism on minus mechanism off, by group

Paired by run id: both cells use the same evaluation seed for a run id. Each cell keeps its own cut points. The interval resamples run ids, the same ids in both cells.

| On | Off | R | Vantage | Group | On | Off | On minus off |
|---|---|---|---|---|---|---|---|
| `F1_main` | `F1_off_mixed` | 100 | Content server | all | 8.62% | 8.42% | +0.20 [-2.75, +2.78] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 1 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 10 | 19.82% | 19.68% | +0.14 [-5.90, +5.40] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 2 | 0.00% | n/a | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 3 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 4 | 0.13% | 0.08% | +0.05 [-0.16, +0.38] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 5 | 0.09% | 0.07% | +0.02 [-0.20, +0.20] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 6 | 0.12% | 0.10% | +0.01 [-0.24, +0.26] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 7 | 0.34% | 0.40% | -0.06 [-0.59, +0.50] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 8 | 0.40% | 0.54% | -0.14 [-0.59, +0.30] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | decile 9 | 1.44% | 1.15% | +0.29 [-0.55, +1.31] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | no sessions | 2.44% | 3.51% | -1.08 [-1.95, -0.22] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | rate tertile 1 (low) | 0.08% | 0.04% | +0.05 [-0.07, +0.25] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | rate tertile 2 | 0.21% | 0.14% | +0.07 [-0.10, +0.29] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | rate tertile 3 (high) | 11.78% | 11.47% | +0.31 [-3.56, +3.64] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | sessions | 23.48% | 21.24% | +2.24 [-6.43, +9.76] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | tertile 1 (low), no sessions | 0.10% | 0.04% | +0.06 [-0.09, +0.30] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | tertile 1 (low), sessions | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | tertile 2, no sessions | 0.09% | 0.15% | -0.06 [-0.25, +0.09] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | tertile 2, sessions | 0.75% | 0.09% | +0.67 [-0.14, +1.85] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | tertile 3 (high), no sessions | 3.53% | 4.97% | -1.44 [-2.79, -0.09] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | tertile 3 (high), sessions | 27.94% | 26.08% | +1.85 [-8.14, +10.98] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | the other 95% | 1.23% | 0.84% | +0.39 [-0.04, +0.85] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | top 1% by realized rate | 51.43% | 52.76% | -1.33 [-13.81, +12.22] points |
| `F1_main` | `F1_off_mixed` | 100 | Content server | top 5% by realized rate | 27.19% | 26.96% | +0.23 [-7.82, +7.63] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | all | 7.23% | 8.15% | -0.92 [-3.74, +1.65] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 1 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 10 | 16.94% | 19.20% | -2.27 [-8.65, +3.22] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 2 | 0.00% | n/a | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 3 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 4 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 5 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 6 | 0.00% | 0.03% | -0.03 [-0.11, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 7 | 0.25% | 0.29% | -0.04 [-0.61, +0.61] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 8 | 0.00% | 0.33% | -0.33 [-0.68, -0.08] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | decile 9 | 0.77% | 0.99% | -0.22 [-1.39, +0.98] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | no sessions | 2.02% | 3.30% | -1.29 [-2.36, -0.21] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | rate tertile 1 (low) | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | rate tertile 2 | 0.12% | 0.04% | +0.09 [-0.05, +0.32] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | rate tertile 3 (high) | 9.90% | 11.13% | -1.23 [-5.16, +2.22] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | sessions | 19.76% | 20.82% | -1.07 [-10.31, +7.06] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | tertile 1 (low), no sessions | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | tertile 1 (low), sessions | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | tertile 2, no sessions | 0.00% | 0.04% | -0.04 [-0.11, +0.00] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | tertile 2, sessions | 0.67% | 0.00% | +0.67 [+0.00, +2.14] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | tertile 3 (high), no sessions | 2.96% | 4.70% | -1.75 [-3.35, -0.24] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | tertile 3 (high), sessions | 23.50% | 25.59% | -2.09 [-12.07, +7.85] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | the other 95% | 0.73% | 0.69% | +0.04 [-0.45, +0.57] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | top 1% by realized rate | 48.78% | 52.73% | -3.95 [-17.71, +10.10] points |
| `F1_main` | `F1_off_mixed` | 100 | Passive observer | top 5% by realized rate | 23.55% | 26.41% | -2.85 [-10.62, +4.70] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | all | 4.22% | 5.54% | -1.32 [-2.59, -0.19] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 1 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 10 | 10.41% | 13.44% | -3.03 [-5.77, -0.37] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 2 | 0.00% | 0.02% | -0.02 [-0.06, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 3 | 0.00% | n/a | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 4 | 0.04% | 0.08% | -0.04 [-0.20, +0.09] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 5 | 0.05% | 0.03% | +0.02 [-0.07, +0.12] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 6 | 0.20% | 0.06% | +0.15 [-0.04, +0.43] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 7 | 0.10% | 0.12% | -0.02 [-0.17, +0.11] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 8 | 0.26% | 0.25% | +0.01 [-0.24, +0.25] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | decile 9 | 0.90% | 0.45% | +0.45 [-0.04, +0.95] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | no sessions | 1.23% | 1.47% | -0.24 [-0.51, +0.02] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | rate tertile 1 (low) | 0.00% | 0.04% | -0.04 [-0.12, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | rate tertile 2 | 0.10% | 0.07% | +0.03 [-0.04, +0.10] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | rate tertile 3 (high) | 5.74% | 7.78% | -2.04 [-3.81, -0.52] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | sessions | 12.88% | 16.73% | -3.85 [-7.88, +0.18] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | tertile 1 (low), no sessions | 0.00% | 0.05% | -0.05 [-0.12, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | tertile 1 (low), sessions | 0.00% | 0.03% | -0.03 [-0.11, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | tertile 2, no sessions | 0.03% | 0.03% | +0.00 [-0.03, +0.04] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | tertile 2, sessions | 0.40% | 0.28% | +0.12 [-0.18, +0.45] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | tertile 3 (high), no sessions | 1.72% | 2.15% | -0.43 [-0.85, -0.06] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | tertile 3 (high), sessions | 15.90% | 20.93% | -5.03 [-10.32, -0.30] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | the other 95% | 0.61% | 0.47% | +0.14 [-0.06, +0.33] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | top 1% by realized rate | 30.46% | 40.68% | -10.22 [-18.63, -2.15] points |
| `F1_main` | `F1_off_mixed` | 300 | Content server | top 5% by realized rate | 14.81% | 19.17% | -4.36 [-8.26, -0.78] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | all | 3.13% | 5.35% | -2.22 [-3.41, -1.09] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 1 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 10 | 8.01% | 13.07% | -5.06 [-7.99, -2.38] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 2 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 3 | 0.00% | n/a | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 4 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 5 | 0.00% | 0.02% | -0.02 [-0.07, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 6 | 0.00% | 0.02% | -0.02 [-0.07, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 7 | 0.00% | 0.06% | -0.06 [-0.15, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 8 | 0.00% | 0.15% | -0.15 [-0.29, -0.04] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | decile 9 | 0.27% | 0.34% | -0.07 [-0.50, +0.33] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | no sessions | 1.03% | 1.33% | -0.30 [-0.65, +0.04] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | rate tertile 1 (low) | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | rate tertile 2 | 0.00% | 0.04% | -0.04 [-0.09, -0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | rate tertile 3 (high) | 4.27% | 7.52% | -3.25 [-5.03, -1.78] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | sessions | 9.20% | 16.38% | -7.19 [-11.41, -3.04] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | tertile 1 (low), no sessions | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | tertile 1 (low), sessions | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | tertile 2, no sessions | 0.00% | 0.02% | -0.02 [-0.05, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | tertile 2, sessions | 0.00% | 0.13% | -0.13 [-0.31, +0.00] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | tertile 3 (high), no sessions | 1.45% | 1.96% | -0.50 [-0.99, -0.04] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | tertile 3 (high), sessions | 11.40% | 20.53% | -9.13 [-14.50, -4.63] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | the other 95% | 0.16% | 0.36% | -0.20 [-0.38, -0.04] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | top 1% by realized rate | 26.80% | 40.26% | -13.46 [-21.90, -5.32] points |
| `F1_main` | `F1_off_mixed` | 300 | Passive observer | top 5% by realized rate | 11.81% | 18.75% | -6.93 [-10.97, -3.00] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | all | 2.51% | 3.05% | -0.55 [-0.82, -0.27] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 1 | 0.37% | 0.20% | +0.17 [-0.11, +0.46] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 10 | 5.74% | 7.40% | -1.65 [-3.36, -0.09] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 2 | 0.81% | 0.74% | +0.07 [-0.49, +0.64] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 3 | 0.79% | 1.00% | -0.21 [-0.74, +0.40] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 4 | 1.66% | n/a | +1.66 [+1.11, +2.24] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 5 | 1.46% | 1.92% | -0.46 [-1.13, +0.21] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 6 | 2.39% | 2.60% | -0.21 [-1.16, +0.84] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 7 | 2.80% | 3.48% | -0.68 [-1.78, +0.48] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 8 | 3.09% | 4.21% | -1.12 [-2.12, -0.16] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | decile 9 | 4.12% | 4.94% | -0.82 [-1.94, +0.44] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | rate tertile 1 (low) | 0.63% | 0.72% | -0.09 [-0.36, +0.18] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | rate tertile 2 | 1.85% | 2.28% | -0.43 [-1.01, +0.18] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | rate tertile 3 (high) | 4.02% | 4.94% | -0.92 [-1.43, -0.40] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | the other 95% | 2.25% | 2.68% | -0.43 [-0.71, -0.15] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | top 1% by realized rate | 4.73% | 10.91% | -6.18 [-10.71, -1.59] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Content server | top 5% by realized rate | 5.83% | 8.83% | -3.00 [-5.35, -0.53] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | all | 1.21% | 2.54% | -1.32 [-1.65, -1.01] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 1 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 10 | 5.11% | 6.79% | -1.69 [-3.98, +0.60] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 2 | 0.30% | 0.43% | -0.13 [-0.49, +0.25] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 3 | 0.00% | 0.36% | -0.36 [-0.72, -0.08] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 4 | 0.23% | n/a | +0.23 [+0.00, +0.71] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 5 | 0.00% | 1.19% | -1.19 [-1.72, -0.70] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 6 | 1.20% | 2.05% | -0.85 [-1.96, +0.40] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 7 | 0.22% | 2.92% | -2.70 [-3.75, -1.72] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 8 | 1.00% | 3.87% | -2.86 [-4.18, -1.34] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | decile 9 | 2.58% | 4.51% | -1.92 [-3.54, -0.38] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | rate tertile 1 (low) | 0.08% | 0.29% | -0.21 [-0.40, -0.05] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | rate tertile 2 | 0.49% | 1.63% | -1.14 [-1.67, -0.56] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | rate tertile 3 (high) | 2.37% | 4.45% | -2.08 [-2.86, -1.37] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | the other 95% | 0.95% | 2.17% | -1.22 [-1.53, -0.90] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | top 1% by realized rate | 6.55% | 10.45% | -3.90 [-11.61, +4.94] points |
| `F1_w0_bridge` | `F1_off_w0` | 100 | Passive observer | top 5% by realized rate | 4.61% | 8.14% | -3.53 [-6.69, -0.39] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | all | 1.32% | 1.58% | -0.26 [-0.36, -0.16] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 1 | 0.13% | 0.03% | +0.11 [+0.04, +0.18] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 10 | 3.46% | 4.80% | -1.35 [-2.06, -0.68] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 2 | 0.49% | 0.23% | +0.26 [-0.04, +0.56] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 3 | 0.53% | 0.38% | +0.16 [-0.08, +0.41] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 4 | 0.68% | 0.67% | +0.02 [-0.25, +0.33] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 5 | 0.86% | n/a | +0.86 [+0.66, +1.08] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 6 | 0.78% | 1.07% | -0.29 [-0.57, +0.04] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 7 | 1.34% | 1.41% | -0.07 [-0.47, +0.34] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 8 | 1.65% | 1.95% | -0.30 [-0.81, +0.28] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | decile 9 | 2.23% | 3.05% | -0.83 [-1.44, -0.19] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | rate tertile 1 (low) | 0.37% | 0.24% | +0.13 [-0.00, +0.26] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | rate tertile 2 | 0.92% | 0.87% | +0.04 [-0.14, +0.22] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | rate tertile 3 (high) | 2.50% | 2.77% | -0.27 [-0.52, -0.01] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | the other 95% | 1.11% | 1.29% | -0.18 [-0.30, -0.07] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | top 1% by realized rate | 5.38% | 6.89% | -1.50 [-3.90, +0.86] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Content server | top 5% by realized rate | 3.99% | 5.34% | -1.35 [-2.37, -0.34] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | all | 0.69% | 1.33% | -0.64 [-0.76, -0.53] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 1 | 0.00% | 0.00% | +0.00 [+0.00, +0.00] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 10 | 3.07% | 4.62% | -1.55 [-2.52, -0.62] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 2 | 0.00% | 0.14% | -0.14 [-0.32, -0.01] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 3 | 0.00% | 0.20% | -0.20 [-0.32, -0.10] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 4 | 0.13% | 0.38% | -0.25 [-0.48, +0.06] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 5 | 0.17% | n/a | +0.17 [+0.00, +0.41] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 6 | 0.00% | 0.77% | -0.77 [-1.00, -0.56] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 7 | 0.71% | 1.09% | -0.38 [-0.87, +0.16] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 8 | 0.97% | 1.67% | -0.70 [-1.35, -0.04] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | decile 9 | 1.07% | 2.61% | -1.53 [-2.29, -0.81] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | rate tertile 1 (low) | 0.00% | 0.13% | -0.13 [-0.22, -0.07] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | rate tertile 2 | 0.25% | 0.58% | -0.33 [-0.52, -0.14] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | rate tertile 3 (high) | 1.73% | 2.48% | -0.75 [-1.05, -0.45] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | the other 95% | 0.49% | 1.02% | -0.52 [-0.65, -0.40] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | top 1% by realized rate | 8.77% | 7.74% | +1.04 [-3.88, +5.92] points |
| `F1_w0_bridge` | `F1_off_w0` | 300 | Passive observer | top 5% by realized rate | 3.20% | 5.46% | -2.27 [-3.67, -0.77] points |

## Decoy cover by tertile

Per real device, over the run's horizon: real records and rule 1 decoy records an hour, and the decoys' share.

| Cell | R | Group | Devices | Mean realized rate | Real records an hour | Decoy records an hour | Decoy share |
|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | all | 10300 | 3.11 | 3.11 | 0.38 | 10.93% |
| `F1_main` | 100 | rate tertile 1 (low) | 3820 | 0.61 | 0.61 | 0.69 | 53.26% |
| `F1_main` | 100 | rate tertile 2 | 3280 | 2.04 | 2.04 | 0.31 | 13.11% |
| `F1_main` | 100 | rate tertile 3 (high) | 3200 | 7.20 | 7.20 | 0.08 | 1.16% |
| `F1_off_mixed` | 100 | all | 10300 | 3.09 | 3.09 | 0.00 | 0.00% |
| `F1_off_mixed` | 100 | rate tertile 1 (low) | 4429 | 0.63 | 0.63 | 0.00 | 0.00% |
| `F1_off_mixed` | 100 | rate tertile 2 | 2702 | 2.13 | 2.13 | 0.00 | 0.00% |
| `F1_off_mixed` | 100 | rate tertile 3 (high) | 3169 | 7.35 | 7.35 | 0.00 | 0.00% |
| `F1_w0_bridge` | 100 | all | 10300 | 2.98 | 2.98 | 0.18 | 5.82% |
| `F1_w0_bridge` | 100 | rate tertile 1 (low) | 3575 | 2.12 | 2.12 | 0.27 | 11.22% |
| `F1_w0_bridge` | 100 | rate tertile 2 | 3303 | 2.95 | 2.95 | 0.17 | 5.46% |
| `F1_w0_bridge` | 100 | rate tertile 3 (high) | 3422 | 3.90 | 3.90 | 0.11 | 2.72% |
| `F1_off_w0` | 100 | all | 10300 | 2.98 | 2.98 | 0.00 | 0.00% |
| `F1_off_w0` | 100 | rate tertile 1 (low) | 4238 | 1.95 | 1.95 | 0.00 | 0.00% |
| `F1_off_w0` | 100 | rate tertile 2 | 2808 | 3.05 | 3.05 | 0.00 | 0.00% |
| `F1_off_w0` | 100 | rate tertile 3 (high) | 3254 | 4.26 | 4.26 | 0.00 | 0.00% |
| `F1_ctl_no_holds` | 100 | all | 10300 | 3.13 | 3.13 | 0.39 | 11.07% |
| `F1_ctl_no_holds` | 100 | rate tertile 1 (low) | 3651 | 0.53 | 0.53 | 0.73 | 57.86% |
| `F1_ctl_no_holds` | 100 | rate tertile 2 | 3485 | 1.99 | 1.99 | 0.31 | 13.51% |
| `F1_ctl_no_holds` | 100 | rate tertile 3 (high) | 3164 | 7.39 | 7.39 | 0.09 | 1.20% |
| `F1_ctl_first_relay_cred` | 100 | all | 10300 | 3.13 | 3.05 | 0.36 | 10.48% |
| `F1_ctl_first_relay_cred` | 100 | rate tertile 1 (low) | 3772 | 0.65 | 0.63 | 0.65 | 50.80% |
| `F1_ctl_first_relay_cred` | 100 | rate tertile 2 | 3306 | 2.04 | 1.99 | 0.29 | 12.87% |
| `F1_ctl_first_relay_cred` | 100 | rate tertile 3 (high) | 3222 | 7.15 | 6.99 | 0.08 | 1.11% |
| `F1_ctl_first_relay_content` | 100 | all | 1030 | 3.27 | 3.27 | 0.33 | 9.27% |
| `F1_ctl_first_relay_content` | 100 | rate tertile 1 (low) | 345 | 0.81 | 0.81 | 0.61 | 42.93% |
| `F1_ctl_first_relay_content` | 100 | rate tertile 2 | 347 | 2.20 | 2.20 | 0.30 | 12.07% |
| `F1_ctl_first_relay_content` | 100 | rate tertile 3 (high) | 338 | 6.89 | 6.89 | 0.09 | 1.26% |
| `F1_ctl_first_relay_f` | 100 | all | 1030 | 3.27 | 3.27 | 0.33 | 9.27% |
| `F1_ctl_first_relay_f` | 100 | rate tertile 1 (low) | 345 | 0.81 | 0.81 | 0.61 | 42.93% |
| `F1_ctl_first_relay_f` | 100 | rate tertile 2 | 347 | 2.20 | 2.20 | 0.30 | 12.07% |
| `F1_ctl_first_relay_f` | 100 | rate tertile 3 (high) | 338 | 6.89 | 6.89 | 0.09 | 1.26% |
| `F1_main` | 300 | all | 30800 | 3.28 | 3.28 | 0.36 | 9.92% |
| `F1_main` | 300 | rate tertile 1 (low) | 10515 | 0.63 | 0.63 | 0.69 | 52.05% |
| `F1_main` | 300 | rate tertile 2 | 10028 | 2.03 | 2.03 | 0.31 | 13.05% |
| `F1_main` | 300 | rate tertile 3 (high) | 10257 | 7.21 | 7.21 | 0.08 | 1.14% |
| `F1_off_mixed` | 300 | all | 30800 | 3.25 | 3.25 | 0.00 | 0.00% |
| `F1_off_mixed` | 300 | rate tertile 1 (low) | 12433 | 0.64 | 0.64 | 0.00 | 0.00% |
| `F1_off_mixed` | 300 | rate tertile 2 | 9205 | 2.30 | 2.30 | 0.00 | 0.00% |
| `F1_off_mixed` | 300 | rate tertile 3 (high) | 9162 | 7.75 | 7.75 | 0.00 | 0.00% |
| `F1_w0_bridge` | 300 | all | 30800 | 3.00 | 3.00 | 0.19 | 5.86% |
| `F1_w0_bridge` | 300 | rate tertile 1 (low) | 10277 | 2.13 | 2.13 | 0.28 | 11.48% |
| `F1_w0_bridge` | 300 | rate tertile 2 | 12839 | 3.06 | 3.06 | 0.17 | 5.15% |
| `F1_w0_bridge` | 300 | rate tertile 3 (high) | 7684 | 4.08 | 4.08 | 0.10 | 2.45% |
| `F1_off_w0` | 300 | all | 30800 | 3.00 | 3.00 | 0.00 | 0.00% |
| `F1_off_w0` | 300 | rate tertile 1 (low) | 12211 | 1.94 | 1.94 | 0.00 | 0.00% |
| `F1_off_w0` | 300 | rate tertile 2 | 8658 | 3.05 | 3.05 | 0.00 | 0.00% |
| `F1_off_w0` | 300 | rate tertile 3 (high) | 9931 | 4.27 | 4.27 | 0.00 | 0.00% |
| `F1_ctl_no_holds` | 300 | all | 30800 | 3.27 | 3.27 | 0.37 | 10.22% |
| `F1_ctl_no_holds` | 300 | rate tertile 1 (low) | 12477 | 0.69 | 0.69 | 0.67 | 49.06% |
| `F1_ctl_no_holds` | 300 | rate tertile 2 | 8191 | 2.19 | 2.19 | 0.28 | 11.40% |
| `F1_ctl_no_holds` | 300 | rate tertile 3 (high) | 10132 | 7.33 | 7.33 | 0.08 | 1.14% |
| `F1_ctl_first_relay_cred` | 300 | all | 30800 | 3.28 | 3.21 | 0.34 | 9.69% |
| `F1_ctl_first_relay_cred` | 300 | rate tertile 1 (low) | 10577 | 0.65 | 0.64 | 0.66 | 50.75% |
| `F1_ctl_first_relay_cred` | 300 | rate tertile 2 | 10423 | 2.12 | 2.07 | 0.28 | 12.02% |
| `F1_ctl_first_relay_cred` | 300 | rate tertile 3 (high) | 9800 | 7.35 | 7.18 | 0.07 | 0.97% |

## Group rows: every vantage

### `F1_main`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 100 | Passive observer | all | 100 | 10300 | 33014 | 2387 | 7.23% [5.42%, 9.10%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3820 | 2362 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | Passive observer | rate tertile 2 | 100 | 3280 | 6633 | 8 | 0.12% [0.00%, 0.37%], unstable | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3200 | 24019 | 2379 | 9.90% [7.55%, 12.37%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | Passive observer | sessions | 100 | 2057 | 9703 | 1917 | 19.76% [14.46%, 25.11%] | 0.49% | 29.39% | 80.31% |
| `F1_main` | 100 | Passive observer | no sessions | 100 | 8243 | 23311 | 470 | 2.02% [0.91%, 3.22%] | 0.49% | 70.61% | 19.69% |
| `F1_main` | 100 | First hop, credential | all | 100 | 10300 | 660280 | 47732 | 7.23% [5.43%, 9.20%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | First hop, credential | rate tertile 1 (low) | 100 | 3820 | 47240 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | First hop, credential | rate tertile 2 | 100 | 3280 | 132660 | 160 | 0.12% [0.00%, 0.37%] | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | First hop, credential | rate tertile 3 (high) | 100 | 3200 | 480380 | 47572 | 9.90% [7.53%, 12.26%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | First hop, credential | sessions | 100 | 2057 | 194060 | 38340 | 19.76% [14.20%, 25.14%] | 0.49% | 29.39% | 80.32% |
| `F1_main` | 100 | First hop, credential | no sessions | 100 | 8243 | 466220 | 9392 | 2.01% [0.98%, 3.23%] | 0.49% | 70.61% | 19.68% |
| `F1_main` | 100 | First hop, content | all | 100 | 10300 | 660280 | 47732 | 7.23% [5.39%, 9.15%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | First hop, content | rate tertile 1 (low) | 100 | 3820 | 47240 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | First hop, content | rate tertile 2 | 100 | 3280 | 132660 | 160 | 0.12% [0.00%, 0.37%] | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | First hop, content | rate tertile 3 (high) | 100 | 3200 | 480380 | 47572 | 9.90% [7.58%, 12.36%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | First hop, content | sessions | 100 | 2057 | 194060 | 38340 | 19.76% [14.41%, 24.80%] | 0.49% | 29.39% | 80.32% |
| `F1_main` | 100 | First hop, content | no sessions | 100 | 8243 | 466220 | 9392 | 2.01% [0.91%, 3.27%] | 0.49% | 70.61% | 19.68% |
| `F1_main` | 100 | Credential processor | all | 100 | 10300 | 561238 | 40573 | 7.23% [5.47%, 9.04%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | Credential processor | rate tertile 1 (low) | 100 | 3820 | 40154 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | Credential processor | rate tertile 2 | 100 | 3280 | 112761 | 136 | 0.12% [0.00%, 0.37%] | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | Credential processor | rate tertile 3 (high) | 100 | 3200 | 408323 | 40437 | 9.90% [7.52%, 12.34%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | Credential processor | sessions | 100 | 2057 | 164951 | 32589 | 19.76% [14.19%, 24.74%] | 0.49% | 29.39% | 80.32% |
| `F1_main` | 100 | Credential processor | no sessions | 100 | 8243 | 396287 | 7984 | 2.01% [1.00%, 3.21%] | 0.49% | 70.61% | 19.68% |
| `F1_main` | 100 | Validator | all | 100 | 10300 | 33014 | 2364 | 7.16% [5.41%, 9.06%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | Validator | rate tertile 1 (low) | 100 | 3820 | 2362 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | Validator | rate tertile 2 | 100 | 3280 | 6633 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.09% | 0.00% |
| `F1_main` | 100 | Validator | rate tertile 3 (high) | 100 | 3200 | 24019 | 2364 | 9.84% [7.42%, 12.37%] | 0.49% | 72.75% | 100.00% |
| `F1_main` | 100 | Validator | sessions | 100 | 2057 | 9703 | 1868 | 19.25% [14.03%, 24.60%] | 0.49% | 29.39% | 79.02% |
| `F1_main` | 100 | Validator | no sessions | 100 | 8243 | 23311 | 496 | 2.13% [1.05%, 3.36%] | 0.49% | 70.61% | 20.98% |
| `F1_main` | 100 | Gatekeeper | all | 100 | 10300 | 99042 | 7159 | 7.23% [5.41%, 9.01%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | Gatekeeper | rate tertile 1 (low) | 100 | 3820 | 7086 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.15% | 0.00% |
| `F1_main` | 100 | Gatekeeper | rate tertile 2 | 100 | 3280 | 19899 | 24 | 0.12% [0.00%, 0.38%], unstable | 0.49% | 20.09% | 0.34% |
| `F1_main` | 100 | Gatekeeper | rate tertile 3 (high) | 100 | 3200 | 72057 | 7135 | 9.90% [7.61%, 12.34%] | 0.49% | 72.75% | 99.66% |
| `F1_main` | 100 | Gatekeeper | sessions | 100 | 2057 | 29109 | 5751 | 19.76% [14.29%, 25.01%] | 0.49% | 29.39% | 80.33% |
| `F1_main` | 100 | Gatekeeper | no sessions | 100 | 8243 | 69933 | 1408 | 2.01% [0.94%, 3.16%] | 0.49% | 70.61% | 19.67% |
| `F1_main` | 100 | Content server | all | 100 | 10300 | 66028 | 5693 | 8.62% [6.97%, 10.29%] | 0.54% | 100.00% | 100.00% |
| `F1_main` | 100 | Content server | rate tertile 1 (low) | 100 | 3820 | 4724 | 4 | 0.08% [0.00%, 0.26%], unstable | 0.56% | 7.15% | 0.07% |
| `F1_main` | 100 | Content server | rate tertile 2 | 100 | 3280 | 13266 | 28 | 0.21% [0.04%, 0.46%], unstable | 0.55% | 20.09% | 0.49% |
| `F1_main` | 100 | Content server | rate tertile 3 (high) | 100 | 3200 | 48038 | 5661 | 11.78% [9.49%, 14.25%] | 0.54% | 72.75% | 99.44% |
| `F1_main` | 100 | Content server | sessions | 100 | 2057 | 19406 | 4557 | 23.48% [18.57%, 28.25%] | 0.54% | 29.39% | 80.05% |
| `F1_main` | 100 | Content server | no sessions | 100 | 8243 | 46622 | 1136 | 2.44% [1.49%, 3.55%] | 0.54% | 70.61% | 19.95% |
| `F1_main` | 100 | Combined | all | 100 | 10300 | 660280 | 48653 | 7.37% [5.61%, 9.25%] | 0.49% | 100.00% | 100.00% |
| `F1_main` | 100 | Combined | rate tertile 1 (low) | 100 | 3820 | 47240 | 4 | 0.01% [0.00%, 0.03%], unstable | 0.49% | 7.15% | 0.01% |
| `F1_main` | 100 | Combined | rate tertile 2 | 100 | 3280 | 132660 | 172 | 0.13% [0.00%, 0.38%] | 0.49% | 20.09% | 0.35% |
| `F1_main` | 100 | Combined | rate tertile 3 (high) | 100 | 3200 | 480380 | 48477 | 10.09% [7.82%, 12.48%] | 0.49% | 72.75% | 99.64% |
| `F1_main` | 100 | Combined | sessions | 100 | 2057 | 194060 | 39065 | 20.13% [14.92%, 25.06%] | 0.49% | 29.39% | 80.29% |
| `F1_main` | 100 | Combined | no sessions | 100 | 8243 | 466220 | 9588 | 2.06% [1.01%, 3.31%] | 0.49% | 70.61% | 19.71% |

### `F1_off_mixed`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 100 | Passive observer | all | 100 | 10300 | 31708 | 2585 | 8.15% [5.91%, 11.17%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Passive observer | rate tertile 1 (low) | 100 | 4429 | 2798 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | Passive observer | rate tertile 2 | 100 | 2702 | 5710 | 2 | 0.04% [0.00%, 0.09%], unstable | 0.73% | 18.01% | 0.08% |
| `F1_off_mixed` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3169 | 23200 | 2583 | 11.13% [8.16%, 15.32%] | 0.67% | 73.17% | 99.92% |
| `F1_off_mixed` | 100 | Passive observer | sessions | 100 | 2057 | 8779 | 1828 | 20.82% [14.12%, 29.35%] | 0.69% | 27.69% | 70.72% |
| `F1_off_mixed` | 100 | Passive observer | no sessions | 100 | 8243 | 22929 | 757 | 3.30% [2.21%, 4.46%] | 0.69% | 72.31% | 29.28% |
| `F1_off_mixed` | 100 | First hop, credential | all | 100 | 10300 | 634160 | 51701 | 8.15% [5.93%, 11.08%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | First hop, credential | rate tertile 1 (low) | 100 | 4429 | 55960 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | First hop, credential | rate tertile 2 | 100 | 2702 | 114200 | 46 | 0.04% [0.00%, 0.10%], unstable | 0.73% | 18.01% | 0.09% |
| `F1_off_mixed` | 100 | First hop, credential | rate tertile 3 (high) | 100 | 3169 | 464000 | 51655 | 11.13% [8.08%, 15.12%] | 0.67% | 73.17% | 99.91% |
| `F1_off_mixed` | 100 | First hop, credential | sessions | 100 | 2057 | 175580 | 36538 | 20.81% [13.72%, 28.75%] | 0.69% | 27.69% | 70.67% |
| `F1_off_mixed` | 100 | First hop, credential | no sessions | 100 | 8243 | 458580 | 15163 | 3.31% [2.23%, 4.53%] | 0.69% | 72.31% | 29.33% |
| `F1_off_mixed` | 100 | First hop, content | all | 100 | 10300 | 634160 | 51701 | 8.15% [5.97%, 11.14%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | First hop, content | rate tertile 1 (low) | 100 | 4429 | 55960 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | First hop, content | rate tertile 2 | 100 | 2702 | 114200 | 46 | 0.04% [0.00%, 0.10%], unstable | 0.73% | 18.01% | 0.09% |
| `F1_off_mixed` | 100 | First hop, content | rate tertile 3 (high) | 100 | 3169 | 464000 | 51655 | 11.13% [8.16%, 15.02%] | 0.67% | 73.17% | 99.91% |
| `F1_off_mixed` | 100 | First hop, content | sessions | 100 | 2057 | 175580 | 36538 | 20.81% [13.97%, 29.62%] | 0.69% | 27.69% | 70.67% |
| `F1_off_mixed` | 100 | First hop, content | no sessions | 100 | 8243 | 458580 | 15163 | 3.31% [2.18%, 4.51%] | 0.69% | 72.31% | 29.33% |
| `F1_off_mixed` | 100 | Credential processor | all | 100 | 10300 | 539036 | 43936 | 8.15% [5.91%, 11.27%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Credential processor | rate tertile 1 (low) | 100 | 4429 | 47566 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | Credential processor | rate tertile 2 | 100 | 2702 | 97070 | 34 | 0.04% [0.00%, 0.09%], unstable | 0.73% | 18.01% | 0.08% |
| `F1_off_mixed` | 100 | Credential processor | rate tertile 3 (high) | 100 | 3169 | 394400 | 43902 | 11.13% [8.16%, 15.35%] | 0.67% | 73.17% | 99.92% |
| `F1_off_mixed` | 100 | Credential processor | sessions | 100 | 2057 | 149243 | 31070 | 20.82% [14.03%, 28.77%] | 0.69% | 27.69% | 70.72% |
| `F1_off_mixed` | 100 | Credential processor | no sessions | 100 | 8243 | 389793 | 12866 | 3.30% [2.22%, 4.50%] | 0.69% | 72.31% | 29.28% |
| `F1_off_mixed` | 100 | Validator | all | 100 | 10300 | 31708 | 2602 | 8.21% [5.96%, 11.14%] | 0.74% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Validator | rate tertile 1 (low) | 100 | 4429 | 2798 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.85% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | Validator | rate tertile 2 | 100 | 2702 | 5710 | 3 | 0.05% [0.00%, 0.14%], unstable | 0.80% | 18.01% | 0.12% |
| `F1_off_mixed` | 100 | Validator | rate tertile 3 (high) | 100 | 3169 | 23200 | 2599 | 11.20% [8.25%, 15.43%] | 0.72% | 73.17% | 99.88% |
| `F1_off_mixed` | 100 | Validator | sessions | 100 | 2057 | 8779 | 1793 | 20.42% [13.83%, 29.45%] | 0.74% | 27.69% | 68.91% |
| `F1_off_mixed` | 100 | Validator | no sessions | 100 | 8243 | 22929 | 809 | 3.53% [2.39%, 4.73%] | 0.74% | 72.31% | 31.09% |
| `F1_off_mixed` | 100 | Gatekeeper | all | 100 | 10300 | 95124 | 7741 | 8.14% [5.93%, 11.21%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Gatekeeper | rate tertile 1 (low) | 100 | 4429 | 8394 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | Gatekeeper | rate tertile 2 | 100 | 2702 | 17130 | 10 | 0.06% [0.00%, 0.16%], unstable | 0.73% | 18.01% | 0.13% |
| `F1_off_mixed` | 100 | Gatekeeper | rate tertile 3 (high) | 100 | 3169 | 69600 | 7731 | 11.11% [8.14%, 15.27%] | 0.67% | 73.17% | 99.87% |
| `F1_off_mixed` | 100 | Gatekeeper | sessions | 100 | 2057 | 26337 | 5457 | 20.72% [13.86%, 29.23%] | 0.69% | 27.69% | 70.49% |
| `F1_off_mixed` | 100 | Gatekeeper | no sessions | 100 | 8243 | 68787 | 2284 | 3.32% [2.25%, 4.53%] | 0.69% | 72.31% | 29.51% |
| `F1_off_mixed` | 100 | Content server | all | 100 | 10300 | 63416 | 5340 | 8.42% [6.24%, 11.40%] | 0.71% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Content server | rate tertile 1 (low) | 100 | 4429 | 5596 | 2 | 0.04% [0.00%, 0.09%], unstable | 0.81% | 8.82% | 0.04% |
| `F1_off_mixed` | 100 | Content server | rate tertile 2 | 100 | 2702 | 11420 | 16 | 0.14% [0.03%, 0.28%], unstable | 0.75% | 18.01% | 0.30% |
| `F1_off_mixed` | 100 | Content server | rate tertile 3 (high) | 100 | 3169 | 46400 | 5322 | 11.47% [8.54%, 15.36%] | 0.69% | 73.17% | 99.66% |
| `F1_off_mixed` | 100 | Content server | sessions | 100 | 2057 | 17558 | 3729 | 21.24% [14.45%, 29.84%] | 0.71% | 27.69% | 69.83% |
| `F1_off_mixed` | 100 | Content server | no sessions | 100 | 8243 | 45858 | 1611 | 3.51% [2.42%, 4.67%] | 0.71% | 72.31% | 30.17% |
| `F1_off_mixed` | 100 | Combined | all | 100 | 10300 | 634160 | 51858 | 8.18% [5.93%, 11.23%] | 0.69% | 100.00% | 100.00% |
| `F1_off_mixed` | 100 | Combined | rate tertile 1 (low) | 100 | 4429 | 55960 | 2 | 0.00% [0.00%, 0.01%], unstable | 0.78% | 8.82% | 0.00% |
| `F1_off_mixed` | 100 | Combined | rate tertile 2 | 100 | 2702 | 114200 | 61 | 0.05% [0.00%, 0.13%] | 0.73% | 18.01% | 0.12% |
| `F1_off_mixed` | 100 | Combined | rate tertile 3 (high) | 100 | 3169 | 464000 | 51795 | 11.16% [8.26%, 15.03%] | 0.67% | 73.17% | 99.88% |
| `F1_off_mixed` | 100 | Combined | sessions | 100 | 2057 | 175580 | 36600 | 20.85% [14.02%, 29.69%] | 0.69% | 27.69% | 70.58% |
| `F1_off_mixed` | 100 | Combined | no sessions | 100 | 8243 | 458580 | 15258 | 3.33% [2.24%, 4.59%] | 0.69% | 72.31% | 29.42% |

### `F1_w0_bridge`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_w0_bridge` | 100 | Passive observer | all | 100 | 10300 | 30549 | 371 | 1.21% [0.96%, 1.49%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3575 | 7494 | 6 | 0.08% [0.00%, 0.25%], unstable | 0.49% | 24.53% | 1.62% |
| `F1_w0_bridge` | 100 | Passive observer | rate tertile 2 | 100 | 3303 | 9615 | 47 | 0.49% [0.16%, 0.91%], unstable | 0.49% | 31.47% | 12.67% |
| `F1_w0_bridge` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3422 | 13440 | 318 | 2.37% [1.81%, 2.90%] | 0.49% | 43.99% | 85.71% |
| `F1_w0_bridge` | 100 | First hop, credential | all | 100 | 10300 | 610980 | 7435 | 1.22% [0.96%, 1.49%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | First hop, credential | rate tertile 1 (low) | 100 | 3575 | 149880 | 96 | 0.06% [0.00%, 0.20%] | 0.49% | 24.53% | 1.29% |
| `F1_w0_bridge` | 100 | First hop, credential | rate tertile 2 | 100 | 3303 | 192300 | 926 | 0.48% [0.15%, 0.88%] | 0.49% | 31.47% | 12.45% |
| `F1_w0_bridge` | 100 | First hop, credential | rate tertile 3 (high) | 100 | 3422 | 268800 | 6413 | 2.39% [1.83%, 2.98%] | 0.49% | 43.99% | 86.25% |
| `F1_w0_bridge` | 100 | First hop, content | all | 100 | 10300 | 610980 | 7435 | 1.22% [0.96%, 1.49%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | First hop, content | rate tertile 1 (low) | 100 | 3575 | 149880 | 96 | 0.06% [0.00%, 0.25%] | 0.49% | 24.53% | 1.29% |
| `F1_w0_bridge` | 100 | First hop, content | rate tertile 2 | 100 | 3303 | 192300 | 926 | 0.48% [0.15%, 0.88%] | 0.49% | 31.47% | 12.45% |
| `F1_w0_bridge` | 100 | First hop, content | rate tertile 3 (high) | 100 | 3422 | 268800 | 6413 | 2.39% [1.82%, 2.96%] | 0.49% | 43.99% | 86.25% |
| `F1_w0_bridge` | 100 | Credential processor | all | 100 | 10300 | 519333 | 6349 | 1.22% [0.96%, 1.48%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Credential processor | rate tertile 1 (low) | 100 | 3575 | 127398 | 102 | 0.08% [0.00%, 0.25%] | 0.49% | 24.53% | 1.61% |
| `F1_w0_bridge` | 100 | Credential processor | rate tertile 2 | 100 | 3303 | 163455 | 799 | 0.49% [0.16%, 0.90%] | 0.49% | 31.47% | 12.58% |
| `F1_w0_bridge` | 100 | Credential processor | rate tertile 3 (high) | 100 | 3422 | 228480 | 5448 | 2.38% [1.84%, 2.96%] | 0.49% | 43.99% | 85.81% |
| `F1_w0_bridge` | 100 | Validator | all | 100 | 10300 | 30549 | 351 | 1.15% [0.89%, 1.40%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Validator | rate tertile 1 (low) | 100 | 3575 | 7494 | 6 | 0.08% [0.00%, 0.24%], unstable | 0.49% | 24.53% | 1.71% |
| `F1_w0_bridge` | 100 | Validator | rate tertile 2 | 100 | 3303 | 9615 | 47 | 0.49% [0.17%, 0.89%], unstable | 0.49% | 31.47% | 13.39% |
| `F1_w0_bridge` | 100 | Validator | rate tertile 3 (high) | 100 | 3422 | 13440 | 298 | 2.22% [1.67%, 2.76%] | 0.49% | 43.99% | 84.90% |
| `F1_w0_bridge` | 100 | Gatekeeper | all | 100 | 10300 | 91647 | 1125 | 1.23% [0.96%, 1.50%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Gatekeeper | rate tertile 1 (low) | 100 | 3575 | 22482 | 18 | 0.08% [0.00%, 0.25%], unstable | 0.49% | 24.53% | 1.60% |
| `F1_w0_bridge` | 100 | Gatekeeper | rate tertile 2 | 100 | 3303 | 28845 | 141 | 0.49% [0.16%, 0.91%] | 0.49% | 31.47% | 12.53% |
| `F1_w0_bridge` | 100 | Gatekeeper | rate tertile 3 (high) | 100 | 3422 | 40320 | 966 | 2.40% [1.86%, 2.98%] | 0.49% | 43.99% | 85.87% |
| `F1_w0_bridge` | 100 | Content server | all | 100 | 10300 | 61098 | 1531 | 2.51% [2.31%, 2.71%] | 0.51% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Content server | rate tertile 1 (low) | 100 | 3575 | 14988 | 95 | 0.63% [0.43%, 0.85%] | 0.51% | 24.53% | 6.21% |
| `F1_w0_bridge` | 100 | Content server | rate tertile 2 | 100 | 3303 | 19230 | 355 | 1.85% [1.44%, 2.29%] | 0.51% | 31.47% | 23.19% |
| `F1_w0_bridge` | 100 | Content server | rate tertile 3 (high) | 100 | 3422 | 26880 | 1081 | 4.02% [3.65%, 4.40%] | 0.51% | 43.99% | 70.61% |
| `F1_w0_bridge` | 100 | Combined | all | 100 | 10300 | 610980 | 8222 | 1.35% [1.11%, 1.59%] | 0.49% | 100.00% | 100.00% |
| `F1_w0_bridge` | 100 | Combined | rate tertile 1 (low) | 100 | 3575 | 149880 | 181 | 0.12% [0.05%, 0.26%] | 0.49% | 24.53% | 2.20% |
| `F1_w0_bridge` | 100 | Combined | rate tertile 2 | 100 | 3303 | 192300 | 1181 | 0.61% [0.30%, 1.01%] | 0.49% | 31.47% | 14.36% |
| `F1_w0_bridge` | 100 | Combined | rate tertile 3 (high) | 100 | 3422 | 268800 | 6860 | 2.55% [1.99%, 3.11%] | 0.49% | 43.99% | 83.43% |

### `F1_off_w0`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_w0` | 100 | Passive observer | all | 100 | 10300 | 30491 | 774 | 2.54% [2.33%, 2.74%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Passive observer | rate tertile 1 (low) | 100 | 4238 | 8212 | 24 | 0.29% [0.13%, 0.49%], unstable | 0.55% | 26.93% | 3.10% |
| `F1_off_w0` | 100 | Passive observer | rate tertile 2 | 100 | 2808 | 8571 | 140 | 1.63% [1.23%, 2.06%] | 0.55% | 28.11% | 18.09% |
| `F1_off_w0` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3254 | 13708 | 610 | 4.45% [4.00%, 4.89%] | 0.55% | 44.96% | 78.81% |
| `F1_off_w0` | 100 | First hop, credential | all | 100 | 10300 | 609820 | 15424 | 2.53% [2.33%, 2.74%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | First hop, credential | rate tertile 1 (low) | 100 | 4238 | 164240 | 480 | 0.29% [0.12%, 0.49%] | 0.55% | 26.93% | 3.11% |
| `F1_off_w0` | 100 | First hop, credential | rate tertile 2 | 100 | 2808 | 171420 | 2774 | 1.62% [1.22%, 2.04%] | 0.55% | 28.11% | 17.98% |
| `F1_off_w0` | 100 | First hop, credential | rate tertile 3 (high) | 100 | 3254 | 274160 | 12170 | 4.44% [4.02%, 4.89%] | 0.55% | 44.96% | 78.90% |
| `F1_off_w0` | 100 | First hop, content | all | 100 | 10300 | 609820 | 15424 | 2.53% [2.33%, 2.73%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | First hop, content | rate tertile 1 (low) | 100 | 4238 | 164240 | 480 | 0.29% [0.12%, 0.50%] | 0.55% | 26.93% | 3.11% |
| `F1_off_w0` | 100 | First hop, content | rate tertile 2 | 100 | 2808 | 171420 | 2774 | 1.62% [1.22%, 2.05%] | 0.55% | 28.11% | 17.98% |
| `F1_off_w0` | 100 | First hop, content | rate tertile 3 (high) | 100 | 3254 | 274160 | 12170 | 4.44% [4.01%, 4.87%] | 0.55% | 44.96% | 78.90% |
| `F1_off_w0` | 100 | Credential processor | all | 100 | 10300 | 518347 | 13132 | 2.53% [2.33%, 2.76%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Credential processor | rate tertile 1 (low) | 100 | 4238 | 139604 | 412 | 0.30% [0.13%, 0.52%] | 0.55% | 26.93% | 3.14% |
| `F1_off_w0` | 100 | Credential processor | rate tertile 2 | 100 | 2808 | 145707 | 2376 | 1.63% [1.22%, 2.04%] | 0.55% | 28.11% | 18.09% |
| `F1_off_w0` | 100 | Credential processor | rate tertile 3 (high) | 100 | 3254 | 233036 | 10344 | 4.44% [3.99%, 4.88%] | 0.55% | 44.96% | 78.77% |
| `F1_off_w0` | 100 | Validator | all | 100 | 10300 | 30491 | 824 | 2.70% [2.49%, 2.92%] | 0.59% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Validator | rate tertile 1 (low) | 100 | 4238 | 8212 | 54 | 0.66% [0.46%, 0.85%] | 0.59% | 26.93% | 6.55% |
| `F1_off_w0` | 100 | Validator | rate tertile 2 | 100 | 2808 | 8571 | 158 | 1.84% [1.49%, 2.21%] | 0.59% | 28.11% | 19.17% |
| `F1_off_w0` | 100 | Validator | rate tertile 3 (high) | 100 | 3254 | 13708 | 612 | 4.46% [4.06%, 4.93%] | 0.59% | 44.96% | 74.27% |
| `F1_off_w0` | 100 | Gatekeeper | all | 100 | 10300 | 91473 | 2307 | 2.52% [2.33%, 2.73%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Gatekeeper | rate tertile 1 (low) | 100 | 4238 | 24636 | 64 | 0.26% [0.10%, 0.45%] | 0.55% | 26.93% | 2.77% |
| `F1_off_w0` | 100 | Gatekeeper | rate tertile 2 | 100 | 2808 | 25713 | 427 | 1.66% [1.27%, 2.05%] | 0.55% | 28.11% | 18.51% |
| `F1_off_w0` | 100 | Gatekeeper | rate tertile 3 (high) | 100 | 3254 | 41124 | 1816 | 4.42% [4.00%, 4.84%] | 0.55% | 44.96% | 78.72% |
| `F1_off_w0` | 100 | Content server | all | 100 | 10300 | 60982 | 1863 | 3.05% [2.88%, 3.25%] | 0.56% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Content server | rate tertile 1 (low) | 100 | 4238 | 16424 | 119 | 0.72% [0.55%, 0.92%] | 0.56% | 26.93% | 6.39% |
| `F1_off_w0` | 100 | Content server | rate tertile 2 | 100 | 2808 | 17142 | 390 | 2.28% [1.87%, 2.69%] | 0.56% | 28.11% | 20.93% |
| `F1_off_w0` | 100 | Content server | rate tertile 3 (high) | 100 | 3254 | 27416 | 1354 | 4.94% [4.55%, 5.33%] | 0.56% | 44.96% | 72.68% |
| `F1_off_w0` | 100 | Combined | all | 100 | 10300 | 609820 | 15756 | 2.58% [2.39%, 2.78%] | 0.55% | 100.00% | 100.00% |
| `F1_off_w0` | 100 | Combined | rate tertile 1 (low) | 100 | 4238 | 164240 | 554 | 0.34% [0.18%, 0.54%] | 0.55% | 26.93% | 3.52% |
| `F1_off_w0` | 100 | Combined | rate tertile 2 | 100 | 2808 | 171420 | 2912 | 1.70% [1.31%, 2.08%] | 0.55% | 28.11% | 18.48% |
| `F1_off_w0` | 100 | Combined | rate tertile 3 (high) | 100 | 3254 | 274160 | 12290 | 4.48% [4.06%, 4.90%] | 0.55% | 44.96% | 78.00% |

### `F1_ctl_no_holds`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 100 | Passive observer | all | 100 | 10300 | 32376 | 2421 | 7.48% [4.40%, 11.45%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3651 | 1878 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | rate tertile 2 | 100 | 3485 | 6837 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3164 | 23661 | 2421 | 10.23% [6.15%, 15.72%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | Passive observer | sessions | 100 | 2057 | 9160 | 1847 | 20.16% [10.61%, 31.77%] | 0.50% | 28.29% | 76.29% |
| `F1_ctl_no_holds` | 100 | Passive observer | no sessions | 100 | 8243 | 23216 | 574 | 2.47% [1.33%, 3.82%] | 0.50% | 71.71% | 23.71% |
| `F1_ctl_no_holds` | 100 | First hop, credential | all | 100 | 10300 | 647520 | 48420 | 7.48% [4.54%, 11.61%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | First hop, credential | rate tertile 1 (low) | 100 | 3651 | 37560 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | First hop, credential | rate tertile 2 | 100 | 3485 | 136740 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | First hop, credential | rate tertile 3 (high) | 100 | 3164 | 473220 | 48420 | 10.23% [6.31%, 15.83%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | First hop, credential | sessions | 100 | 2057 | 183200 | 36940 | 20.16% [10.31%, 31.72%] | 0.50% | 28.29% | 76.29% |
| `F1_ctl_no_holds` | 100 | First hop, credential | no sessions | 100 | 8243 | 464320 | 11480 | 2.47% [1.29%, 3.73%] | 0.50% | 71.71% | 23.71% |
| `F1_ctl_no_holds` | 100 | First hop, content | all | 100 | 10300 | 647520 | 48420 | 7.48% [4.53%, 11.61%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | First hop, content | rate tertile 1 (low) | 100 | 3651 | 37560 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | First hop, content | rate tertile 2 | 100 | 3485 | 136740 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | First hop, content | rate tertile 3 (high) | 100 | 3164 | 473220 | 48420 | 10.23% [6.24%, 15.76%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | First hop, content | sessions | 100 | 2057 | 183200 | 36940 | 20.16% [10.86%, 31.27%] | 0.50% | 28.29% | 76.29% |
| `F1_ctl_no_holds` | 100 | First hop, content | no sessions | 100 | 8243 | 464320 | 11480 | 2.47% [1.26%, 3.86%] | 0.50% | 71.71% | 23.71% |
| `F1_ctl_no_holds` | 100 | Credential processor | all | 100 | 10300 | 550392 | 41157 | 7.48% [4.51%, 11.80%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Credential processor | rate tertile 1 (low) | 100 | 3651 | 31926 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | Credential processor | rate tertile 2 | 100 | 3485 | 116229 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | Credential processor | rate tertile 3 (high) | 100 | 3164 | 402237 | 41157 | 10.23% [6.27%, 15.96%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | Credential processor | sessions | 100 | 2057 | 155720 | 31399 | 20.16% [10.69%, 31.52%] | 0.50% | 28.29% | 76.29% |
| `F1_ctl_no_holds` | 100 | Credential processor | no sessions | 100 | 8243 | 394672 | 9758 | 2.47% [1.30%, 3.89%] | 0.50% | 71.71% | 23.71% |
| `F1_ctl_no_holds` | 100 | Validator | all | 100 | 10300 | 32376 | 2420 | 7.47% [4.49%, 11.60%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Validator | rate tertile 1 (low) | 100 | 3651 | 1878 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | Validator | rate tertile 2 | 100 | 3485 | 6837 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | Validator | rate tertile 3 (high) | 100 | 3164 | 23661 | 2420 | 10.23% [6.23%, 15.34%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | Validator | sessions | 100 | 2057 | 9160 | 1847 | 20.16% [10.76%, 31.79%] | 0.50% | 28.29% | 76.32% |
| `F1_ctl_no_holds` | 100 | Validator | no sessions | 100 | 8243 | 23216 | 573 | 2.47% [1.29%, 3.85%] | 0.50% | 71.71% | 23.68% |
| `F1_ctl_no_holds` | 100 | Gatekeeper | all | 100 | 10300 | 97128 | 7276 | 7.49% [4.70%, 11.90%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Gatekeeper | rate tertile 1 (low) | 100 | 3651 | 5634 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.51% | 5.80% | 0.00% |
| `F1_ctl_no_holds` | 100 | Gatekeeper | rate tertile 2 | 100 | 3485 | 20511 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 21.12% | 0.00% |
| `F1_ctl_no_holds` | 100 | Gatekeeper | rate tertile 3 (high) | 100 | 3164 | 70983 | 7276 | 10.25% [6.25%, 15.32%] | 0.50% | 73.08% | 100.00% |
| `F1_ctl_no_holds` | 100 | Gatekeeper | sessions | 100 | 2057 | 27480 | 5458 | 19.86% [10.25%, 30.48%] | 0.50% | 28.29% | 75.01% |
| `F1_ctl_no_holds` | 100 | Gatekeeper | no sessions | 100 | 8243 | 69648 | 1818 | 2.61% [1.38%, 3.98%] | 0.50% | 71.71% | 24.99% |
| `F1_ctl_no_holds` | 100 | Content server | all | 100 | 10300 | 64752 | 23393 | 36.13% [34.06%, 38.92%] | 32.46% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Content server | rate tertile 1 (low) | 100 | 3651 | 3756 | 1523 | 40.55% [37.37%, 43.57%] | 39.36% | 5.80% | 6.51% |
| `F1_ctl_no_holds` | 100 | Content server | rate tertile 2 | 100 | 3485 | 13674 | 4937 | 36.11% [33.77%, 38.50%] | 35.78% | 21.12% | 21.10% |
| `F1_ctl_no_holds` | 100 | Content server | rate tertile 3 (high) | 100 | 3164 | 47322 | 16933 | 35.78% [33.31%, 39.32%] | 30.95% | 73.08% | 72.38% |
| `F1_ctl_no_holds` | 100 | Content server | sessions | 100 | 2057 | 18320 | 7694 | 42.00% [36.84%, 49.56%] | 32.58% | 28.29% | 32.89% |
| `F1_ctl_no_holds` | 100 | Content server | no sessions | 100 | 8243 | 46432 | 15699 | 33.81% [32.23%, 35.62%] | 32.41% | 71.71% | 67.11% |
| `F1_ctl_no_holds` | 100 | Combined | all | 100 | 10300 | 647520 | 66984 | 10.34% [7.56%, 14.40%] | 3.70% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 100 | Combined | rate tertile 1 (low) | 100 | 3651 | 37560 | 1523 | 4.05% [3.75%, 4.36%] | 4.39% | 5.80% | 2.27% |
| `F1_ctl_no_holds` | 100 | Combined | rate tertile 2 | 100 | 3485 | 136740 | 4937 | 3.61% [3.39%, 3.85%] | 4.03% | 21.12% | 7.37% |
| `F1_ctl_no_holds` | 100 | Combined | rate tertile 3 (high) | 100 | 3164 | 473220 | 60524 | 12.79% [9.02%, 18.22%] | 3.55% | 73.08% | 90.36% |
| `F1_ctl_no_holds` | 100 | Combined | sessions | 100 | 2057 | 183200 | 40857 | 22.30% [13.36%, 33.63%] | 3.71% | 28.29% | 61.00% |
| `F1_ctl_no_holds` | 100 | Combined | no sessions | 100 | 8243 | 464320 | 26127 | 5.63% [4.51%, 7.03%] | 3.69% | 71.71% | 39.00% |

### `F1_ctl_first_relay_cred`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 100 | Passive observer | all | 100 | 10300 | 31197 | 1580 | 5.06% [3.85%, 6.42%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | rate tertile 1 (low) | 100 | 3772 | 2334 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | rate tertile 2 | 100 | 3306 | 6378 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | rate tertile 3 (high) | 100 | 3222 | 22485 | 1580 | 7.03% [5.29%, 8.91%] | 0.49% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | sessions | 100 | 2057 | 8413 | 976 | 11.60% [7.76%, 15.53%] | 0.49% | 26.97% | 61.77% |
| `F1_ctl_first_relay_cred` | 100 | Passive observer | no sessions | 100 | 8243 | 22784 | 604 | 2.65% [1.49%, 4.00%] | 0.49% | 73.03% | 38.23% |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | all | 100 | 10300 | 623940 | 31600 | 5.06% [3.80%, 6.38%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | rate tertile 1 (low) | 100 | 3772 | 46680 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | rate tertile 2 | 100 | 3306 | 127560 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | rate tertile 3 (high) | 100 | 3222 | 449700 | 31600 | 7.03% [5.30%, 9.04%] | 0.49% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | sessions | 100 | 2057 | 168260 | 19520 | 11.60% [7.77%, 15.61%] | 0.49% | 26.97% | 61.77% |
| `F1_ctl_first_relay_cred` | 100 | First hop, credential | no sessions | 100 | 8243 | 455680 | 12080 | 2.65% [1.50%, 3.97%] | 0.49% | 73.03% | 38.23% |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | all | 100 | 10300 | 623940 | 31600 | 5.06% [3.78%, 6.41%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | rate tertile 1 (low) | 100 | 3772 | 46680 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | rate tertile 2 | 100 | 3306 | 127560 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | rate tertile 3 (high) | 100 | 3222 | 449700 | 31600 | 7.03% [5.28%, 9.00%] | 0.49% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | sessions | 100 | 2057 | 168260 | 19520 | 11.60% [7.35%, 15.64%] | 0.49% | 26.97% | 61.77% |
| `F1_ctl_first_relay_cred` | 100 | First hop, content | no sessions | 100 | 8243 | 455680 | 12080 | 2.65% [1.49%, 4.07%] | 0.49% | 73.03% | 38.23% |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | all | 100 | 10300 | 530349 | 26862 | 5.06% [3.73%, 6.45%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | rate tertile 1 (low) | 100 | 3772 | 39678 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | rate tertile 2 | 100 | 3306 | 108426 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | rate tertile 3 (high) | 100 | 3222 | 382245 | 26862 | 7.03% [5.31%, 8.97%] | 0.49% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | sessions | 100 | 2057 | 143021 | 16592 | 11.60% [7.88%, 15.54%] | 0.49% | 26.97% | 61.77% |
| `F1_ctl_first_relay_cred` | 100 | Credential processor | no sessions | 100 | 8243 | 387328 | 10270 | 2.65% [1.44%, 3.96%] | 0.49% | 73.03% | 38.23% |
| `F1_ctl_first_relay_cred` | 100 | Validator | all | 100 | 10300 | 31197 | 1611 | 5.16% [3.85%, 6.50%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Validator | rate tertile 1 (low) | 100 | 3772 | 2334 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Validator | rate tertile 2 | 100 | 3306 | 6378 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.50% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Validator | rate tertile 3 (high) | 100 | 3222 | 22485 | 1611 | 7.16% [5.37%, 9.05%] | 0.50% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Validator | sessions | 100 | 2057 | 8413 | 992 | 11.79% [8.10%, 15.70%] | 0.50% | 26.97% | 61.58% |
| `F1_ctl_first_relay_cred` | 100 | Validator | no sessions | 100 | 8243 | 22784 | 619 | 2.72% [1.59%, 4.08%] | 0.50% | 73.03% | 38.42% |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | all | 100 | 10300 | 93591 | 4742 | 5.07% [3.78%, 6.47%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | rate tertile 1 (low) | 100 | 3772 | 7002 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.48% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | rate tertile 2 | 100 | 3306 | 19134 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 20.44% | 0.00% |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | rate tertile 3 (high) | 100 | 3222 | 67455 | 4742 | 7.03% [5.28%, 8.90%] | 0.49% | 72.07% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | sessions | 100 | 2057 | 25239 | 2928 | 11.60% [7.98%, 15.70%] | 0.49% | 26.97% | 61.75% |
| `F1_ctl_first_relay_cred` | 100 | Gatekeeper | no sessions | 100 | 8243 | 68352 | 1814 | 2.65% [1.48%, 4.10%] | 0.49% | 73.03% | 38.25% |
| `F1_ctl_first_relay_cred` | 100 | Content server | all | 100 | 10300 | 62394 | 4576 | 7.33% [6.08%, 8.74%] | 0.66% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Content server | rate tertile 1 (low) | 100 | 3772 | 4668 | 11 | 0.24% [0.04%, 0.51%], unstable | 0.70% | 7.48% | 0.24% |
| `F1_ctl_first_relay_cred` | 100 | Content server | rate tertile 2 | 100 | 3306 | 12756 | 43 | 0.34% [0.13%, 0.59%], unstable | 0.68% | 20.44% | 0.94% |
| `F1_ctl_first_relay_cred` | 100 | Content server | rate tertile 3 (high) | 100 | 3222 | 44970 | 4522 | 10.06% [8.25%, 11.96%] | 0.65% | 72.07% | 98.82% |
| `F1_ctl_first_relay_cred` | 100 | Content server | sessions | 100 | 2057 | 16826 | 2867 | 17.04% [13.00%, 21.10%] | 0.65% | 26.97% | 62.65% |
| `F1_ctl_first_relay_cred` | 100 | Content server | no sessions | 100 | 8243 | 45568 | 1709 | 3.75% [2.66%, 5.01%] | 0.66% | 73.03% | 37.35% |
| `F1_ctl_first_relay_cred` | 100 | Combined | all | 100 | 10300 | 623940 | 33009 | 5.29% [4.02%, 6.67%] | 0.50% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 100 | Combined | rate tertile 1 (low) | 100 | 3772 | 46680 | 12 | 0.03% [0.00%, 0.06%], unstable | 0.51% | 7.48% | 0.04% |
| `F1_ctl_first_relay_cred` | 100 | Combined | rate tertile 2 | 100 | 3306 | 127560 | 43 | 0.03% [0.01%, 0.06%], unstable | 0.51% | 20.44% | 0.13% |
| `F1_ctl_first_relay_cred` | 100 | Combined | rate tertile 3 (high) | 100 | 3222 | 449700 | 32954 | 7.33% [5.59%, 9.11%] | 0.50% | 72.07% | 99.83% |
| `F1_ctl_first_relay_cred` | 100 | Combined | sessions | 100 | 2057 | 168260 | 20420 | 12.14% [8.24%, 15.87%] | 0.50% | 26.97% | 61.86% |
| `F1_ctl_first_relay_cred` | 100 | Combined | no sessions | 100 | 8243 | 455680 | 12589 | 2.76% [1.63%, 4.09%] | 0.50% | 73.03% | 38.14% |

### `F1_ctl_first_relay_content`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_content` | 100 | Passive observer | all | 10 | 1030 | 3695 | 159 | 4.30% [1.75%, 7.83%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | rate tertile 1 (low) | 10 | 345 | 270 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | rate tertile 2 | 10 | 347 | 788 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | rate tertile 3 (high) | 10 | 338 | 2637 | 159 | 6.03% [2.46%, 11.37%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | sessions | 10 | 209 | 1010 | 95 | 9.41% [1.28%, 22.67%] | 0.49% | 27.33% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | Passive observer | no sessions | 10 | 821 | 2685 | 64 | 2.38% [0.00%, 4.93%] | 0.49% | 72.67% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | all | 10 | 1030 | 73900 | 3180 | 4.30% [1.81%, 7.89%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | rate tertile 1 (low) | 10 | 345 | 5400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | rate tertile 2 | 10 | 347 | 15760 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | rate tertile 3 (high) | 10 | 338 | 52740 | 3180 | 6.03% [2.49%, 11.07%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | sessions | 10 | 209 | 20200 | 1900 | 9.41% [1.41%, 22.28%] | 0.49% | 27.33% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | First hop, credential | no sessions | 10 | 821 | 53700 | 1280 | 2.38% [0.00%, 4.94%] | 0.49% | 72.67% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | First hop, content | all | 10 | 1030 | 73900 | 3180 | 4.30% [1.75%, 7.76%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, content | rate tertile 1 (low) | 10 | 345 | 5400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, content | rate tertile 2 | 10 | 347 | 15760 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, content | rate tertile 3 (high) | 10 | 338 | 52740 | 3180 | 6.03% [2.43%, 11.46%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | First hop, content | sessions | 10 | 209 | 20200 | 1900 | 9.41% [1.21%, 22.26%] | 0.49% | 27.33% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | First hop, content | no sessions | 10 | 821 | 53700 | 1280 | 2.38% [0.00%, 5.00%] | 0.49% | 72.67% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | Credential processor | all | 10 | 1030 | 62815 | 2703 | 4.30% [1.71%, 7.71%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Credential processor | rate tertile 1 (low) | 10 | 345 | 4590 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Credential processor | rate tertile 2 | 10 | 347 | 13396 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Credential processor | rate tertile 3 (high) | 10 | 338 | 44829 | 2703 | 6.03% [2.51%, 11.44%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Credential processor | sessions | 10 | 209 | 17170 | 1615 | 9.41% [1.27%, 23.13%] | 0.49% | 27.33% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | Credential processor | no sessions | 10 | 821 | 45645 | 1088 | 2.38% [0.32%, 4.93%] | 0.49% | 72.67% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | Validator | all | 10 | 1030 | 3695 | 156 | 4.22% [1.78%, 7.75%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Validator | rate tertile 1 (low) | 10 | 345 | 270 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Validator | rate tertile 2 | 10 | 347 | 788 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Validator | rate tertile 3 (high) | 10 | 338 | 2637 | 156 | 5.92% [2.41%, 10.94%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Validator | sessions | 10 | 209 | 1010 | 103 | 10.20% [2.68%, 22.36%] | 0.49% | 27.33% | 66.03% |
| `F1_ctl_first_relay_content` | 100 | Validator | no sessions | 10 | 821 | 2685 | 53 | 1.97% [0.13%, 4.59%] | 0.49% | 72.67% | 33.97% |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | all | 10 | 1030 | 11085 | 477 | 4.30% [1.73%, 7.98%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | rate tertile 1 (low) | 10 | 345 | 810 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | rate tertile 2 | 10 | 347 | 2364 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | rate tertile 3 (high) | 10 | 338 | 7911 | 477 | 6.03% [2.58%, 11.43%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | sessions | 10 | 209 | 3030 | 285 | 9.41% [1.35%, 22.87%] | 0.49% | 27.33% | 59.75% |
| `F1_ctl_first_relay_content` | 100 | Gatekeeper | no sessions | 10 | 821 | 8055 | 192 | 2.38% [0.00%, 5.11%] | 0.49% | 72.67% | 40.25% |
| `F1_ctl_first_relay_content` | 100 | Content server | all | 10 | 1030 | 7390 | 356 | 4.82% [2.10%, 8.19%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | rate tertile 1 (low) | 10 | 345 | 540 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | rate tertile 2 | 10 | 347 | 1576 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | rate tertile 3 (high) | 10 | 338 | 5274 | 356 | 6.75% [3.02%, 11.86%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Content server | sessions | 10 | 209 | 2020 | 215 | 10.64% [2.69%, 23.22%] | 0.49% | 27.33% | 60.39% |
| `F1_ctl_first_relay_content` | 100 | Content server | no sessions | 10 | 821 | 5370 | 141 | 2.63% [0.56%, 5.08%] | 0.49% | 72.67% | 39.61% |
| `F1_ctl_first_relay_content` | 100 | Combined | all | 10 | 1030 | 73900 | 3218 | 4.35% [1.82%, 7.82%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Combined | rate tertile 1 (low) | 10 | 345 | 5400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Combined | rate tertile 2 | 10 | 347 | 15760 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_content` | 100 | Combined | rate tertile 3 (high) | 10 | 338 | 52740 | 3218 | 6.10% [2.53%, 11.77%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_content` | 100 | Combined | sessions | 10 | 209 | 20200 | 1925 | 9.53% [1.49%, 23.14%] | 0.49% | 27.33% | 59.82% |
| `F1_ctl_first_relay_content` | 100 | Combined | no sessions | 10 | 821 | 53700 | 1293 | 2.41% [0.08%, 5.02%] | 0.49% | 72.67% | 40.18% |

### `F1_ctl_first_relay_f`, R = 100

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_f` | 100 | Passive observer | all | 10 | 1030 | 3695 | 164 | 4.44% [1.94%, 7.92%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | rate tertile 1 (low) | 10 | 345 | 270 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | rate tertile 2 | 10 | 347 | 788 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | rate tertile 3 (high) | 10 | 338 | 2637 | 164 | 6.22% [2.67%, 11.66%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | sessions | 10 | 209 | 1010 | 97 | 9.60% [1.56%, 22.18%] | 0.49% | 27.33% | 59.15% |
| `F1_ctl_first_relay_f` | 100 | Passive observer | no sessions | 10 | 821 | 2685 | 67 | 2.50% [0.35%, 5.22%] | 0.49% | 72.67% | 40.85% |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | all | 10 | 1030 | 73900 | 3258 | 4.41% [1.86%, 7.99%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | rate tertile 1 (low) | 10 | 345 | 5400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | rate tertile 2 | 10 | 347 | 15760 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | rate tertile 3 (high) | 10 | 338 | 52740 | 3258 | 6.18% [2.61%, 11.43%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | sessions | 10 | 209 | 20200 | 1940 | 9.60% [1.50%, 22.51%] | 0.49% | 27.33% | 59.55% |
| `F1_ctl_first_relay_f` | 100 | First hop, credential | no sessions | 10 | 821 | 53700 | 1318 | 2.45% [0.08%, 5.15%] | 0.49% | 72.67% | 40.45% |
| `F1_ctl_first_relay_f` | 100 | First hop, content | all | 10 | 1030 | 73900 | 3258 | 4.41% [1.94%, 7.99%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, content | rate tertile 1 (low) | 10 | 345 | 5400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, content | rate tertile 2 | 10 | 347 | 15760 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, content | rate tertile 3 (high) | 10 | 338 | 52740 | 3258 | 6.18% [2.74%, 11.61%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | First hop, content | sessions | 10 | 209 | 20200 | 1940 | 9.60% [1.52%, 22.40%] | 0.49% | 27.33% | 59.55% |
| `F1_ctl_first_relay_f` | 100 | First hop, content | no sessions | 10 | 821 | 53700 | 1318 | 2.45% [0.14%, 5.07%] | 0.49% | 72.67% | 40.45% |
| `F1_ctl_first_relay_f` | 100 | Credential processor | all | 10 | 1030 | 62815 | 2770 | 4.41% [1.83%, 7.88%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Credential processor | rate tertile 1 (low) | 10 | 345 | 4590 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Credential processor | rate tertile 2 | 10 | 347 | 13396 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Credential processor | rate tertile 3 (high) | 10 | 338 | 44829 | 2770 | 6.18% [2.42%, 11.42%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Credential processor | sessions | 10 | 209 | 17170 | 1649 | 9.60% [1.78%, 22.76%] | 0.49% | 27.33% | 59.53% |
| `F1_ctl_first_relay_f` | 100 | Credential processor | no sessions | 10 | 821 | 45645 | 1121 | 2.46% [0.11%, 5.13%] | 0.49% | 72.67% | 40.47% |
| `F1_ctl_first_relay_f` | 100 | Validator | all | 10 | 1030 | 3695 | 165 | 4.47% [1.53%, 8.48%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Validator | rate tertile 1 (low) | 10 | 345 | 270 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Validator | rate tertile 2 | 10 | 347 | 788 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Validator | rate tertile 3 (high) | 10 | 338 | 2637 | 165 | 6.26% [2.44%, 11.91%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Validator | sessions | 10 | 209 | 1010 | 108 | 10.69% [2.30%, 23.31%] | 0.49% | 27.33% | 65.45% |
| `F1_ctl_first_relay_f` | 100 | Validator | no sessions | 10 | 821 | 2685 | 57 | 2.12% [0.39%, 4.43%] | 0.49% | 72.67% | 34.55% |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | all | 10 | 1030 | 11085 | 492 | 4.44% [1.86%, 8.00%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | rate tertile 1 (low) | 10 | 345 | 810 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | rate tertile 2 | 10 | 347 | 2364 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | rate tertile 3 (high) | 10 | 338 | 7911 | 492 | 6.22% [2.53%, 11.51%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | sessions | 10 | 209 | 3030 | 297 | 9.80% [1.73%, 21.94%] | 0.49% | 27.33% | 60.37% |
| `F1_ctl_first_relay_f` | 100 | Gatekeeper | no sessions | 10 | 821 | 8055 | 195 | 2.42% [0.00%, 4.88%] | 0.49% | 72.67% | 39.63% |
| `F1_ctl_first_relay_f` | 100 | Content server | all | 10 | 1030 | 7390 | 431 | 5.83% [3.30%, 8.97%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | rate tertile 1 (low) | 10 | 345 | 540 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | rate tertile 2 | 10 | 347 | 1576 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | rate tertile 3 (high) | 10 | 338 | 5274 | 431 | 8.17% [4.58%, 13.06%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Content server | sessions | 10 | 209 | 2020 | 293 | 14.50% [6.86%, 24.50%] | 0.49% | 27.33% | 67.98% |
| `F1_ctl_first_relay_f` | 100 | Content server | no sessions | 10 | 821 | 5370 | 138 | 2.57% [0.73%, 4.89%] | 0.49% | 72.67% | 32.02% |
| `F1_ctl_first_relay_f` | 100 | Combined | all | 10 | 1030 | 73900 | 3364 | 4.55% [2.08%, 8.20%] | 0.49% | 100.00% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Combined | rate tertile 1 (low) | 10 | 345 | 5400 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 7.31% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Combined | rate tertile 2 | 10 | 347 | 15760 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.49% | 21.33% | 0.00% |
| `F1_ctl_first_relay_f` | 100 | Combined | rate tertile 3 (high) | 10 | 338 | 52740 | 3364 | 6.38% [2.86%, 11.58%] | 0.49% | 71.37% | 100.00% |
| `F1_ctl_first_relay_f` | 100 | Combined | sessions | 10 | 209 | 20200 | 2046 | 10.13% [2.25%, 22.72%] | 0.49% | 27.33% | 60.82% |
| `F1_ctl_first_relay_f` | 100 | Combined | no sessions | 10 | 821 | 53700 | 1318 | 2.45% [0.34%, 4.91%] | 0.49% | 72.67% | 39.18% |

### `F1_main`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_main` | 300 | Passive observer | all | 100 | 30800 | 100041 | 3131 | 3.13% [2.47%, 3.84%] | 0.24% | 100.00% | 100.00% |
| `F1_main` | 300 | Passive observer | rate tertile 1 (low) | 100 | 10515 | 6554 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | Passive observer | rate tertile 2 | 100 | 10028 | 20169 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | Passive observer | rate tertile 3 (high) | 100 | 10257 | 73318 | 3131 | 4.27% [3.38%, 5.24%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | Passive observer | sessions | 100 | 6195 | 25736 | 2367 | 9.20% [6.73%, 11.65%] | 0.24% | 25.73% | 75.60% |
| `F1_main` | 300 | Passive observer | no sessions | 100 | 24605 | 74305 | 764 | 1.03% [0.61%, 1.49%] | 0.24% | 74.27% | 24.40% |
| `F1_main` | 300 | First hop, credential | all | 100 | 30800 | 2000820 | 62609 | 3.13% [2.46%, 3.86%] | 0.24% | 100.00% | 100.00% |
| `F1_main` | 300 | First hop, credential | rate tertile 1 (low) | 100 | 10515 | 131080 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | First hop, credential | rate tertile 2 | 100 | 10028 | 403380 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | First hop, credential | rate tertile 3 (high) | 100 | 10257 | 1466360 | 62609 | 4.27% [3.31%, 5.23%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | First hop, credential | sessions | 100 | 6195 | 514720 | 47323 | 9.19% [6.76%, 11.51%] | 0.24% | 25.73% | 75.58% |
| `F1_main` | 300 | First hop, credential | no sessions | 100 | 24605 | 1486100 | 15286 | 1.03% [0.60%, 1.51%] | 0.24% | 74.27% | 24.42% |
| `F1_main` | 300 | First hop, content | all | 100 | 30800 | 2000820 | 62609 | 3.13% [2.45%, 3.88%] | 0.24% | 100.00% | 100.00% |
| `F1_main` | 300 | First hop, content | rate tertile 1 (low) | 100 | 10515 | 131080 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | First hop, content | rate tertile 2 | 100 | 10028 | 403380 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | First hop, content | rate tertile 3 (high) | 100 | 10257 | 1466360 | 62609 | 4.27% [3.41%, 5.20%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | First hop, content | sessions | 100 | 6195 | 514720 | 47323 | 9.19% [6.68%, 11.66%] | 0.24% | 25.73% | 75.58% |
| `F1_main` | 300 | First hop, content | no sessions | 100 | 24605 | 1486100 | 15286 | 1.03% [0.60%, 1.49%] | 0.24% | 74.27% | 24.42% |
| `F1_main` | 300 | Credential processor | all | 100 | 30800 | 1700697 | 53220 | 3.13% [2.45%, 3.81%] | 0.24% | 100.00% | 100.00% |
| `F1_main` | 300 | Credential processor | rate tertile 1 (low) | 100 | 10515 | 111418 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | Credential processor | rate tertile 2 | 100 | 10028 | 342873 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | Credential processor | rate tertile 3 (high) | 100 | 10257 | 1246406 | 53220 | 4.27% [3.42%, 5.24%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | Credential processor | sessions | 100 | 6195 | 437512 | 40232 | 9.20% [6.84%, 11.73%] | 0.24% | 25.73% | 75.60% |
| `F1_main` | 300 | Credential processor | no sessions | 100 | 24605 | 1263185 | 12988 | 1.03% [0.62%, 1.51%] | 0.24% | 74.27% | 24.40% |
| `F1_main` | 300 | Validator | all | 100 | 30800 | 100041 | 3186 | 3.18% [2.53%, 3.92%] | 0.25% | 100.00% | 100.00% |
| `F1_main` | 300 | Validator | rate tertile 1 (low) | 100 | 10515 | 6554 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 6.55% | 0.00% |
| `F1_main` | 300 | Validator | rate tertile 2 | 100 | 10028 | 20169 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 20.16% | 0.00% |
| `F1_main` | 300 | Validator | rate tertile 3 (high) | 100 | 10257 | 73318 | 3186 | 4.35% [3.48%, 5.27%] | 0.25% | 73.29% | 100.00% |
| `F1_main` | 300 | Validator | sessions | 100 | 6195 | 25736 | 2416 | 9.39% [7.07%, 11.85%] | 0.25% | 25.73% | 75.83% |
| `F1_main` | 300 | Validator | no sessions | 100 | 24605 | 74305 | 770 | 1.04% [0.62%, 1.50%] | 0.25% | 74.27% | 24.17% |
| `F1_main` | 300 | Gatekeeper | all | 100 | 30800 | 300123 | 9390 | 3.13% [2.49%, 3.82%] | 0.24% | 100.00% | 100.00% |
| `F1_main` | 300 | Gatekeeper | rate tertile 1 (low) | 100 | 10515 | 19662 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.55% | 0.00% |
| `F1_main` | 300 | Gatekeeper | rate tertile 2 | 100 | 10028 | 60507 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 20.16% | 0.00% |
| `F1_main` | 300 | Gatekeeper | rate tertile 3 (high) | 100 | 10257 | 219954 | 9390 | 4.27% [3.38%, 5.25%] | 0.24% | 73.29% | 100.00% |
| `F1_main` | 300 | Gatekeeper | sessions | 100 | 6195 | 77208 | 7098 | 9.19% [6.79%, 11.73%] | 0.24% | 25.73% | 75.59% |
| `F1_main` | 300 | Gatekeeper | no sessions | 100 | 24605 | 222915 | 2292 | 1.03% [0.62%, 1.53%] | 0.24% | 74.27% | 24.41% |
| `F1_main` | 300 | Content server | all | 100 | 30800 | 200082 | 8453 | 4.22% [3.60%, 4.92%] | 0.27% | 100.00% | 100.00% |
| `F1_main` | 300 | Content server | rate tertile 1 (low) | 100 | 10515 | 13108 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.28% | 6.55% | 0.00% |
| `F1_main` | 300 | Content server | rate tertile 2 | 100 | 10028 | 40338 | 41 | 0.10% [0.04%, 0.18%], unstable | 0.27% | 20.16% | 0.49% |
| `F1_main` | 300 | Content server | rate tertile 3 (high) | 100 | 10257 | 146636 | 8412 | 5.74% [4.89%, 6.70%] | 0.27% | 73.29% | 99.51% |
| `F1_main` | 300 | Content server | sessions | 100 | 6195 | 51472 | 6630 | 12.88% [10.65%, 15.16%] | 0.27% | 25.73% | 78.43% |
| `F1_main` | 300 | Content server | no sessions | 100 | 24605 | 148610 | 1823 | 1.23% [0.89%, 1.62%] | 0.27% | 74.27% | 21.57% |
| `F1_main` | 300 | Combined | all | 100 | 30800 | 2000820 | 64793 | 3.24% [2.60%, 3.95%] | 0.25% | 100.00% | 100.00% |
| `F1_main` | 300 | Combined | rate tertile 1 (low) | 100 | 10515 | 131080 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 6.55% | 0.00% |
| `F1_main` | 300 | Combined | rate tertile 2 | 100 | 10028 | 403380 | 41 | 0.01% [0.00%, 0.02%], unstable | 0.25% | 20.16% | 0.06% |
| `F1_main` | 300 | Combined | rate tertile 3 (high) | 100 | 10257 | 1466360 | 64752 | 4.42% [3.51%, 5.40%] | 0.25% | 73.29% | 99.94% |
| `F1_main` | 300 | Combined | sessions | 100 | 6195 | 514720 | 49214 | 9.56% [7.26%, 12.07%] | 0.25% | 25.73% | 75.96% |
| `F1_main` | 300 | Combined | no sessions | 100 | 24605 | 1486100 | 15579 | 1.05% [0.64%, 1.52%] | 0.25% | 74.27% | 24.04% |

### `F1_off_mixed`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_mixed` | 300 | Passive observer | all | 100 | 30800 | 100215 | 5359 | 5.35% [4.43%, 6.58%] | 0.33% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Passive observer | rate tertile 1 (low) | 100 | 12433 | 7955 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | Passive observer | rate tertile 2 | 100 | 9205 | 21115 | 8 | 0.04% [0.00%, 0.08%], unstable | 0.35% | 21.07% | 0.15% |
| `F1_off_mixed` | 300 | Passive observer | rate tertile 3 (high) | 100 | 9162 | 71145 | 5351 | 7.52% [6.21%, 9.27%] | 0.33% | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | Passive observer | sessions | 100 | 6195 | 26733 | 4380 | 16.38% [13.23%, 20.46%] | 0.34% | 26.68% | 81.73% |
| `F1_off_mixed` | 300 | Passive observer | no sessions | 100 | 24605 | 73482 | 979 | 1.33% [0.95%, 1.77%] | 0.33% | 73.32% | 18.27% |
| `F1_off_mixed` | 300 | First hop, credential | all | 100 | 30800 | 2004300 | 107209 | 5.35% [4.46%, 6.58%] | 0.33% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | First hop, credential | rate tertile 1 (low) | 100 | 12433 | 159100 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | First hop, credential | rate tertile 2 | 100 | 9205 | 422300 | 160 | 0.04% [0.01%, 0.08%] | 0.35% | 21.07% | 0.15% |
| `F1_off_mixed` | 300 | First hop, credential | rate tertile 3 (high) | 100 | 9162 | 1422900 | 107049 | 7.52% [6.29%, 9.38%] | 0.33% | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | First hop, credential | sessions | 100 | 6195 | 534660 | 87600 | 16.38% [13.16%, 20.40%] | 0.34% | 26.68% | 81.71% |
| `F1_off_mixed` | 300 | First hop, credential | no sessions | 100 | 24605 | 1469640 | 19609 | 1.33% [0.99%, 1.77%] | 0.33% | 73.32% | 18.29% |
| `F1_off_mixed` | 300 | First hop, content | all | 100 | 30800 | 2004300 | 107209 | 5.35% [4.40%, 6.58%] | 0.33% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | First hop, content | rate tertile 1 (low) | 100 | 12433 | 159100 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | First hop, content | rate tertile 2 | 100 | 9205 | 422300 | 160 | 0.04% [0.01%, 0.08%] | 0.35% | 21.07% | 0.15% |
| `F1_off_mixed` | 300 | First hop, content | rate tertile 3 (high) | 100 | 9162 | 1422900 | 107049 | 7.52% [6.26%, 9.13%] | 0.33% | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | First hop, content | sessions | 100 | 6195 | 534660 | 87600 | 16.38% [13.18%, 20.40%] | 0.34% | 26.68% | 81.71% |
| `F1_off_mixed` | 300 | First hop, content | no sessions | 100 | 24605 | 1469640 | 19609 | 1.33% [0.95%, 1.76%] | 0.33% | 73.32% | 18.29% |
| `F1_off_mixed` | 300 | Credential processor | all | 100 | 30800 | 1703655 | 91138 | 5.35% [4.44%, 6.61%] | 0.33% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Credential processor | rate tertile 1 (low) | 100 | 12433 | 135235 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | Credential processor | rate tertile 2 | 100 | 9205 | 358955 | 142 | 0.04% [0.00%, 0.08%] | 0.35% | 21.07% | 0.16% |
| `F1_off_mixed` | 300 | Credential processor | rate tertile 3 (high) | 100 | 9162 | 1209465 | 90996 | 7.52% [6.27%, 9.26%] | 0.33% | 70.99% | 99.84% |
| `F1_off_mixed` | 300 | Credential processor | sessions | 100 | 6195 | 454461 | 74507 | 16.39% [13.18%, 20.53%] | 0.34% | 26.68% | 81.75% |
| `F1_off_mixed` | 300 | Credential processor | no sessions | 100 | 24605 | 1249194 | 16631 | 1.33% [0.97%, 1.77%] | 0.33% | 73.32% | 18.25% |
| `F1_off_mixed` | 300 | Validator | all | 100 | 30800 | 100215 | 5386 | 5.37% [4.49%, 6.60%] | 0.36% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Validator | rate tertile 1 (low) | 100 | 12433 | 7955 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.41% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | Validator | rate tertile 2 | 100 | 9205 | 21115 | 13 | 0.06% [0.01%, 0.12%], unstable | 0.38% | 21.07% | 0.24% |
| `F1_off_mixed` | 300 | Validator | rate tertile 3 (high) | 100 | 9162 | 71145 | 5373 | 7.55% [6.29%, 9.23%] | 0.35% | 70.99% | 99.76% |
| `F1_off_mixed` | 300 | Validator | sessions | 100 | 6195 | 26733 | 4327 | 16.19% [12.84%, 20.21%] | 0.37% | 26.68% | 80.34% |
| `F1_off_mixed` | 300 | Validator | no sessions | 100 | 24605 | 73482 | 1059 | 1.44% [1.11%, 1.86%] | 0.36% | 73.32% | 19.66% |
| `F1_off_mixed` | 300 | Gatekeeper | all | 100 | 30800 | 300645 | 16079 | 5.35% [4.49%, 6.58%] | 0.33% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Gatekeeper | rate tertile 1 (low) | 100 | 12433 | 23865 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.37% | 7.94% | 0.00% |
| `F1_off_mixed` | 300 | Gatekeeper | rate tertile 2 | 100 | 9205 | 63345 | 24 | 0.04% [0.01%, 0.08%], unstable | 0.35% | 21.07% | 0.15% |
| `F1_off_mixed` | 300 | Gatekeeper | rate tertile 3 (high) | 100 | 9162 | 213435 | 16055 | 7.52% [6.19%, 9.24%] | 0.33% | 70.99% | 99.85% |
| `F1_off_mixed` | 300 | Gatekeeper | sessions | 100 | 6195 | 80199 | 13101 | 16.34% [13.07%, 20.55%] | 0.34% | 26.68% | 81.48% |
| `F1_off_mixed` | 300 | Gatekeeper | no sessions | 100 | 24605 | 220446 | 2978 | 1.35% [1.00%, 1.76%] | 0.33% | 73.32% | 18.52% |
| `F1_off_mixed` | 300 | Content server | all | 100 | 30800 | 200430 | 11104 | 5.54% [4.63%, 6.71%] | 0.35% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Content server | rate tertile 1 (low) | 100 | 12433 | 15910 | 7 | 0.04% [0.00%, 0.12%], unstable | 0.39% | 7.94% | 0.06% |
| `F1_off_mixed` | 300 | Content server | rate tertile 2 | 100 | 9205 | 42230 | 31 | 0.07% [0.03%, 0.13%], unstable | 0.36% | 21.07% | 0.28% |
| `F1_off_mixed` | 300 | Content server | rate tertile 3 (high) | 100 | 9162 | 142290 | 11066 | 7.78% [6.54%, 9.60%] | 0.34% | 70.99% | 99.66% |
| `F1_off_mixed` | 300 | Content server | sessions | 100 | 6195 | 53466 | 8943 | 16.73% [13.49%, 20.52%] | 0.35% | 26.68% | 80.54% |
| `F1_off_mixed` | 300 | Content server | no sessions | 100 | 24605 | 146964 | 2161 | 1.47% [1.12%, 1.89%] | 0.35% | 73.32% | 19.46% |
| `F1_off_mixed` | 300 | Combined | all | 100 | 30800 | 2004300 | 107612 | 5.37% [4.48%, 6.57%] | 0.34% | 100.00% | 100.00% |
| `F1_off_mixed` | 300 | Combined | rate tertile 1 (low) | 100 | 12433 | 159100 | 7 | 0.00% [0.00%, 0.01%], unstable | 0.37% | 7.94% | 0.01% |
| `F1_off_mixed` | 300 | Combined | rate tertile 2 | 100 | 9205 | 422300 | 175 | 0.04% [0.01%, 0.09%] | 0.35% | 21.07% | 0.16% |
| `F1_off_mixed` | 300 | Combined | rate tertile 3 (high) | 100 | 9162 | 1422900 | 107430 | 7.55% [6.26%, 9.32%] | 0.33% | 70.99% | 99.83% |
| `F1_off_mixed` | 300 | Combined | sessions | 100 | 6195 | 534660 | 87765 | 16.42% [13.07%, 20.46%] | 0.34% | 26.68% | 81.56% |
| `F1_off_mixed` | 300 | Combined | no sessions | 100 | 24605 | 1469640 | 19847 | 1.35% [0.98%, 1.79%] | 0.33% | 73.32% | 18.44% |

### `F1_w0_bridge`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_w0_bridge` | 300 | Passive observer | all | 100 | 30800 | 92641 | 640 | 0.69% [0.60%, 0.77%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Passive observer | rate tertile 1 (low) | 100 | 10277 | 21899 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 23.64% | 0.00% |
| `F1_w0_bridge` | 300 | Passive observer | rate tertile 2 | 100 | 12839 | 39484 | 99 | 0.25% [0.12%, 0.39%] | 0.24% | 42.62% | 15.47% |
| `F1_w0_bridge` | 300 | Passive observer | rate tertile 3 (high) | 100 | 7684 | 31258 | 541 | 1.73% [1.47%, 2.01%] | 0.24% | 33.74% | 84.53% |
| `F1_w0_bridge` | 300 | First hop, credential | all | 100 | 30800 | 1852820 | 12881 | 0.70% [0.61%, 0.78%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | First hop, credential | rate tertile 1 (low) | 100 | 10277 | 437980 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 23.64% | 0.00% |
| `F1_w0_bridge` | 300 | First hop, credential | rate tertile 2 | 100 | 12839 | 789680 | 2076 | 0.26% [0.13%, 0.41%] | 0.24% | 42.62% | 16.12% |
| `F1_w0_bridge` | 300 | First hop, credential | rate tertile 3 (high) | 100 | 7684 | 625160 | 10805 | 1.73% [1.46%, 1.98%] | 0.24% | 33.74% | 83.88% |
| `F1_w0_bridge` | 300 | First hop, content | all | 100 | 30800 | 1852820 | 12881 | 0.70% [0.61%, 0.78%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | First hop, content | rate tertile 1 (low) | 100 | 10277 | 437980 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 23.64% | 0.00% |
| `F1_w0_bridge` | 300 | First hop, content | rate tertile 2 | 100 | 12839 | 789680 | 2076 | 0.26% [0.13%, 0.42%] | 0.24% | 42.62% | 16.12% |
| `F1_w0_bridge` | 300 | First hop, content | rate tertile 3 (high) | 100 | 7684 | 625160 | 10805 | 1.73% [1.47%, 1.99%] | 0.24% | 33.74% | 83.88% |
| `F1_w0_bridge` | 300 | Credential processor | all | 100 | 30800 | 1574897 | 10888 | 0.69% [0.61%, 0.77%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Credential processor | rate tertile 1 (low) | 100 | 10277 | 372283 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 23.64% | 0.00% |
| `F1_w0_bridge` | 300 | Credential processor | rate tertile 2 | 100 | 12839 | 671228 | 1715 | 0.26% [0.13%, 0.40%] | 0.24% | 42.62% | 15.75% |
| `F1_w0_bridge` | 300 | Credential processor | rate tertile 3 (high) | 100 | 7684 | 531386 | 9173 | 1.73% [1.46%, 1.99%] | 0.24% | 33.74% | 84.25% |
| `F1_w0_bridge` | 300 | Validator | all | 100 | 30800 | 92641 | 656 | 0.71% [0.63%, 0.78%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Validator | rate tertile 1 (low) | 100 | 10277 | 21899 | 7 | 0.03% [0.00%, 0.10%], unstable | 0.24% | 23.64% | 1.07% |
| `F1_w0_bridge` | 300 | Validator | rate tertile 2 | 100 | 12839 | 39484 | 97 | 0.25% [0.12%, 0.39%] | 0.24% | 42.62% | 14.79% |
| `F1_w0_bridge` | 300 | Validator | rate tertile 3 (high) | 100 | 7684 | 31258 | 552 | 1.77% [1.51%, 2.01%] | 0.24% | 33.74% | 84.15% |
| `F1_w0_bridge` | 300 | Gatekeeper | all | 100 | 30800 | 277923 | 1923 | 0.69% [0.61%, 0.78%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Gatekeeper | rate tertile 1 (low) | 100 | 10277 | 65697 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 23.64% | 0.00% |
| `F1_w0_bridge` | 300 | Gatekeeper | rate tertile 2 | 100 | 12839 | 118452 | 297 | 0.25% [0.12%, 0.40%] | 0.24% | 42.62% | 15.44% |
| `F1_w0_bridge` | 300 | Gatekeeper | rate tertile 3 (high) | 100 | 7684 | 93774 | 1626 | 1.73% [1.47%, 2.01%] | 0.24% | 33.74% | 84.56% |
| `F1_w0_bridge` | 300 | Content server | all | 100 | 30800 | 185282 | 2447 | 1.32% [1.25%, 1.39%] | 0.26% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Content server | rate tertile 1 (low) | 100 | 10277 | 43798 | 161 | 0.37% [0.27%, 0.47%] | 0.26% | 23.64% | 6.58% |
| `F1_w0_bridge` | 300 | Content server | rate tertile 2 | 100 | 12839 | 78968 | 724 | 0.92% [0.81%, 1.03%] | 0.26% | 42.62% | 29.59% |
| `F1_w0_bridge` | 300 | Content server | rate tertile 3 (high) | 100 | 7684 | 62516 | 1562 | 2.50% [2.30%, 2.71%] | 0.26% | 33.74% | 63.83% |
| `F1_w0_bridge` | 300 | Combined | all | 100 | 30800 | 1852820 | 14030 | 0.76% [0.68%, 0.84%] | 0.24% | 100.00% | 100.00% |
| `F1_w0_bridge` | 300 | Combined | rate tertile 1 (low) | 100 | 10277 | 437980 | 164 | 0.04% [0.03%, 0.05%] | 0.24% | 23.64% | 1.17% |
| `F1_w0_bridge` | 300 | Combined | rate tertile 2 | 100 | 12839 | 789680 | 2595 | 0.33% [0.21%, 0.46%] | 0.24% | 42.62% | 18.50% |
| `F1_w0_bridge` | 300 | Combined | rate tertile 3 (high) | 100 | 7684 | 625160 | 11271 | 1.80% [1.56%, 2.05%] | 0.24% | 33.74% | 80.33% |

### `F1_off_w0`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_off_w0` | 300 | Passive observer | all | 100 | 30800 | 92384 | 1232 | 1.33% [1.27%, 1.40%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Passive observer | rate tertile 1 (low) | 100 | 12211 | 23713 | 31 | 0.13% [0.07%, 0.21%], unstable | 0.27% | 25.67% | 2.52% |
| `F1_off_w0` | 300 | Passive observer | rate tertile 2 | 100 | 8658 | 26368 | 153 | 0.58% [0.46%, 0.72%] | 0.27% | 28.54% | 12.42% |
| `F1_off_w0` | 300 | Passive observer | rate tertile 3 (high) | 100 | 9931 | 42303 | 1048 | 2.48% [2.32%, 2.64%] | 0.27% | 45.79% | 85.06% |
| `F1_off_w0` | 300 | First hop, credential | all | 100 | 30800 | 1847680 | 24663 | 1.33% [1.26%, 1.40%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | First hop, credential | rate tertile 1 (low) | 100 | 12211 | 474260 | 625 | 0.13% [0.07%, 0.21%] | 0.27% | 25.67% | 2.53% |
| `F1_off_w0` | 300 | First hop, credential | rate tertile 2 | 100 | 8658 | 527360 | 3189 | 0.60% [0.48%, 0.74%] | 0.27% | 28.54% | 12.93% |
| `F1_off_w0` | 300 | First hop, credential | rate tertile 3 (high) | 100 | 9931 | 846060 | 20849 | 2.46% [2.32%, 2.62%] | 0.27% | 45.79% | 84.54% |
| `F1_off_w0` | 300 | First hop, content | all | 100 | 30800 | 1847680 | 24663 | 1.33% [1.26%, 1.41%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | First hop, content | rate tertile 1 (low) | 100 | 12211 | 474260 | 625 | 0.13% [0.07%, 0.21%] | 0.27% | 25.67% | 2.53% |
| `F1_off_w0` | 300 | First hop, content | rate tertile 2 | 100 | 8658 | 527360 | 3189 | 0.60% [0.48%, 0.74%] | 0.27% | 28.54% | 12.93% |
| `F1_off_w0` | 300 | First hop, content | rate tertile 3 (high) | 100 | 9931 | 846060 | 20849 | 2.46% [2.31%, 2.62%] | 0.27% | 45.79% | 84.54% |
| `F1_off_w0` | 300 | Credential processor | all | 100 | 30800 | 1570528 | 20929 | 1.33% [1.26%, 1.40%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Credential processor | rate tertile 1 (low) | 100 | 12211 | 403121 | 527 | 0.13% [0.06%, 0.21%] | 0.27% | 25.67% | 2.52% |
| `F1_off_w0` | 300 | Credential processor | rate tertile 2 | 100 | 8658 | 448256 | 2646 | 0.59% [0.46%, 0.73%] | 0.27% | 28.54% | 12.64% |
| `F1_off_w0` | 300 | Credential processor | rate tertile 3 (high) | 100 | 9931 | 719151 | 17756 | 2.47% [2.31%, 2.63%] | 0.27% | 45.79% | 84.84% |
| `F1_off_w0` | 300 | Validator | all | 100 | 30800 | 92384 | 1448 | 1.57% [1.49%, 1.64%] | 0.30% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Validator | rate tertile 1 (low) | 100 | 12211 | 23713 | 82 | 0.35% [0.26%, 0.44%] | 0.30% | 25.67% | 5.66% |
| `F1_off_w0` | 300 | Validator | rate tertile 2 | 100 | 8658 | 26368 | 262 | 0.99% [0.85%, 1.13%] | 0.30% | 28.54% | 18.09% |
| `F1_off_w0` | 300 | Validator | rate tertile 3 (high) | 100 | 9931 | 42303 | 1104 | 2.61% [2.46%, 2.76%] | 0.30% | 45.79% | 76.24% |
| `F1_off_w0` | 300 | Gatekeeper | all | 100 | 30800 | 277152 | 3750 | 1.35% [1.28%, 1.43%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Gatekeeper | rate tertile 1 (low) | 100 | 12211 | 71139 | 93 | 0.13% [0.07%, 0.20%] | 0.27% | 25.67% | 2.48% |
| `F1_off_w0` | 300 | Gatekeeper | rate tertile 2 | 100 | 8658 | 79104 | 487 | 0.62% [0.49%, 0.75%] | 0.27% | 28.54% | 12.99% |
| `F1_off_w0` | 300 | Gatekeeper | rate tertile 3 (high) | 100 | 9931 | 126909 | 3170 | 2.50% [2.35%, 2.66%] | 0.27% | 45.79% | 84.53% |
| `F1_off_w0` | 300 | Content server | all | 100 | 30800 | 184768 | 2919 | 1.58% [1.51%, 1.65%] | 0.28% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Content server | rate tertile 1 (low) | 100 | 12211 | 47426 | 115 | 0.24% [0.17%, 0.32%] | 0.28% | 25.67% | 3.94% |
| `F1_off_w0` | 300 | Content server | rate tertile 2 | 100 | 8658 | 52736 | 460 | 0.87% [0.74%, 1.01%] | 0.28% | 28.54% | 15.76% |
| `F1_off_w0` | 300 | Content server | rate tertile 3 (high) | 100 | 9931 | 84606 | 2344 | 2.77% [2.60%, 2.93%] | 0.28% | 45.79% | 80.30% |
| `F1_off_w0` | 300 | Combined | all | 100 | 30800 | 1847680 | 25139 | 1.36% [1.29%, 1.43%] | 0.27% | 100.00% | 100.00% |
| `F1_off_w0` | 300 | Combined | rate tertile 1 (low) | 100 | 12211 | 474260 | 670 | 0.14% [0.08%, 0.21%] | 0.27% | 25.67% | 2.67% |
| `F1_off_w0` | 300 | Combined | rate tertile 2 | 100 | 8658 | 527360 | 3361 | 0.64% [0.52%, 0.77%] | 0.27% | 28.54% | 13.37% |
| `F1_off_w0` | 300 | Combined | rate tertile 3 (high) | 100 | 9931 | 846060 | 21108 | 2.49% [2.35%, 2.65%] | 0.27% | 45.79% | 83.97% |

### `F1_ctl_no_holds`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_no_holds` | 300 | Passive observer | all | 100 | 30800 | 100579 | 3543 | 3.52% [2.93%, 4.19%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | rate tertile 1 (low) | 100 | 12477 | 8599 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | rate tertile 2 | 100 | 8191 | 17781 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | rate tertile 3 (high) | 100 | 10132 | 74199 | 3543 | 4.77% [3.94%, 5.60%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | Passive observer | sessions | 100 | 6195 | 26761 | 2909 | 10.87% [8.53%, 13.12%] | 0.25% | 26.61% | 82.11% |
| `F1_ctl_no_holds` | 300 | Passive observer | no sessions | 100 | 24605 | 73818 | 634 | 0.86% [0.46%, 1.30%] | 0.25% | 73.39% | 17.89% |
| `F1_ctl_no_holds` | 300 | First hop, credential | all | 100 | 30800 | 2011580 | 70860 | 3.52% [2.90%, 4.18%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | First hop, credential | rate tertile 1 (low) | 100 | 12477 | 171980 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | First hop, credential | rate tertile 2 | 100 | 8191 | 355620 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | First hop, credential | rate tertile 3 (high) | 100 | 10132 | 1483980 | 70860 | 4.77% [3.95%, 5.64%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | First hop, credential | sessions | 100 | 6195 | 535220 | 58180 | 10.87% [8.60%, 13.14%] | 0.25% | 26.61% | 82.11% |
| `F1_ctl_no_holds` | 300 | First hop, credential | no sessions | 100 | 24605 | 1476360 | 12680 | 0.86% [0.47%, 1.29%] | 0.25% | 73.39% | 17.89% |
| `F1_ctl_no_holds` | 300 | First hop, content | all | 100 | 30800 | 2011580 | 70860 | 3.52% [2.94%, 4.13%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | First hop, content | rate tertile 1 (low) | 100 | 12477 | 171980 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | First hop, content | rate tertile 2 | 100 | 8191 | 355620 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | First hop, content | rate tertile 3 (high) | 100 | 10132 | 1483980 | 70860 | 4.77% [3.90%, 5.67%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | First hop, content | sessions | 100 | 6195 | 535220 | 58180 | 10.87% [8.46%, 13.32%] | 0.25% | 26.61% | 82.11% |
| `F1_ctl_no_holds` | 300 | First hop, content | no sessions | 100 | 24605 | 1476360 | 12680 | 0.86% [0.47%, 1.30%] | 0.25% | 73.39% | 17.89% |
| `F1_ctl_no_holds` | 300 | Credential processor | all | 100 | 30800 | 1709843 | 60231 | 3.52% [2.91%, 4.18%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Credential processor | rate tertile 1 (low) | 100 | 12477 | 146183 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | Credential processor | rate tertile 2 | 100 | 8191 | 302277 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | Credential processor | rate tertile 3 (high) | 100 | 10132 | 1261383 | 60231 | 4.77% [3.91%, 5.64%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | Credential processor | sessions | 100 | 6195 | 454937 | 49453 | 10.87% [8.66%, 13.29%] | 0.25% | 26.61% | 82.11% |
| `F1_ctl_no_holds` | 300 | Credential processor | no sessions | 100 | 24605 | 1254906 | 10778 | 0.86% [0.48%, 1.32%] | 0.25% | 73.39% | 17.89% |
| `F1_ctl_no_holds` | 300 | Validator | all | 100 | 30800 | 100579 | 3511 | 3.49% [2.87%, 4.12%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Validator | rate tertile 1 (low) | 100 | 12477 | 8599 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | Validator | rate tertile 2 | 100 | 8191 | 17781 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | Validator | rate tertile 3 (high) | 100 | 10132 | 74199 | 3511 | 4.73% [3.90%, 5.60%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | Validator | sessions | 100 | 6195 | 26761 | 2877 | 10.75% [8.52%, 13.20%] | 0.25% | 26.61% | 81.94% |
| `F1_ctl_no_holds` | 300 | Validator | no sessions | 100 | 24605 | 73818 | 634 | 0.86% [0.46%, 1.31%] | 0.25% | 73.39% | 18.06% |
| `F1_ctl_no_holds` | 300 | Gatekeeper | all | 100 | 30800 | 301737 | 10561 | 3.50% [2.88%, 4.17%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Gatekeeper | rate tertile 1 (low) | 100 | 12477 | 25797 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 8.55% | 0.00% |
| `F1_ctl_no_holds` | 300 | Gatekeeper | rate tertile 2 | 100 | 8191 | 53343 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 17.68% | 0.00% |
| `F1_ctl_no_holds` | 300 | Gatekeeper | rate tertile 3 (high) | 100 | 10132 | 222597 | 10561 | 4.74% [3.90%, 5.63%] | 0.25% | 73.77% | 100.00% |
| `F1_ctl_no_holds` | 300 | Gatekeeper | sessions | 100 | 6195 | 80283 | 8663 | 10.79% [8.43%, 13.22%] | 0.25% | 26.61% | 82.03% |
| `F1_ctl_no_holds` | 300 | Gatekeeper | no sessions | 100 | 24605 | 221454 | 1898 | 0.86% [0.47%, 1.31%] | 0.25% | 73.39% | 17.97% |
| `F1_ctl_no_holds` | 300 | Content server | all | 100 | 30800 | 201158 | 39542 | 19.66% [18.85%, 20.56%] | 16.88% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Content server | rate tertile 1 (low) | 100 | 12477 | 17198 | 3505 | 20.38% [18.62%, 22.13%] | 20.79% | 8.55% | 8.86% |
| `F1_ctl_no_holds` | 300 | Content server | rate tertile 2 | 100 | 8191 | 35562 | 6587 | 18.52% [17.14%, 19.96%] | 18.61% | 17.68% | 16.66% |
| `F1_ctl_no_holds` | 300 | Content server | rate tertile 3 (high) | 100 | 10132 | 148398 | 29450 | 19.85% [19.14%, 20.65%] | 16.01% | 73.77% | 74.48% |
| `F1_ctl_no_holds` | 300 | Content server | sessions | 100 | 6195 | 53522 | 12719 | 23.76% [22.50%, 25.13%] | 16.89% | 26.61% | 32.17% |
| `F1_ctl_no_holds` | 300 | Content server | no sessions | 100 | 24605 | 147636 | 26823 | 18.17% [17.25%, 19.19%] | 16.88% | 73.39% | 67.83% |
| `F1_ctl_no_holds` | 300 | Combined | all | 100 | 30800 | 2011580 | 103256 | 5.13% [4.57%, 5.75%] | 1.91% | 100.00% | 100.00% |
| `F1_ctl_no_holds` | 300 | Combined | rate tertile 1 (low) | 100 | 12477 | 171980 | 3505 | 2.04% [1.86%, 2.21%] | 2.31% | 8.55% | 3.39% |
| `F1_ctl_no_holds` | 300 | Combined | rate tertile 2 | 100 | 8191 | 355620 | 6588 | 1.85% [1.71%, 2.01%] | 2.09% | 17.68% | 6.38% |
| `F1_ctl_no_holds` | 300 | Combined | rate tertile 3 (high) | 100 | 10132 | 1483980 | 93163 | 6.28% [5.50%, 7.13%] | 1.83% | 73.77% | 90.23% |
| `F1_ctl_no_holds` | 300 | Combined | sessions | 100 | 6195 | 535220 | 65021 | 12.15% [9.96%, 14.27%] | 1.92% | 26.61% | 62.97% |
| `F1_ctl_no_holds` | 300 | Combined | no sessions | 100 | 24605 | 1476360 | 38235 | 2.59% [2.20%, 3.03%] | 1.91% | 73.39% | 37.03% |

### `F1_ctl_first_relay_cred`, R = 300

| Cell | R | Vantage | Group | Runs | Devices | Records | Right | Rate | Chance | Share of records | Share of right |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `F1_ctl_first_relay_cred` | 300 | Passive observer | all | 100 | 30800 | 99306 | 3909 | 3.94% [3.25%, 4.67%] | 0.24% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | rate tertile 1 (low) | 100 | 10577 | 6613 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | rate tertile 2 | 100 | 10423 | 21443 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | rate tertile 3 (high) | 100 | 9800 | 71250 | 3909 | 5.49% [4.54%, 6.58%] | 0.24% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | sessions | 100 | 6195 | 26247 | 3030 | 11.54% [9.16%, 14.18%] | 0.24% | 26.43% | 77.51% |
| `F1_ctl_first_relay_cred` | 300 | Passive observer | no sessions | 100 | 24605 | 73059 | 879 | 1.20% [0.81%, 1.62%] | 0.24% | 73.57% | 22.49% |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | all | 100 | 30800 | 1986120 | 78327 | 3.94% [3.25%, 4.68%] | 0.24% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | rate tertile 1 (low) | 100 | 10577 | 132260 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | rate tertile 2 | 100 | 10423 | 428860 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | rate tertile 3 (high) | 100 | 9800 | 1425000 | 78327 | 5.50% [4.50%, 6.53%] | 0.24% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | sessions | 100 | 6195 | 524940 | 60539 | 11.53% [9.02%, 14.18%] | 0.24% | 26.43% | 77.29% |
| `F1_ctl_first_relay_cred` | 300 | First hop, credential | no sessions | 100 | 24605 | 1461180 | 17788 | 1.22% [0.84%, 1.63%] | 0.24% | 73.57% | 22.71% |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | all | 100 | 30800 | 1986120 | 78327 | 3.94% [3.25%, 4.67%] | 0.24% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | rate tertile 1 (low) | 100 | 10577 | 132260 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | rate tertile 2 | 100 | 10423 | 428860 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | rate tertile 3 (high) | 100 | 9800 | 1425000 | 78327 | 5.50% [4.56%, 6.57%] | 0.24% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | sessions | 100 | 6195 | 524940 | 60539 | 11.53% [9.01%, 14.09%] | 0.24% | 26.43% | 77.29% |
| `F1_ctl_first_relay_cred` | 300 | First hop, content | no sessions | 100 | 24605 | 1461180 | 17788 | 1.22% [0.83%, 1.63%] | 0.24% | 73.57% | 22.71% |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | all | 100 | 30800 | 1688202 | 66551 | 3.94% [3.26%, 4.67%] | 0.24% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | rate tertile 1 (low) | 100 | 10577 | 112421 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | rate tertile 2 | 100 | 10423 | 364531 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | rate tertile 3 (high) | 100 | 9800 | 1211250 | 66551 | 5.49% [4.54%, 6.59%] | 0.24% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | sessions | 100 | 6195 | 446199 | 51506 | 11.54% [8.93%, 14.12%] | 0.24% | 26.43% | 77.39% |
| `F1_ctl_first_relay_cred` | 300 | Credential processor | no sessions | 100 | 24605 | 1242003 | 15045 | 1.21% [0.83%, 1.66%] | 0.24% | 73.57% | 22.61% |
| `F1_ctl_first_relay_cred` | 300 | Validator | all | 100 | 30800 | 99306 | 3799 | 3.83% [3.14%, 4.59%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Validator | rate tertile 1 (low) | 100 | 10577 | 6613 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Validator | rate tertile 2 | 100 | 10423 | 21443 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.25% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Validator | rate tertile 3 (high) | 100 | 9800 | 71250 | 3799 | 5.33% [4.38%, 6.45%] | 0.25% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Validator | sessions | 100 | 6195 | 26247 | 3015 | 11.49% [9.01%, 14.04%] | 0.25% | 26.43% | 79.36% |
| `F1_ctl_first_relay_cred` | 300 | Validator | no sessions | 100 | 24605 | 73059 | 784 | 1.07% [0.71%, 1.50%] | 0.25% | 73.57% | 20.64% |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | all | 100 | 30800 | 297918 | 11710 | 3.93% [3.26%, 4.71%] | 0.24% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | rate tertile 1 (low) | 100 | 10577 | 19839 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | rate tertile 2 | 100 | 10423 | 64329 | 0 | 0.00% [0.00%, 0.00%], unstable | 0.24% | 21.59% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | rate tertile 3 (high) | 100 | 9800 | 213750 | 11710 | 5.48% [4.54%, 6.52%] | 0.24% | 71.75% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | sessions | 100 | 6195 | 78741 | 9069 | 11.52% [8.90%, 14.00%] | 0.24% | 26.43% | 77.45% |
| `F1_ctl_first_relay_cred` | 300 | Gatekeeper | no sessions | 100 | 24605 | 219177 | 2641 | 1.20% [0.81%, 1.66%] | 0.24% | 73.57% | 22.55% |
| `F1_ctl_first_relay_cred` | 300 | Content server | all | 100 | 30800 | 198612 | 10053 | 5.06% [4.37%, 5.81%] | 0.33% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Content server | rate tertile 1 (low) | 100 | 10577 | 13226 | 2 | 0.02% [0.00%, 0.04%], unstable | 0.35% | 6.66% | 0.02% |
| `F1_ctl_first_relay_cred` | 300 | Content server | rate tertile 2 | 100 | 10423 | 42886 | 67 | 0.16% [0.07%, 0.26%] | 0.33% | 21.59% | 0.67% |
| `F1_ctl_first_relay_cred` | 300 | Content server | rate tertile 3 (high) | 100 | 9800 | 142500 | 9984 | 7.01% [6.08%, 8.08%] | 0.32% | 71.75% | 99.31% |
| `F1_ctl_first_relay_cred` | 300 | Content server | sessions | 100 | 6195 | 52494 | 7996 | 15.23% [12.70%, 17.79%] | 0.33% | 26.43% | 79.54% |
| `F1_ctl_first_relay_cred` | 300 | Content server | no sessions | 100 | 24605 | 146118 | 2057 | 1.41% [1.08%, 1.77%] | 0.33% | 73.57% | 20.46% |
| `F1_ctl_first_relay_cred` | 300 | Combined | all | 100 | 30800 | 1986120 | 80529 | 4.05% [3.40%, 4.81%] | 0.25% | 100.00% | 100.00% |
| `F1_ctl_first_relay_cred` | 300 | Combined | rate tertile 1 (low) | 100 | 10577 | 132260 | 2 | 0.00% [0.00%, 0.00%], unstable | 0.26% | 6.66% | 0.00% |
| `F1_ctl_first_relay_cred` | 300 | Combined | rate tertile 2 | 100 | 10423 | 428860 | 67 | 0.02% [0.01%, 0.03%] | 0.25% | 21.59% | 0.08% |
| `F1_ctl_first_relay_cred` | 300 | Combined | rate tertile 3 (high) | 100 | 9800 | 1425000 | 80460 | 5.65% [4.72%, 6.72%] | 0.25% | 71.75% | 99.91% |
| `F1_ctl_first_relay_cred` | 300 | Combined | sessions | 100 | 6195 | 524940 | 62469 | 11.90% [9.40%, 14.51%] | 0.25% | 26.43% | 77.57% |
| `F1_ctl_first_relay_cred` | 300 | Combined | no sessions | 100 | 24605 | 1461180 | 18060 | 1.24% [0.86%, 1.66%] | 0.25% | 73.57% | 22.43% |

## What the raw files cannot give

- **Volume rank in the hour before a batch.** The raw files keep each record's device and outcome, not its publish time or the packets each identity sent each hour, so the batch-by-batch analysis of `check_f1_skip.py` cannot be built from them.
