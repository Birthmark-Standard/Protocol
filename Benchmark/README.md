# Benchmark

This folder measures three things on one machine.

- **Part A.** The device-side cost of one Birthmark capture: SHA-256 over a RAW-sized file, seven ECIES encryptions, and the small AES-256-GCM and SHA-256 operations around them.
- **Part B.** The cost of proving, in zero knowledge, knowledge of a message whose SHA-256 hash is public, at growing message sizes, on the same machine. The prover is Longfellow-zk.
- **Part C.** The device-side primitives of the two designs in Protocol paper Table 5 that need no online validator: blind-signed tokens, and a DAA or EPID signature. Each is measured with one ECIES wrap to the first relay.

**Parts A and C use the encryption of an earlier design, which was X25519 only.** The current design uses hybrid X25519 and ML-KEM-768 encryption, so the encryption results do not apply to it. In Part A these are the X25519, ECIES and whole-capture rows. In Part C it is the relay wrap. The other rows do not use this encryption.

The target machine is a **Raspberry Pi 4 Model B, 4 GB, Cortex-A72 at 1.5 GHz**, running Raspberry Pi OS 64-bit (aarch64). A Raspberry Pi 5 is also recognised. Any other machine is a dry run. Its output files carry `DRY_RUN_NOT_PI` in the file name and `DRY RUN, NOT PI` on the first line.

## What the papers use, and what `results/` holds

The papers calculate the device-side cost from published benchmarks: the Protocol paper in Section 6.1, the Integration paper in Section 8. They report no measurement from this folder and no measurement on a Raspberry Pi.

Every file in `results/` is a dry run on an x86-64 virtual machine. Every file name carries `DRY_RUN_NOT_PI`. These runs show that the scripts build, pass their self-tests and write their output. They are not Raspberry Pi measurements. Every number in `results/` is computed from a raw log in `results/raw/`.

| File | Content |
|---|---|
| `results/partA_DRY_RUN_NOT_PI_2026-10-26_vm.json` | Part A statistics for every row |
| `results/partA_summary_DRY_RUN_NOT_PI.md` | Part A summary table |
| `results/partB_DRY_RUN_NOT_PI_2026-10-26_vm.json` | Part B statistics |
| `results/partB_summary_DRY_RUN_NOT_PI.md` | Part B summary tables |
| `results/comparison_DRY_RUN_NOT_PI.md` | Hash time against prover time and memory |
| `results/raw/` | The raw logs behind every number above |

## On a Raspberry Pi 4

From `Benchmark/`:

1. `python3 check_prereqs.py` lists what is missing, with the `apt install` line.
2. Part A: `cd device && make && cd ..`, then `python3 run_partA.py`.
3. Part B: `zk/longfellow/fetch_and_build.sh`, then `python3 run_partB.py setup`, `prove` and `hash`, then `python3 summarize_partB.py RUN_ID`, as in "Part B, Run" below.
4. Part C: `credential/fetch_and_build.sh`, then `python3 run_partC.py --partA-json results/partA_<date>_<host>.json`, with the Part A file from step 2.

On a Pi, the output files carry no `DRY_RUN_NOT_PI` and land in `results/` beside the dry runs. Parts A, B and C below describe each step and each file.

Section and table numbers refer to the Protocol and Integration papers. Section names such as "Device-side construction" refer to the Messaging Structure specification.

Parts A and C follow Messaging Structure v129 and Integration paper v52. In those parts, "the specification" means that version. The current versions use other layers and sizes. Older versions are in the Git history of `Docs/`.

## Part A

### Build

First check what is installed. `check_prereqs.py` needs no root and installs nothing. It lists every missing command, library and package for Parts A, B and C, with the `apt install` line that someone with admin rights can run:

```
cd Benchmark
python3 check_prereqs.py
```

Part A needs `build-essential pkg-config libsodium-dev libssl-dev python3`. Then:

```
cd Benchmark/device
make
```

`make` builds `bench_capture` with `-O2`. `make native` builds `bench_capture_native` with `-O2 -march=native`. The driver uses `bench_capture`. The flags are compiled into the binary and recorded in every raw log.

### Run

```
cd Benchmark
python3 run_partA.py
```

Before you run it, let the Pi cool to idle and close other programs. Use a heatsink or fan if you have one.

The driver:

- runs the C program pinned to core 3 with `taskset -c 3`;
- reads `vcgencmd measure_temp`, `vcgencmd get_throttled` and `vcgencmd measure_clock arm` before and after each run, where `vcgencmd` is available.

sudo is optional. Run as root (`sudo python3 run_partA.py`), the driver also sets the cpufreq governor to `performance`, restores it afterwards, and hands the files it created back to your user. Without root, the governor is left unchanged, and the summary records which governor was in use.

The driver runs the C program twice:

| Variant | Environment | Rows |
|---|---|---|
| `default` | unchanged | A1 to A5 |
| `caps_off` | `OPENSSL_armcap=0` (aarch64) or `OPENSSL_ia32cap=0x0:0x0` (x86-64) | A1 (OpenSSL), A3, A4, A5 |

`caps_off` switches off every CPU capability OpenSSL detects: NEON, AES, PMULL and the SHA extensions. The summary reports whether that changed the 30,000,000 B hash time by more than 5%.

The options `--cpu`, `--binary`, `--no-governor` and the repeat counts are listed by `python3 run_partA.py --help`. The driver refuses repeat counts below the minimums: 20 for the file hash and the whole capture, and 2,000 for ECIES-scale rows.

`python3 summarize_partA.py RUN_ID` rebuilds the summary from the raw logs of an earlier run.

### Output

| File | Content |
|---|---|
| `results/raw/partA_<run_id>_default.jsonl` | Raw log of the `default` run. Line 1 is a header with the machine state before the run. Then come the C program's output lines, with every timing sample in nanoseconds. The last line is the machine state after the run. Opened in exclusive-create mode, so it is never overwritten. |
| `results/raw/partA_<run_id>_caps_off.jsonl` | Same, for `caps_off`. |
| `results/raw/partA_<run_id>_build_failed.txt` | Written only if `make` fails. |
| `results/partA_<date>_<host>.json` | Statistics for every row, with the machine, the runs, the self-tests and the claim checks. A second run on the same day gets a `_2` suffix. |
| `results/partA_summary.md` | One table row per measurement, and one line for each of the papers' two claims. Rebuilt on each Pi run. |

On a machine that is not a Pi, the names are `partA_DRY_RUN_NOT_PI_<date>_<host>.json` and `partA_summary_DRY_RUN_NOT_PI.md`, and `run_id` ends in `_DRY_RUN_NOT_PI`.

### Correctness tests

The C program runs these tests before timing anything. If any test fails, it prints the failure, exits with status 2 and times nothing. The raw log keeps the failure, and the summary reports no timing from that run.

- SHA-256 known-answer tests (FIPS 180-2 vectors and one million `a`), for both OpenSSL and libsodium. Both libraries must also give the same digest on the 35,000,000 B buffer.
- HKDF-SHA256, RFC 5869 test case 1.
- X25519, RFC 7748 section 6.1.
- AES-256-GCM, GCM specification test cases 13 and 14, a round trip on 203 B, and rejection of a modified ciphertext.
- Generator Point check. Each GP is accepted. The point u = 0 is rejected, and so is GP plus an order-2 point.
- ECIES overhead equals 49 B, the figure in Integration paper v52, Table A.1.
- One full capture, then decryption of all seven layers with the matching secret keys:
  - The first relays open layers 5 to 7 and check the routing code.
  - C, F and I open layers 2 to 4.
  - The validator opens T (layer 1).
  - C recomputes Enc_FullPacketHash, which must equal the device's bytes.
  - The validator's binding_hash check must pass.
  - F and I recompute FullPacketHash.
  - A wrong key must fail on every layer.
  - The test runs with unpadded wraps and again with padded wraps.

### What is measured

Each row is timed with `clock_gettime(CLOCK_MONOTONIC_RAW)`, one sample per operation, after a warm-up. The statistics are n, min, median, mean, p95 (nearest rank) and sample standard deviation, in milliseconds.

**A1. ContentHash = SHA-256(file).**
- A buffer of random bytes, already in RAM, of 25,000,000 B, 30,000,000 B and 35,000,000 B.
- 20 repeats after 2 warm-up runs.
- Two implementations: OpenSSL EVP in both variants, and libsodium `crypto_hash_sha256`, which is portable C.
- Cycles per byte are reported for these rows. The first choice is the CPU cycle counter, read through `perf_event_open`, user space only. If it is not available, the value is median time × the clock frequency read from `scaling_cur_freq` before and after the run. The summary states which method was used.

**A2. X25519 scalar multiplications (libsodium).**
- Variable-base: `crypto_scalarmult` with base GP = r·B.
- Fixed-base: `crypto_scalarmult_base`.
- The capture mix: 10 variable-base + 4 fixed-base in one sample.
- 2,000 repeats each.

**A3. ECIES encryptions.** 2,000 repeats each.
- ECIES (layers 1, 5, 6, 7):
  - EPK = e·B, which is one fixed-base multiplication.
  - The shared secret is e·pk, which is one variable-base multiplication.
- ECIESb (layers 2, 3, 4), to a Channel Key (GP, pk):
  - EPK = e·GP and the shared secret e·pk, which are two variable-base multiplications.
- Key derivation in the specification (Messaging Structure):
  - HKDF-SHA256 with an empty salt.
  - Input: the shared secret e·pk.
  - Info string: a layer label, then EPK, then the recipient public key, with the Generator Point GP appended for ECIESb.
  - The specification does not fix the label strings.
- Key derivation in this code:
  - HKDF-SHA256, with ikm = the shared secret e·pk, salt = EPK, and one fixed info string for every layer, ECIES and ECIESb alike.
  - It outputs the 32 B AES-256-GCM key and a 12 B nonce. The nonce is not sent.
- Wire layout: a version byte (1 B), EPK (32 B), the ciphertext, then the AES-256-GCM tag (16 B). The overhead is 49 B, which matches Integration paper v52, Table A.1.
- AEAD nonce: the specification uses a fixed all-zero 96-bit nonce and empty associated data on every ECIES layer, because each key is single-use (e is fresh). This code uses the HKDF-derived nonce, and the version byte and EPK as associated data.
- Padding: in the specification, a wrap's plaintext is a 2-byte length prefix, the payload, then padding up to the drawn wire size minus 49 B. The drawn wire size is uniform over 420 to 460 B, or 820 to 860 B for the gatekeeper fan-out. This code has no length prefix and no draw. It pads with zero bytes to a fixed 460 B plaintext, 509 B on the wire.

| Row | Layer | Plaintext |
|---|---|---:|
| `ecies_layer1_token` | 1, token T: Cred_HW 32 + replay_nonce 16 + claim 2 + binding_hash 32 | 82 B |
| `eciesb_layer2_credp` | 2, CredP: T (131) + key_ref 8 + FullPacketHash 32 + BlindShare_key 32 | 203 B |
| `eciesb_layer3_4_contp_49B` | 3 and 4, ContP: flags + ContentHash + n | 49 B |
| `eciesb_layer3_4_contp_81B` | 3 and 4, ContP with h(metadata) | 81 B |
| `eciesb_layer3_4_contp_113B` | 3 and 4, ContP with h(metadata) and parent ContentHash | 113 B |
| `eciesb_layer3_4_contp_300B_stress` | 3 and 4, a stress case larger than the spec allows | 300 B |
| `ecies_layer5_wrap_credp` | 5, routing code 16 + CredP (252) | 268 B |
| `ecies_layer6_7_wrap_contp` | 6 and 7, routing code 16 + ContP (81 + 49) | 146 B |
| `ecies_layer5_7_wrap_padded_460B` | 5 to 7, zero-padded to a fixed 460 B plaintext | 460 B |
| `ecies_seven_layers` | All seven layers in spec order, unpadded wraps, ContP at 81 B | |
| `ecies_seven_layers_padded` | The same, wraps padded to 460 B | |

`hkdf_sha256_44B` and `aes256gcm_seal_203B` time the two symmetric parts of one ECIES call on their own.

All sizes are named constants in `device/sizes.h`.

**A4. Small operations.** 2,000 repeats each.
- `h_metadata`: SHA-256 over three 32 B commitments.
- `fullpackethash`: SHA-256(ContentHash ‖ n ‖ flags ‖ h(metadata)), 81 B.
- `enc_fullpackethash`: AES-256-GCM(BlindShare_key; FullPacketHash) with a fixed all-zero nonce, 32 B in and 48 B out.
- `binding_hash`: SHA-256(Enc_FullPacketHash), 48 B.

**A5. Whole capture.**
- Starts from a 30,000,000 B buffer in RAM. Builds every value in the order of the Messaging Structure, "Device-side construction", steps 1 to 9:
  - ContentHash;
  - n and h(metadata), then FullPacketHash;
  - replay_nonce, BlindShare_key, Enc_FullPacketHash and binding_hash;
  - T, CredP, ContP_F and ContP_I;
  - the three first-relay wraps.
- The time includes generating the random values.
- 20 repeats after 2 warm-up runs.
- Rows:
  - `whole_capture_openssl`: ContentHash by OpenSSL.
  - `whole_capture_openssl_padded`: the same, with wraps padded to 460 B.
  - `whole_capture_libsodium`: ContentHash by libsodium.

### Code paths

Each SHA-256 row names its code path. The labels follow OpenSSL 3.0's own dispatch:

- On aarch64 (`crypto/sha/asm/sha512-armv8.pl`), OpenSSL uses the SHA extensions if present, else NEON, else scalar code.
- On x86-64 (`sha256-x86_64.pl`), it uses SHA-NI if present, else AVX2, AVX or SSSE3, else scalar code.

The label depends on the CPU feature list and the variant:

| CPU | `default` | `caps_off` |
|---|---|---|
| Pi 4 (`asimd`, no `sha2`) | OpenSSL default (NEON, no SHA extensions) | OpenSSL capabilities off (scalar, OPENSSL_armcap=0) |
| CPU with `sha2` (e.g. Pi 5) | OpenSSL default (ARMv8 SHA extensions) | OpenSSL capabilities off (scalar, OPENSSL_armcap=0) |

The libsodium rows are labelled "libsodium crypto_hash_sha256 (portable C)".

### Sanity check

The whole capture contains the 30,000,000 B hash. Its median should therefore not be lower than the hash-only median from the same run.

The summary compares these pairs:

- `whole_capture_openssl` against `sha256_file_openssl` at 30,000,000 B, in each variant;
- `whole_capture_libsodium` against `sha256_file_libsodium`.

If the whole capture is lower, the summary prints SANITY FLAG and marks the row.

### The papers' claims

The summary checks two claims against measured medians. Each claim line names the row, the variant and the code path it uses.

| Claim | Source | Compared rows |
|---|---|---|
| "6.6 to 9.2 ms for encryption" | Protocol paper v152, Section 7 and Appendix B; Integration paper v52, §8.1. The current papers give 24 to 28 ms, for the hybrid encryption (Protocol paper, Section 6.1; Integration paper, §8.1) | `ecies_seven_layers`, variant `default` |
| "430 to 600 ms for hashing a 30 MB file without hardware extensions" | Integration §8.2 | At 30,000,000 B: `sha256_file_openssl` in `default` (only if the CPU has no SHA extensions); `sha256_file_openssl` in `caps_off`; `sha256_file_libsodium` in `default` |

Each comparison gets one of three labels: "within range", "below range (faster than calculated)" or "above range (slower than calculated)".

The papers' figures are calculated for their slowest hardware class, a Cortex-A8 at 800 MHz. The summary states that the core measured here is faster than that class, so it does not confirm the slowest-class figures.

### What is not measured

- Reading the file from storage. The buffer is already in RAM.
- The camera sensor, the ISP and writing the file.
- Computing Cred_HW (the NUC map hash) and the three metadata commitments. The commitments are random stand-ins; only h(metadata) over them is timed.
- Padding to a random size, holds and transmission.
- Anything that happens after the device: relays, C, the validator, gatekeepers, F, I and the registry. The decrypt steps run only as correctness tests and are not timed.
- Energy use.

### Limitations

- **One machine.** The results describe one Raspberry Pi 4 Model B.
- **Core class.** The papers' figures are calculated for a Cortex-A8, an in-order core at 800 MHz. The Cortex-A72 is out of order and runs at 1.5 GHz. These results do not show what a Cortex-A8 would measure.
- **Clock.** The Cortex-A72 is named here at 1.5 GHz. Some Pi 4 boards run at 1.8 GHz. The summary records the maximum frequency the board reports and notes any difference.
- **No SHA extensions on the Pi 4.** No row on this board uses ARMv8 SHA instructions.
- **KDF and AEAD inputs.** The code's HKDF-SHA256 call uses salt = EPK and one fixed info string. The specification uses an empty salt and an info string of a layer label, EPK and the recipient public key, with GP for ECIESb. The code derives the AES-256-GCM nonce and authenticates the version byte and EPK. The specification uses an all-zero nonce and empty associated data. The HKDF call is timed as its own row.
- **Sizes.** The plaintext sizes match the specification's layer table: T 82 B (131 B encrypted), CredP 203 B (252 B), ContP 49 B (98 B) with 32 B per optional field. Cred_HW, key_ref and claim are estimates in Table A.1 of Integration paper v52. The 300 B ContP is outside the spec.
- **replay_nonce.** Integration paper v52 defines it as a 15-bit UTC day count, an offline bit and 14 random bytes. The benchmark fills its 16 bytes with random bytes. The size, and so the encryption cost, is the same.
- **Padding.** The code pads with zero bytes to a fixed 460 B plaintext, with no 2-byte length prefix and no drawn size. The specification's wire size is 420 to 460 B, or 820 to 860 B for the gatekeeper fan-out, so the padded rows encrypt more bytes than the specification's largest ordinary wrap.
- **Subgroup check.** The spec checks ℓ·GP with an unclamped multiplication. This code instead converts GP to Edwards form and calls libsodium's `crypto_core_ed25519_is_valid_point`, which includes the prime-order subgroup check. The check runs at setup and is not timed.
- **Libraries.** The results depend on the installed libsodium and OpenSSL versions. Both are recorded in every raw log.

## Part B

Part B measures the time and memory to prove, in zero knowledge, knowledge of a message M such that SHA-256(M) = H, with H public. The prover is Longfellow-zk at commit `8861765fbbfaca7a452da60f8ceb8c6de8e4a003`. `zk/CANDIDATES.md` records why it was chosen. Hekate is attempted separately and is not part of the steps below.

### The statement and the circuit

`zk/longfellow/sha256_zk_bench.cc` builds its own circuit from Longfellow's SHA-256 block circuit:

- H is a public input. The message bytes and the per-block witnesses are private inputs.
- The length of M is fixed by the circuit, as in Hekate's statement. The padding bytes are circuit constants.
- Every block is chained to the next. There is no limit on the number of blocks.

Longfellow's own SHA-256 benchmark does not prove this statement. It marks no input public, so H is private there. Its variable-length API also stores the block count in 8 bits, which stops it at 255 blocks.

Zero-knowledge is on in every proof. The Ligero parameters are rate 7 and 132 queries. Longfellow's source states these as about 109 bits of statistical security, and its version-7 mdoc proofs use them.

Two fields are available. `gf2_128` is GF(2^128). `fp64_2` is the quadratic extension of the 64-bit Goldilocks prime.

### Build

Part B needs `build-essential clang cmake git libssl-dev libzstd-dev libgtest-dev libbenchmark-dev zlib1g-dev`, and optionally `time`. Installing them needs admin rights; `python3 check_prereqs.py` lists what is missing. The build itself needs no root:

```
cd Benchmark
zk/longfellow/fetch_and_build.sh
```

clang is required on aarch64. Longfellow's add-with-carry helpers in `lib/algebra/sysdep.h` exist only for x86 and for clang, so the script stops with a message if clang is missing.

The script clones Longfellow at the pinned commit into `zk/build/`, which is git-ignored. On every run it starts from the pinned tree.

On an aarch64 CPU without `pmull` (the Pi 4), Longfellow's default build would execute PMULL and stop with an illegal instruction. The script then makes two changes, records them in `zk/build/longfellow_build_changes.diff`, and copies the diff into every raw log:

1. `lib/CMakeLists.txt`: `-march=armv8-a+crypto` becomes `-march=armv8-a`.
2. `lib/gf2k/sysdep.h`: the PMULL branch is taken only when the compiler defines `__ARM_FEATURE_AES`, so GF(2^128) uses Longfellow's own NEON code.

Afterwards the script counts crypto-extension instructions in the binary (64-bit PMULL, AES, SHA) and fails if any are present. The 8-bit PMULL form that the NEON code uses is base NEON and is not counted.

`LONGFELLOW_WIDE_LABELS=1` makes one more change: the circuit file format stores wire labels in 4 bytes, not 3. Longfellow aborts when saving a circuit with a label of 2^24 or more, which happens for the SHA-256 circuit at 16 KiB. This changes the file format only, not the proof. Circuits must be saved and loaded by builds with the same setting.

### Swap

Building a circuit needs far more memory than proving with it. In the x86 dry run `20261026T220750Z_vm_DRY_RUN_NOT_PI`, the 4 KiB GF(2^128) circuit peaked at 2,158 MiB to build and 234 MiB to prove.

For every run of every phase, the driver records swap activity: the change in pages swapped in and out (`/proc/vmstat`), and the most swap in use, sampled every 0.5 s.

- **Setup.** Swap may be on. A setup during which any page was swapped in or out is labelled "setup with swap, not comparable". A setup with swap on but no page swapped is labelled "swap on, no pages swapped".
- **Prove.** Swap must be off. The driver refuses to start while `/proc/swaps` lists any swap.
- **Without sudo**, swap cannot be turned off. `--allow-active-swap` lets the prove phase run with swap on. Any run during which a page is swapped in or out then counts as failed, and the Limitations section says the flag was used.

Adding or removing swap needs sudo. To add temporary swap and remove it afterwards (the file name is an example):

```
sudo fallocate -l 4G /swapfile-partB && sudo chmod 600 /swapfile-partB
sudo mkswap /swapfile-partB && sudo swapon /swapfile-partB
# ... setup phase ...
sudo swapoff -a
```

`sudo swapoff -a` turns off all swap, including Raspberry Pi OS's default swap file.

### Run

A run has three phases. `setup` prints a run id, which the other two take.

```
cd Benchmark
python3 run_partB.py setup --fields gf2_128 fp64_2 --sizes 1024 4096
sudo swapoff -a     # with sudo; without it, add --allow-active-swap to the prove line
python3 run_partB.py prove --run-id RUN_ID --fields gf2_128 fp64_2 --sizes 1024 4096
python3 run_partB.py hash  --run-id RUN_ID --sizes 1024 4096
python3 summarize_partB.py RUN_ID
```

sudo is optional here too. Run as root, the prove and hash phases set the `performance` governor and restore it afterwards. Peak memory comes from GNU `time -v` where it is installed, otherwise from the `wait4` resource usage of the process. Each raw log names the method used.

| Phase | What it does |
|---|---|
| `setup` | Builds each circuit and saves it to `zk/build/circuits/`. Stops a field at its first failure. |
| `prove` | Loads each circuit and proves `--repeats` times in one process: at least 5 up to 1 MiB, at least 1 above. The process is pinned to one core, runs under `/usr/bin/time -v`, and has a timeout of 45 minutes per repeat. Before each size, it predicts peak memory and prove time from the sizes already measured. It stops when the prediction is over 80% of RAM or over 30 minutes, and records the reason. |
| `hash` | Plain SHA-256 of M at each size, and at 30,000,000 B, with the Part A code: OpenSSL default, OpenSSL with capabilities off, and libsodium. |

`--sizes ladder` means 1 KiB, 4 KiB, 16 KiB, 64 KiB, 130,944 B, 256 KiB, then 1 MiB and up by powers of 4. 130,944 B (2,047 compressions) approximates the byte count behind the vendor's "127.9 KiB" figure, which is not published.

Each proof run also checks three things on its first repeat:

- the honest proof verifies;
- a copy of the proof with one flipped byte is rejected;
- the honest proof is rejected against a wrong H.

Each check runs in a child process, because Longfellow aborts on some malformed inputs. A run that fails any check is recorded as a failure.

`summarize_partB.py RUN_ID [--field gf2_128|fp64_2]` chooses the field for the comparison. Without `--field` it uses the field with the most measured sizes; on a tie, the faster one at the largest common size.

### Output

| File | Content |
|---|---|
| `results/raw/partB_<run_id>_setup_<field>_<bytes>.jsonl` | One circuit build: header (machine, swap state, build changes), the driver's output, `/usr/bin/time -v` fields, the circuit file's SHA-256 |
| `results/raw/partB_<run_id>_prove_<field>_<bytes>.jsonl` | One prove process: every repeat's times, proof size and checks |
| `results/raw/partB_<run_id>_prove_<field>_<bytes>_stopped.json` | Why the sweep stopped before this size |
| `results/raw/partB_<run_id>_hash_<variant>_<small or large>.jsonl` | Plain-hash rows |
| `results/raw/partB_crossarch_*.jsonl` | The cross-architecture check, below |
| `results/partB_<date>_<host>.json` | Everything the summary uses |
| `results/partB_summary.md` | Setup table, measured prove table, field pilot, where the sweep stopped, plain-hash table, ratio table, extrapolation table |
| `results/comparison.md` | One table (input size; hash time with SHA extensions; hash time without; prover time; prover peak memory; ratio), then Limitations |

Dry-run file names carry `DRY_RUN_NOT_PI`.

### Extrapolation

The summary fits a power law in log-log space to the measured prove times and peak memory of one field, and reports the fit and R². It also gives the linear per-compression scaling from the largest measured point. Both are labelled EXTRAPOLATED wherever they appear, and no table column mixes them with measured values. With only two measured points, R² is 1 by construction, and the summary says so.

### Cross-architecture check

`python3 zk/longfellow/cross_arch_check.py` runs on an x86-64 host. It needs clang, lld, qemu-user and the arm64 development packages. First run `zk/longfellow/fetch_and_build.sh`, then the same with `CROSS_AARCH64=1`. For each field it checks that:

- the circuit built on x86-64 and the one built on aarch64 (QEMU, `-cpu cortex-a72`) are byte-identical and have the same circuit id;
- aarch64 proves with the x86-64 circuit and passes all checks;
- each architecture verifies the other's proof, and rejects a copy with one flipped byte.

Timings under QEMU are emulated and are not results.

### A defect found in Longfellow's own benchmark

`BM_ShaZK_Fp64_2` in `lib/circuits/sha/flatsha256_circuit_test.cc` passes the Goldilocks root 2752994695033296049 as a root of unity of order 2^32. Its order is 2^29. Longfellow's `lib/algebra/reed_solomon_test.cc` uses the same root with order 2^29. With order 2^32, the honest proof is rejected. The benchmark never runs the verifier, so the defect does not show there. This driver uses order 2^29.

### Hekate

Hekate is attempted on the Pi with its own `sha256` example, at commit `3268d3a3fe8fab6e59c87d60a84a33645369ce01`, which pins prover 0.16.1, the version behind the vendor's 949 ms figure. The example is built with the constant-time (`ct`) prover, as in that figure, and runs with zero-knowledge on.

Hekate's open code is AGPL-3.0-only. Its prover is a closed, signed binary that the build downloads from `releases.oumuamua.dev` and checks against the SHA-256 and two signatures in Hekate's manifest. Nothing in this repository links Hekate code. No x86-64 Linux prover is published, so there is no dry run.

Build (no root needed; Rust 1.88 or later, which `rustup` can install for the current user):

```
cd Benchmark
zk/hekate/fetch_and_build.sh
```

The script counts crypto-extension instructions in the prover library. The Pi 4 has no PMULL, AES or SHA instructions. If the count is not zero, the prover is expected to stop with an illegal instruction. The run still goes ahead, so that the failure is recorded.

Run, in the same run as Longfellow:

```
python3 run_partB.py hekate --run-id RUN_ID --threads 1 --sizes 1024 4096 130944
python3 run_partB.py hekate --run-id RUN_ID --threads 4 --sizes 1024 4096 130944
```

- `--threads 1` sets `RAYON_NUM_THREADS=1` and pins to one core, like Longfellow. `--threads 4` uses cores 0 to 3 and is labelled "4 threads".
- Each repeat is one process and one proof over a fresh random message. At least 5 repeats per size up to 1 MiB.
- The example is given the smallest trace that holds the blocks. If it rejects that size without crashing, the driver retries one step larger, up to four times, and records every attempt.
- An illegal instruction or any other crash is recorded and ends the Hekate attempt.
- The swap rules and stop rules are the same as for the prove phase.

The summary reports Hekate in its own table, by thread count, and `comparison.md` adds a Hekate section. Hekate's example verifies only the honest proof; the tampered-proof and wrong-H checks cover Longfellow only.

### What is not measured

- Hekate, if its prover does not run on the Pi 4. The failure is then reported instead.
- PMULL on the Pi 4. The board has none, so the GF(2^128) slowdown from the NEON fallback cannot be measured on it.
- Setup time without swap, for any size whose circuit build needs more memory than the Pi has.
- Message sizes beyond the stop rules.

## Part C

Protocol paper Section 6.1, Table 5, compares the device cost per capture of this design with two designs that need no online validator: blind-signed tokens, and a DAA or EPID signature. Part C measures the device-side primitives of both on the same machine as Part A, with Part A's method. It does not implement either design over the relay layer. It does not optimize either design: each library runs with its defaults.

### What is measured

**Blind-signed tokens.** RSA blind signatures as RFC 9474 specifies (RSABSSA), the scheme Privacy Pass uses for publicly verifiable tokens (RFC 9576 architecture, RFC 9578 issuance).

- The client is `credential/rsabssa.c`, on OpenSSL BIGNUM. RSASSA-PSS-VERIFY in Finalize is OpenSSL's verifier.
- Variants: RSABSSA-SHA384-PSS-Deterministic (salt 48 B) and RSABSSA-SHA384-PSSZERO-Deterministic (salt 0 B). Every row names its variant.
- Deterministic variants add no message prefix. The signed message is the 98 B token input of RFC 9578 (2 + 32 + 32 + 32), with random contents.
- Moduli: RSA-2048, the size RFC 9578 specifies, and RSA-3072.

| Row | What it times |
|---|---|
| `rsabssa_blind` | Blind: EMSA-PSS-ENCODE of the message, the random r and its inverse, r^e mod n, and the product with the encoded message |
| `rsabssa_finalize` | Finalize: unblinding (blind signature × inverse mod n) and RSASSA-PSS-VERIFY |
| `rsabssa_blind_finalize_batch20` | Blind for 20 tokens, then finalize for the same 20. The issuer signs in between, outside the timed parts. 20 is the refill size SNAExperiment C6 uses. |

Token spend sends a stored token as data. It is no operation on the device, and the summary says so. The issuer's blind signing is not a device cost and is not measured.

**DAA or EPID signature.** Two libraries, chosen in `credential/CANDIDATES.md`. Both sign in software, in anonymous mode, with no basename, so two signatures by one member cannot be linked.

| Scheme | Library | Curve | Stated security level |
|---|---|---|---|
| FIDO ECDAA, which is DAA | Xaptum ecdaa with AMCL | FP256BN, a 256-bit BN curve | About 100 bits, from AMCL's documentation |
| Intel EPID 2.0, which is EPID | Intel EPID SDK, tiny member | EPID 2.0 parameters, 256-bit prime field | None stated in the SDK documentation |

| Row | What it times |
|---|---|
| `member_key_generation` | The member's one-time part of Join. ECDAA: `ecdaa_member_key_pair_FP256BN_generate`, the member key pair and its proof over the issuer's nonce. EPID: `EpidCreateJoinRequest`, a fresh member secret f and the join request. |
| `sign` | One signature over a 32 B ContentHash, anonymous mode. This is the per-capture cost. |

The signature size in bytes is recorded for each scheme. Verification is not a device cost. It runs only in the correctness tests.

The EPID SDK has no issuer. Its group `grp_x` and that group's `member0` key come from the SDK's own test data. The group's identifier selects SHA-256. No signature revocation list is set, so an EPID signature carries no non-revoked proofs.

**One relay wrap.** Table 5 sends ContentHash through one relay hop in both designs. Part C times one ECIES wrap to the first relay with Part A's ECIES code, called as `ecies_layer5_wrap_credp` calls it. The plaintext is the 16 B routing code, ContentHash (32 B) and the payload.

| Row | Payload | Plaintext |
|---|---|---:|
| `ecies_wrap_one_relay_tokens` | A token of 354 B: the 98 B token input and the 256 B authenticator, as RFC 9578 defines the token | 402 B |
| `ecies_wrap_one_relay_sig` | The signature of each scheme, at its measured size | 48 B + signature |

Each row is timed with `clock_gettime(CLOCK_MONOTONIC_RAW)`, one sample per operation. Three calibration runs give a median, which sets the warm-up (200, 20 or 2 runs) and the repeat count. The repeat minimums follow the row's measured median:

| Median | Minimum repeats |
|---|---:|
| Under 5 ms | 2,000 |
| 5 to 100 ms | 200 |
| Over 100 ms | 50 |

If the median of the samples falls in a faster class than the calibration, sampling continues up to that class's count. The driver refuses repeat counts below the minimums. The summary reports no row whose n is below the minimum for its median. The statistics are n, min, median, mean, p95 (nearest rank) and sample standard deviation, in milliseconds.

### Build

Part C needs `build-essential cmake git pkg-config python3 libsodium-dev libssl-dev`, and access to github.com. `python3 check_prereqs.py` lists what is missing. The build needs no root:

```
cd Benchmark
credential/fetch_and_build.sh
```

The script clones three libraries at pinned commits into `credential/build/`, which is git-ignored, and starts from the pinned tree on every run. It builds them, runs ECDAA's own test suite, and builds `credential/bench_credential` with Part A's flags (`-O2`). It writes `credential/build/credential_build_info.json`, which every raw log copies.

| Library | Commit | License | Build |
|---|---|---|---|
| AMCL (Xaptum fork) | `4bb6af4eb53c219fb4e5b16ef020469425826977`, tag 4.7.3 | Apache-2.0 | AMCL's default build type, Release (`-O2`); curve FP256BN |
| Xaptum ecdaa | `92f93059dfe23c061a2372c897bdcaad0d917487` | Apache-2.0 | CMake Release (`-O3`), as its build instructions give; curve FP256BN; no TPM support |
| Intel EPID SDK | `ceb0a9e77b01b5e9c67619aeddae7b42dad71134`, tag v8.0.0 | Apache-2.0 | The SDK's own flags (`-Os`), with two changes below |

The EPID SDK's top-level `CMakeLists.txt` gets two changes. Both are recorded in `credential/build/epid_build_changes.diff`, which every raw log copies:

1. The line that adds `-Werror` is deleted. GCC 12 and later stop the build on warnings in the SDK's code.
2. `-fno-strict-aliasing` is added after `-Os`. Without it, GCC 13 builds an SDK that rejects the SDK's own test key.

No other library code is changed.

### Run

```
cd Benchmark
python3 run_partC.py --partA-json results/partA_<date>_<host>.json
```

- The driver runs `credential/bench_credential` once, pinned to core 3 with `taskset -c 3`, in variant `default` only.
- It reads `vcgencmd measure_temp`, `vcgencmd get_throttled` and `vcgencmd measure_clock arm` before and after the run, where `vcgencmd` is available.
- sudo is optional, as in Part A. Run as root, the driver sets the `performance` governor and restores it afterwards.
- `--partA-json` names the Part A results file from the same machine. The driver and the summarizer refuse a Pi run combined with a dry-run file, and the reverse.
- The driver and the summarizer also refuse a Part A file whose host differs from the Part C run's host, or whose board model, architecture, CPU model, core count or RAM in whole GiB differs, and write nothing.
- Without `--partA-json`, no comparison file is written. `python3 summarize_partC.py RUN_ID --partA-json PATH` writes it later.
- `--rsa-bits`, `--variants`, `--schemes` and the repeat counts are listed by `python3 run_partC.py --help`.

### Output

| File | Content |
|---|---|
| `results/raw/partC_<run_id>_default.jsonl` | Raw log. Line 1 is a header with the machine state before the run, the build info (library commits, licenses, build flags, the EPID diff) and the command. Then come the program's output lines, with every timing sample in nanoseconds. The last line is the machine state after the run. Opened in exclusive-create mode. |
| `results/raw/partC_<run_id>_build_failed.txt` | Written only if the build fails. |
| `results/partC_<date>_<host>.json` | Statistics for every row, with the machine, the build, the correctness tests and the signature sizes. |
| `results/partC_summary.md` | The correctness tests, one table per design, the signature sizes and token spend. |
| `results/partC_comparison.md` | The device operations per capture of this design and the two designs of Table 5. |

On a machine that is not a Pi, the names are `partC_DRY_RUN_NOT_PI_<date>_<host>.json`, `partC_summary_DRY_RUN_NOT_PI.md` and `partC_comparison_DRY_RUN_NOT_PI.md`, and `run_id` ends in `_DRY_RUN_NOT_PI`.

The comparison file opens with the DRY RUN line where it applies, the machine, the DAA or EPID scheme measured and whether it is DAA or EPID, and the line "Baseline wrap count is one, from Table 5: one relay hop." It then names both runs with their dates. Then, per design, each operation has its median, the row it comes from, and its modulus or curve with the stated security level:

- **This design:** Part A `sha256_file_openssl` at 30,000,000 B, variant `default`; `ecies_seven_layers`, whose AEAD is inside each layer; and the medians of `h_metadata`, `fullpackethash`, `enc_fullpackethash` and `binding_hash`.
- **Blind-signed tokens:** the same SHA-256 row; `ecies_wrap_one_relay_tokens`; token spend, no operation. Issuance is shown on its own: blind plus finalize for a batch of 20, and per token, not part of the capture.
- **DAA or EPID signature:** for each scheme, the same SHA-256 row, `ecies_wrap_one_relay_sig` and `sign`.

The file gives no total for any design. The paper does not fully specify their packet structures.

### Correctness tests

The program runs these tests before timing anything. If any test fails, it prints the failure, exits with status 2 and times nothing.

- Part A's HKDF-SHA256, X25519 and AES-256-GCM known-answer tests.
- RFC 9474 Appendix A test vectors for both variants: encoded message, blinded message, inverse, blind signature and signature. The vectors use an RSA-4096 key. The client's test entry point takes the salt and the blinding factor r as inputs; r is the inverse of the vector's `inv`. The timed path draws both from OpenSSL's random number generator. The vectors come from the copy of RFC 9474 Appendix A in Cloudflare's CIRCL repository, `blindsign/blindrsa/testdata/test_vectors_rfc9474.json.gz` at commit `31be93db4772d9482a06c44eb2ed134fdacd2a2b`. `credential/rfc9474_vectors.h` holds them.
- For each modulus and variant: blind, the issuer signs, finalize. The signature verifies. A modified signature and a modified message are rejected.
- ECDAA: a full Join in software. The issuer checks the member's proof and rejects it against a different nonce. The member checks the credential, and a credential for another member key is rejected. ECDAA ships no test vectors. Its own test suite runs in `fetch_and_build.sh`, which exits with an error if any of its tests fails.
- EPID: the SDK's stored signature `grp_x/member0/sig_sha256_rndbase_msg0` verifies on "msg0" and is rejected on "msg1" and with one byte flipped. The member creates a join request.
- For each scheme: a signature over a 32 B ContentHash verifies with the library's verifier. A modified message and a modified signature are rejected. Two signatures on the same message differ.
- Each relay wrap: the first relay opens it and reads the routing code and payload. A wrong key and a modified ciphertext are rejected.

### What is not measured

- The issuer's blind signing, and the issuer round trip at issuance.
- Token spend, which is no operation.
- Verification of a token or a signature. It runs only in the correctness tests.
- Either design over the relay layer: the relay path, holds and network time.
- A TPM. Signing is software only.
- EPID non-revoked proofs, which a signature revocation list adds.
- Energy use.

### Limitations

- **One machine.** The results describe one Raspberry Pi 4 Model B.
- **Core class.** The paper's calculation is for a Cortex-A8 class core. The Cortex-A72 is out of order and runs at 1.5 GHz.
- **No TPM.** Signing is software only. A TPM-based DAA splits the work between the chip and the host.
- **Security levels differ across rows.** RSA-2048: 112 bits. RSA-3072: 128 bits. Both figures are OpenSSL's `EVP_PKEY_get_security_bits`. X25519, in the relay wraps: 128 bits, from the same call. FP256BN: about 100 bits, from AMCL's documentation. EPID 2.0: the SDK states none.
- **RSA-2048** is the size RFC 9578 specifies. RSA-3072 is measured for comparison.
- **Baseline wrap count.** The relay wrap rows use a baseline wrap count of one, from Table 5.
- **No issuer round trip, relay path or network time** is measured.
- **ECIES.** The wrap rows use Part A's ECIES code, with the differences from the specification listed in Part A's Limitations.
- **Build flags differ by library.** The Part C program is built with `-O2`, AMCL with `-O2`, ecdaa with `-O3` and the EPID SDK with `-Os -fno-strict-aliasing`. Each is the library's default, apart from the EPID change above.
- **EPID SDK build.** The EPID SDK is built with GCC at its default `-Os`, with `-Werror` removed and `-fno-strict-aliasing` added, and every raw log records the diff.
- **EPID keys** come from the SDK's test data, because the SDK has no issuer.
- **Libraries.** The results depend on the installed OpenSSL and libsodium. Both are recorded in every raw log.

## Licence

The source files in this folder carry an Apache-2.0 header. See `LICENSING.md` at the repository root.
