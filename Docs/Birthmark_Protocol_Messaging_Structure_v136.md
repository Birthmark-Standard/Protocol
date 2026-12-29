# Birthmark Protocol Messaging Structure v136

**Notation.** `||` = concatenation. `AEAD(k; m)` = AES-256-GCM. `MAC` = HMAC-SHA256. `Sign(sk; m)` = ML-DSA-44. `HybridEnc(pk; m)` = hybrid key encapsulation (X25519 and ML-KEM-768) to a destination's public key, followed by AES-256-GCM under a key derived with HKDF-SHA256, with a distinct info string for each layer. TLS = hybrid TLS 1.3 (X25519MLKEM768 group).

**Terms.** This specification uses the terms of the Protocol paper (v185) and the Integration paper (v69). A **Registry Node** is a consortium member's node, and that member is its **operator**. A Registry Node can serve as a first relay, second relay, C, F, I or gatekeeper, and it takes part in registry consensus. A validator is not a Registry Node. An item marked **open** is not decided. Open items are listed at the end.

## Parties and keys

Every key has one purpose. No key is used both to decrypt and to sign, and no key serves two purposes.

| Party | Key | Type | Purpose | Held or known by |
| --- | --- | --- | --- | --- |
| Device | Cred\_HW | 32 B secret | Derives the header and token key for each transaction. A CMPS holds Cred\_SW instead | Device and its validator (member list) |
| Device | key\_ref | 8 B identifier | Names the member list | Device, C, validator |
| Device and validator | k | AEAD key, one token | Encrypts the claim and binding hash | Derived by both |
| Device | BlindShare\_key | AEAD key, one transaction | Wraps FullPacketHash from the validator | Device, C, gatekeepers |
| Validator V | V-sign\_sk / pk | ML-DSA-44, member of V-Ring | Signs verdicts | V; C and gatekeepers hold V-Ring |
| Destination (C, F or I) | Channel Key | Master secret, and one hybrid key pair for each routing table line | Terminates the credential packet (as C) or a content packet (as F or I) | Devices hold the public key on the line |
| First relay | TLS key | ML-DSA-44 | Authenticates the first hop | Public key pinned in the server list |
| Each pair of servers that exchange messages | Server Transit Key | Symmetric, agreed by authenticated post-quantum key agreement | Encrypts every leg between the two | The two servers |
| C-eligible nodes | C-Ring key | One ML-DSA-44 key shared by every member | Signs FullPacketHash and the verdict | Active gatekeepers do not hold it; gatekeepers, F and I verify it |
| Gatekeeper | GK-sign\_sk / pk | ML-DSA-44 | Countersigns match board postings | F, I |
| F or I, with each Registry Node | Registry MAC key | 32 B MAC | Authenticates a registry submission | The server and that node |
| Foundation | Date-range keys | AEAD keys | Encrypt the linking value in the C, F and I logs | Foundation; released to an investigator |

**Server Transit Keys belong to pairs of nodes, not roles.** A, B, C, D, E, F, G, H and I are per-transaction positions, and any Registry Node can hold any of them, subject to the role rules below. "A--B transit" means the key shared by the two nodes that hold those positions for a transaction. The validator shares one with each C.

**Channel Keys belong to nodes, not roles.** A destination uses the same master secret, and so the same line keys, whether it serves as C, F or I. It tells CredP from a content packet by the type byte at the start of the plaintext. All three plaintexts are 139 bytes (see Layer contents).

**Per-transaction values** (fresh each transaction, never reused):

- `n`: 128-bit content nonce. Goes only to F and I.
- `j`: the count of the device's transactions on the send date. The device keeps it in storage that survives a restart.
- `h`: 16-byte header and `k`: token key. `x = MAC(Cred_HW; date || j)` with the send date; `h` = the first 16 B of `SHA-256("h" || x)`; `k` = `SHA-256("k" || x)`. The token holds no date and no nonce.
- `claim` (the Processing Claim): two bytes. Zero for a hardware capture. For an edit it holds the five tool-class bits of the tools applied since the raw capture, the parent record's undeclared-change bit and the Deviation Score. The encoding of the Deviation Score is **open**. Goes only to V, inside the token.
- `verdict` (the Modification Verdict): one byte, derived by V as `judge(claim)`. Six Modification Flag bits (five tool-class bits and one for undeclared change) and a two-bit deviation bucket. Zero for an unedited capture. A verdict with a Modification Flag bit set is a flagged record, not a rejection. The bucket is opaque to the protocol. Bit positions are **open**. The device never sends a verdict.
- `BlindShare_key`: 256-bit AEAD key. It goes to C inside CredP, and from C to the gatekeepers. It never goes to V.
- `binding_hash`: 32 bytes, `SHA-256(Enc_FullPacketHash)`. Goes only to V, inside the token.
- `mark`: the publication mark (see Publication marks and the delay setting).

**C-Ring:** the nodes eligible to serve as C, which excludes the active gatekeepers. Every member holds the same signing key, so σ\_C does not name which member served as C.

**V-Ring:** the public keys of every registered validator. At launch it has one member, so σ\_V is a plain ML-DSA-44 signature that names the validator. A construction for several validators is **open**.

## Device-side construction

The device builds one credential packet (CredP) and two content packets (ContP\_F and ContP\_I) per transaction. It signs nothing. It builds the token at send time, not at capture.

1. `ContentHash = SHA-256(image data)`. EXIF and other metadata are outside it. Each candidate image of a capture (RAW, ISP-processed, adjusted) runs its own transaction.
2. `n` ← 128-bit random.
3. `FullPacketHash = SHA-256(ContentHash || n || flags || [h(metadata)] || [parent ContentHash])`. `flags` is one byte: bit 0 set if h(metadata) is present, bit 1 set if the parent ContentHash is present, other bits zero.
4. Derive `h` and `k` from Cred\_HW, the send date and `j`.
5. `BlindShare_key` ← 256-bit random. `Enc_FullPacketHash = AEAD(BlindShare_key; FullPacketHash)` with a fixed AEAD nonce, which is safe because the key is single-use. `binding_hash = SHA-256(Enc_FullPacketHash)`.
6. `T = h || AEAD(k; claim || binding_hash)`, 66 bytes. For an edit the CMPS derives `h` and `k` from Cred\_SW.
7. `CredP = HybridEnc(pk_C; type || T || key_ref || FullPacketHash || BlindShare_key)`, where pk\_C is the key on the line chosen for C and `type` is one byte that marks a credential packet. 139 B of plaintext, 1,275 B encrypted.
8. `ContP_F = HybridEnc(pk_F; type || flags || ContentHash || n || [h(metadata)] || [parent ContentHash] || zeros)`, and ContP\_I the same under pk\_I. `type` marks a content packet. Zero bytes fill the plaintext to 139 B, so ContP is 1,275 B encrypted, the same as CredP, with or without optional fields.
9. Send `rc_C || mark || CredP`, `rc_F || mark || ContP_F` and `rc_I || mark || ContP_I` to the first relays A, D and G, each over its own new TLS connection with no session resumption. `rc_X` is the 16-byte routing code on the line chosen for destination X.

Every random value on the device is drawn as set out in the Integration paper, Section 3.11.

### Operation count per transaction

| Operation | Count | Notes |
| --- | --- | --- |
| Hybrid key encapsulations | 3 | CredP, ContP\_F, ContP\_I |
| TLS 1.3 connections | 3 | One to each first relay, ML-DSA-44 verification each |
| MAC | 1 | For `h` and `k` |
| AEAD over small inputs | 2 | Enc\_FullPacketHash and the token |
| SHA-256 over the image data | 1 per image | Dominant cost: about 430 to 600 ms for 25 to 35 MB (calculated, Integration Section 8) |

The post-quantum cryptography is estimated at 24 to 28 ms per submission on the slowest device class considered (Integration Section 8). No figure is measured on a device.

## Role selection and path disjointness

A transaction uses three paths: a credential path (A → B → C) and two content paths (D → E → F and G → H → I). A, D and G are first relays, and B, E and H are second relays. The three active gatekeepers serve every transaction.

1. **Gatekeepers:** the three currently active gatekeepers, a known rotating set, serve every transaction. They never serve as C, F or I.
2. **Lines:** the device chooses its three paths by choosing three lines of the device routing table (see Routing tables). A line fixes a first relay, a routing code and a destination. The second relay behind it is known only to the table builder and the line's relays. A line has no role: the device decides at use which line is the credential path and which are the content paths.
3. **C:** the device excludes every line whose jurisdiction tag equals its validator's jurisdiction tag, then chooses the credential line from the rest. The validator-to-tag map in the device routing table gives that tag.
4. **F and I:** the other two lines, chosen among all lines, with distinct operators checked by pseudonym. The device skews this choice toward its validator's jurisdiction tag, by an amount the table fixes, so that the destination tags a first relay sees follow the shares of lines in the table. Lines carry no role and C never uses that tag, so without the skew it would appear at about two-thirds of its expected frequency. The builder gives every destination server the same number of lines, so the share of lines in a tag is also the share of servers, and it keeps the share of lines in any one tag at or below two-thirds.
5. **First relays:** A, D and G are outside the jurisdiction the device operates in, because they are the only servers that see its network address. Each first relay carries a jurisdiction tag in the server list of the device routing table.
6. **Distinctness the device checks:** A, D and G carry three different operator pseudonyms (from the server list), and so do C, F and I (from their lines). An operator pseudonym names an operator, not a server, so two servers run by the same operator never fill two of these roles.
7. **Distinctness the builder guarantees:** in every line the first relay, the second relay and the destination are on three different operators, and no destination is a gatekeeper.

**Coincidences the design allows.** The device cannot compare a first relay with another path's destination, because any such check would let a holder of the device routing table read the destination's identity. Two coincidences can therefore occur. First, a second relay can coincide with another path's second relay, first relay or destination. It receives ciphertext of one size class and cannot tell which channel a packet belongs to. Second, a first relay can coincide with the destination of another path in the same transaction, for example A with F. That node then holds the device IP of one packet and the decrypted payload of another. The two packets share no value, so the only join between them is timing (see Hold timing). A first relay is never on the same operator as the destination of its own path, because the builder rules that out inside each line. Because A, D and G are three different operators, no operator receives more than one of the device's three packets as first relay.

**An active gatekeeper may serve as a first relay (A, D or G) for a different transaction.** It never serves as a destination. This carries no correlation risk: a first relay sees the routing code and an opaque payload. With the device routing table it can also read the line the code belongs to, which gives the destination's Channel Key, operator pseudonym and jurisdiction tag. It does not learn the destination's identity. The three packets have one length, so size does not tell it whether a packet is a credential or a content packet. For the publication mark, see Open items.

## Routing tables

Routing uses a device routing table, which every device holds, and a small relay routing table in each relay.

**Device routing table.** The table builder publishes it for one routing-code generation. It contains:

- A server list: for each first relay, its address, its pinned ML-DSA-44 key, its jurisdiction tag and its operator pseudonym.
- One line per routing code: the first relay (a reference to the server list), the 16-byte routing code, the destination's Channel Key (a hybrid public key of its own for that line, 1,216 B), the destination's operator pseudonym and the destination's jurisdiction tag.
- A map from each validator to a jurisdiction tag. Tags are merged so that each covers more than one validator once more than one is registered.
- The generation number. Whether the generation also selects V-Ring is **open**.

The table does not name the second relay or the destination server. It has the same format for every manufacturer.

**Operator pseudonym.** A short value per operator, fresh each generation and identical on every line and server-list entry of that operator. The device uses it only to check that C, F and I differ and that A, D and G differ. Every holder of the table can see which lines share an operator.

**Channel Key.** Each destination holds a master secret. For each line the builder draws a random seed and sends it to the destination. The destination derives the line's hybrid key pair from its master secret and the seed, and returns only the public key. The builder never learns a decryption key. The destination tries the keys of its lines on a packet until the AEAD tag accepts one. A holder of the table who ties two lines to one destination must tell keys derived from one master secret from independently generated ones. A table holder who sends a packet to a candidate server learns nothing from a reply, because a server discards without replying any packet it cannot decrypt. The key-derivation function is not analyzed.

**Relay routing tables.** Each relay holds only the codes it takes part in. The first relay's entry gives the second relay. The second relay's entry gives the destination. The destination holds no entry.

**What each party learns from a routing code.**

| Party | Learns | Does not learn |
| --- | --- | --- |
| First relay, with the device routing table | The line: its key, pseudonym and jurisdiction tag; the second relay | The destination's identity; whether the packet is a credential or a content packet; whether the device uses the delay |
| Second relay | The previous relay and the destination; the publication mark | The device IP; the credential or content; whether the packet is a credential or a content packet |
| Destination | Nothing about the line | Which first relay |
| Table builder | Every route | — |

**Rebuilds.** The triggers are gatekeeper rotation, pool changes and device routing table updates. A rebuild uses fresh routing codes, fresh per-line seeds and fresh pseudonyms, and the old generation drains. How long an old generation stays routable is **open**.

## Submission bundles and filler

- Every device sends **30 packets every 15 minutes**, from a random start time of its own. The 30 packets are 10 submissions of three.
- **Mark split:** in every bundle, on every device, 8 submissions carry an ordinary mark and 2 carry the 24-hour mark. All three packets of a submission carry the same mark. The split may change in implementation.
- A waiting capture takes a place in the next bundle that matches the device's delay setting. Filler takes every other place. Captures that do not fit go in later bundles, in order. A device sends up to 32 captures an hour with the delay off and 192 a day with it on.
- A bundle is sent whether or not it holds a capture.
- A **filler submission** carries a genuine token and content hashes that do not match, so no content is confirmed and no record forms. It takes the full path of a real submission and is treated the same at every party. No server is told which submissions are filler.
- Filler draws its claim from the real mix of claims. How a device learns the mix is **open**.
- A filler submission consumes a header. A device uses 960 headers a day. Each gatekeeper checks 960 submissions per device per day.
- A content channel server drops filler when no quorum matches within 2 hours, and must not tell the match boards what it matched.

A device implementation needs three behaviors: send every bundle, fill it, and pad.

## Publication marks and the delay setting

- Publication marks fall at **5, 20, 35 and 50 minutes past each hour**.
- The device picks the first mark at least 15 minutes ahead and writes it into all three packets, beside the routing code and outside the encryption to the destination. It is encrypted on every link (TLS to the first relay, Server Transit Keys between nodes). Both relays can read it. The field size and encoding are **open**.
- Every second relay (B, E, H) does not start its hold before the mark.
- The second relay replaces the mark field with zeros of the same size before forwarding. C, F and I never receive the mark.
- C starts the gatekeeper fan-out on its own draws, with no mark rule.
- The registry publishes every 15 minutes.

**Delay setting.** Off by default. A user can turn it on for all captures of a device. Its records then publish once every 24 hours. The length is the same for every device that uses it. A delayed submission carries the 24-hour mark, and second relays hold it for up to 24 hours. After the mark, each second relay releases the delayed submissions it holds in small batches, in random order (never first in, first out), until none is left. The batches must empty the queue soon enough for the three packets of a submission to meet within the 2-hour match window. The time of day of the 24-hour mark is **open**.

## Per-leg message table

There are 19 legs per transaction on the wire, plus match board reads by F and I. Every leg except the board postings and the registry submissions is padded inside its encryption to a size drawn uniformly from the class of its path:

| Class | Size | Legs |
| --- | --- | --- |
| Relay path | 1,340 to 1,380 B | CredP-1 to 3, ContP-1 to 3 |
| Validator | 2,480 to 2,520 B | CV-1, CV-2 |
| Gatekeeper fan-out | 4,960 to 5,000 B | GK |

Sizes marked \* depend on an estimate or on the assumed 20 Registry Nodes. No size includes the TLS handshake or lower network layers. Sizes exclude the publication mark field, whose size is open.

| Leg | From → To | Contents | Encrypted under | Receiver learns | Raw size |
| --- | --- | --- | --- | --- | --- |
| CredP-1 | Device → A | rc\_C, mark, CredP | TLS to A | Device IP; rc\_C | 1,313 B\* |
| CredP-2 | A → B | rc\_C, mark, CredP | A--B transit | A's address; rc\_C | 1,319 B\* |
| CredP-3 | B → C | Zeroed mark, CredP | B--C transit | B's address; T (opaque), key\_ref, FullPacketHash, BlindShare\_key | 1,303 B\* |
| ContP\_F-1 | Device → D | rc\_F, mark, ContP\_F | TLS to D | Device IP; rc\_F | 1,313 B\* |
| ContP\_F-2 | D → E | rc\_F, mark, ContP\_F | D--E transit | D's address; rc\_F | 1,319 B\* |
| ContP\_F-3 | E → F | Zeroed mark, ContP\_F | E--F transit | E's address; flags, ContentHash, n, optional fields | 1,303 B\* |
| ContP\_I-1 to 3 | Device → G → H → I | As ContP\_F-1 to 3, with rc\_I and ContP\_I | TLS to G; G--H and H--I transit | As for F | 1,313\* / 1,319\* / 1,303\* B |
| CV-1 | C → V | tx\_id, T, key\_ref, Enc\_FullPacketHash | C--V transit | Header, claim, binding\_hash, Enc\_FullPacketHash | 166 B\* |
| CV-2 (verdict) | V → C | tx\_id, verdict, σ\_V | C--V transit | The verdict and σ\_V | 2,465 B |
| CV-2 (reject) | V → C | tx\_id, REJECTED. No signature | C--V transit | Rejection. Padded to the verdict's size | 2,465 B |
| GK (three legs) | C → each gatekeeper | FullPacketHash, verdict, σ\_V, BlindShare\_key, σ\_C | C--gatekeeper transit | FullPacketHash, verdict, that a V-Ring member and a C-Ring member signed | 4,933 B |
| Post (three legs) | Each gatekeeper → its match board | FullPacketHash, verdict, σ\_C, σ\_GK | Registry Node access only | — | 4,873 B |
| Reg-F, Reg-I | F, I → Registry Node | ContentHash, verdict, flags, [h(metadata)], [parent ContentHash], one MAC for each Registry Node | Transit to the node | The submitted fields; which server submitted | 702 B\*, plus 32 B per optional field |

**Signatures and MACs:**

- `σ_V = Sign(V-sign_sk; verdict || Enc_FullPacketHash)`, 2,420 B. Produced for every verdict, **not** on rejection.
- `σ_C = Sign(C-Ring key; FullPacketHash || verdict)`, 2,420 B.
- `σ_GK = Sign(GK-sign_sk; FullPacketHash || σ_C)`, 2,420 B.
- Each of F and I sends a MAC for each Registry Node, under the key it shares with that node, over `ContentHash || verdict || flags || [h(metadata)] || [parent ContentHash]`. A node checks its own MAC at intake, before the entry can enter a block, and drops the MACs.
- σ\_V, σ\_C and σ\_GK never reach the registry. σ\_V and σ\_C both cover the verdict, so no party after V can change it.

`tx_id` is 16 random bytes generated by C per transaction.

**Public verification** is not part of a transaction: a verifier sends a locally computed ContentHash to the registry and receives the record, if one exists.

## Packet layouts by leg

### Envelope

| Layer | Used for | Overhead | Construction |
| --- | --- | --- | --- |
| Token | T, to V | 16 B header and 16 B tag | `h || AEAD(k; ...)`. The header is in the clear |
| Channel Key | CredP, content packets | 1,136 B: ML-KEM-768 ciphertext 1,088, X25519 public key 32, tag 16 | HybridEnc |
| First hop | Device → first relay | About 22 B of record overhead | TLS 1.3 |
| Server transit | Every leg between servers | 28 B: nonce 12, tag 16 | AEAD under the Server Transit Key |

**Padding.** The plaintext of a padded leg is a 2-byte length prefix, the payload, then padding up to the drawn wire size less the layer overhead. A relay forwards the payload without validating it. The relay sees the payload length, which is why the three packets are padded to one length inside the Channel Key layer. A server discards without replying any packet it cannot decrypt or parse. V is the exception: it replies REJECTED to C for a credential-level failure.

### Layer contents

| Layer | Fields in order (bytes) | Plaintext | Encrypted |
| --- | --- | --- | --- |
| T | inside: claim 2, binding\_hash 32 | 34 B | 66 B with the header |
| CredP | type 1, T 66, key\_ref 8, FullPacketHash 32, BlindShare\_key 32 | 139 B | 1,275 B |
| ContP\_F or ContP\_I | type 1, flags 1, ContentHash 32, n 16, [h(metadata) 32], [parent ContentHash 32], zeros 89, 57 or 25 | 139 B | 1,275 B |
| Enc\_FullPacketHash | FullPacketHash 32, tag 16 | 32 B | 48 B |

### Legs

Relay-path sizes are the same for all three packets, with or without optional fields. Reg sizes show no optional field.

| Leg | Fields in order (bytes) | Plaintext | Must not contain |
| --- | --- | --- | --- |
| CredP-1, CredP-2 | rc\_C 16, mark (size open), CredP 1,275 | 1,291 B | ContentHash, n, optional fields, verdict |
| CredP-3 | Zeroed mark (size open), CredP 1,275 | 1,275 B | As above, and the routing code |
| ContP-1, ContP-2 | rc 16, mark (size open), ContP 1,275 | 1,291 B | Cred\_HW, key\_ref, T, BlindShare\_key, FullPacketHash, verdict |
| ContP-3 | Zeroed mark (size open), ContP 1,275 | 1,275 B | As above, and the routing code |
| CV-1 | tx\_id 16, T 66, key\_ref 8, Enc\_FullPacketHash 48 | 138 B | FullPacketHash, BlindShare\_key, ContentHash, n |
| CV-2 (verdict) | tx\_id 16, verdict 1, σ\_V 2,420 | 2,437 B | Enc\_FullPacketHash, claim |
| CV-2 (reject) | tx\_id 16, status (one fixed constant for every reason) | — | Any signature |
| GK | FullPacketHash 32, verdict 1, σ\_V 2,420, BlindShare\_key 32, σ\_C 2,420 | 4,905 B | Enc\_FullPacketHash, tx\_id, key\_ref, T |
| Post (no transit encryption) | FullPacketHash 32, verdict 1, σ\_C 2,420, σ\_GK 2,420 | 4,873 B | BlindShare\_key, σ\_V, Enc\_FullPacketHash |
| Reg-F, Reg-I | ContentHash 32, verdict 1, flags 1, [h(metadata) 32], [parent ContentHash 32], MACs 640 | 674 B | FullPacketHash, n, any signature, any credential value |

The class of the validator legs and the fan-out must widen if V-Ring grows past one validator.

## Decoys during initial deployment (option)

Decoys are not part of the base design. Filler makes no record; a decoy does. Decoys are an option to protect users during initial deployment, while few devices are active (fewer than about 30). With 10 devices one attacker names a single record's device 16.9% of the time without them and 1.5% with them, against 10% and 0.9% by chance (simulation, Protocol Appendix B.3). While the option is in use:

- Two independent decoy operators in different jurisdictions produce decoy transactions, each with its own decoy credentials, added to the manufacturer's bulk credential upload so that the validator cannot tell them from devices.
- A decoy is a genuine transaction with a permanent record. Its claim and optional-field flags follow the real mix.
- A decoy operator can post a validated record for content of its choosing. No control is specified (**open**).

See the Integration paper, Section 7.7.

## Hold timing

Every hold in the table uses one lottery shape: a 10-second tick, geometric release, and unconditional release at three times the hold's mean. The gatekeeper departure lottery uses 30-second boundaries. The device holds no packet beyond the wait for its next bundle.

| Stage | Mean | Std dev | Starts |
| --- | --- | --- | --- |
| First relays (A, D, G), every path | 60 s | 51.3 s | On arrival |
| Second relay (B), credential path | 300 s | 258.7 s | At the publication mark |
| Second relays (E, H), content paths | 300 s | 258.7 s | At the publication mark |
| C, before sending CV-1 | 30 s | 25.3 s | On arrival |
| V, before sending CV-2 | 30 s | 25.3 s | On arrival |
| C, fan-out, per draw (one leg per success) | 20 s | 16.6 s | On arrival |
| Gatekeeper's own hold | 30 s | 25.3 s | On arrival |
| Gatekeeper departure bundle | 101 s | 90.9 s | After the gatekeeper's hold |
| F and I, pre-match | 120 s | 103.1 s | On arrival |
| F and I, post-match | 30 s | 25.3 s | When quorum is confirmed |
| Registry publication | Every 15 minutes | — | Shared schedule |

**Fan-out.** C does not draw an independent hold for each gatekeeper leg. The three legs share one draw per tick of C's node clock. Each successful draw sends the next leg, and the next draw starts at the following tick, so no two legs leave on the same tick. With 20 s per draw, the legs leave about 20, 45 and 70 s after the draws start. Each draw is capped at 60 s.

**Relay means.** A relay's mean depends only on its position, 60 s at a first relay and 300 s at a second. A relay knows its position for a packet, because a first relay re-encrypts the routing code with the payload and a second relay forwards the payload without it. A second relay cannot tell a content path from a credential path, because all three packets carry a mark.

**Latency and load (simulation).** Mean time from capture to publication is 54 to 55 minutes; 95% of records publish within 66 to 71 minutes; the busiest 1% of devices wait 85 to 107 minutes on average. With the delay setting the mean is 18.1 to 18.9 hours for devices that are always online. About 6% of the simulated devices take more than the 192 captures a day that the setting allows. In the daily release, content and credential channel servers receive 8.3 to 8.9 times the normal packet rate in the busiest minute. The simulation used a 24-hour mark at 12:05, one release batch a minute emptying the queue in 60 minutes, and then the second relay's 300 s hold. These three values are not final.

## Departure bundling

Once a packet's gatekeeper hold has expired, it does not leave in the next bundle automatically. At each 30-second boundary it draws for inclusion: 25% chance of boarding, 75% of carrying over. At the 12th boundary (360 seconds) it is included unconditionally. The mean wait is 101 seconds. Bundles therefore mix packets from a range of arrival times. Packets in one bundle leave at the same moment. Whether first relays also bundle is **open**.

## Registry publication

Confirmed submissions from every F and I server commit together on one shared schedule, every 15 minutes. A shared schedule governs only when the registry acts on submissions that already meet its rule of two submissions from two operators. Filler reaches no registry submission.

## Post-match lottery

F and I watch the same match boards for the same quorum. If quorum takes longer to form than their pre-match holds, both detect it at the same moment, and two submissions that arrive together mark when quorum completed. So each server draws its own delay, mean 30 s, timed from the moment it confirms quorum. It keeps the pre-match hold as well.

## Validator continuity

A validator can disappear. This section keeps its devices working with no change on the device. A planned move to another validator is different: it re-registers the devices.

**Aggregate server.** A validator that inherits the member tables of departed validators. It also serves small manufacturers and developers. C reaches it through the Validator Address Table, which lists the key references it serves.

**Backups.** Each validator's member table is backed up in encrypted form. A coalition of volunteer node operators holds the backups. A contracted legal services organization holds the decryption keys. Neither can read a backup alone.

**Release.** Suspicion triggers release, and there is no heartbeat. The coalition starts a verification by contacting the validator. If 48 hours pass with no contact, the key is released to the aggregate server.

| State | Meaning | Effect on routing |
| --- | --- | --- |
| Active | The validator serves its member lists. | key\_ref routes to the validator. |
| Suspected | Compromise is suspected. | The validator is pulled from rotation, and C stops sending to it. |
| Confirmed dark | The backup is decrypted at the aggregate server. | The old key\_ref routes to the aggregate server permanently. |
| Returned | The operator returns under a new key reference and new keys. | New keys route to the operator. Devices it served before stay with the aggregate server. |

**Verdict signing.** The aggregate server signs verdicts on migrated member lists with its own signing key. The departed validator's key is retired.

**Separation.** After the handover the aggregate server holds the migrated tables as blobs, kept apart from its production records. This is a commitment that an audit can check.

**Open:** what happens if a backup is compromised before release; whether 48 hours is the right window; how the aggregate server's concentration is bounded (Integration paper, Section 4.7).

## Checks and actions at each party

Any failed check drops the transaction and triggers that party's discard obligations. No party signs, posts or forwards after a failed check.

### Relays

- **First relay (A, D, G):** ends the TLS connection, reads the routing code, looks up the next relay, re-encrypts `rc || payload` under the transit key it shares with that relay, holds (60 s mean), forwards.
- **Second relay (B, E, H):** decrypts, looks up the destination, holds (300 s mean, starting at the publication mark), replaces the mark with zeros, forwards the mark field and payload under the transit key it shares with the destination.

### Credential channel server C

1. Decrypts CredP. Obtains T, key\_ref, FullPacketHash, BlindShare\_key.
2. Computes `Enc_FullPacketHash = AEAD(BlindShare_key; FullPacketHash)`.
3. Generates tx\_id. Holds, then sends CV-1 to the validator that key\_ref designates.
4. On **REJECTED**: drops the transaction.
5. On a **verdict**: verifies σ\_V over `verdict || Enc_FullPacketHash`. Computes σ\_C. C signs only a verdict that V issued for this transaction.
6. Sends the three GK legs one at a time (see Hold timing).
7. Writes a log entry with FullPacketHash as the index and tx\_id encrypted under the key of its date range.

### Validator V

1. Decrypts CV-1's transit layer: tx\_id, T, key\_ref, Enc\_FullPacketHash.
2. Looks up the header of T in the member list that key\_ref names. A hit identifies the device and is the membership check. A header is accepted if dated yesterday, today or tomorrow and not already consumed.
3. Decrypts the rest of T with the key for that header: claim and binding\_hash.
4. Checks that `SHA-256(Enc_FullPacketHash)` equals binding\_hash.
5. Only if every check has passed, consumes the header and writes `(tx_id, receipt date, member-list entry)` to the transaction log, in one atomic step.
6. Holds.
7. Replies with `verdict = judge(claim)` and σ\_V, or REJECTED with no signature.

The validator precomputes a few headers for each device each day and extends them once it sees the device. The look-ahead is a deployment parameter and must cover 960 headers a day for each device. A device that sees no record resubmits with a new token and key. A device that loses `j` or falls out of step re-registers.

### Gatekeeper

1. Decrypts its GK leg.
2. Recomputes `Enc_FullPacketHash` from BlindShare\_key and FullPacketHash, and verifies σ\_V against V-Ring.
3. Verifies σ\_C against the current C-Ring key.
4. Holds, then waits for the departure bundle lottery.
5. Posts `(FullPacketHash, verdict, σ_C, σ_GK)` to its match board.

Gatekeepers treat filler as real submissions.

### Content channel servers F and I

1. Decrypt the last content leg, then ContP with the line key that accepts it. Read the type byte, then the fields the flags byte names, and ignore the bytes after them.
2. Compute `FullPacketHash′` from the fields and the flags byte in the packet.
3. Hold (pre-match), then check the match boards.
4. Proceed once FullPacketHash′ appears with the same verdict on at least two boards, each with a valid σ\_GK and σ\_C. If no quorum forms within 2 hours, drop. Do not tell the boards what matched.
5. Check the verdict against the record's parent: reject a record with no parent ContentHash and a nonzero verdict, and a record whose Modification Flag bits do not include every bit set in its parent's record.
6. Hold (post-match), then submit Reg-F or Reg-I with a MAC for each Registry Node, for the next registry publication.
7. Keep a match log with ContentHash as the index and FullPacketHash encrypted under the key of its date range.

### Registry

1. Each Registry Node checks its own MAC on a submission at intake.
2. Finalizes a record once two submissions from servers of two different operators agree on every field.
3. A ContentHash already on the registry is matched to the existing record, not re-posted.
4. Stamps the record with a coarsened timestamp.

## Discard and retention obligations

The records that survive a transaction are the three logs, the validator's transaction log, the match board postings and the finalized registry record. Nothing else is kept per transaction.

| Party | Must discard | When | May retain |
| --- | --- | --- | --- |
| First and second relays | Routing code, and any record of which code went with which packet | On forwarding | Operational logs with coarse timestamps only |
| C | T, key\_ref, BlindShare\_key, Enc\_FullPacketHash, verdict, σ\_V, plaintext tx\_id | After the last GK leg is sent, or at once on rejection or failure | Log: FullPacketHash index, tx\_id encrypted |
| V | claim, verdict, Enc\_FullPacketHash, σ\_V | After sending CV-2 | Consumed-header marks until the date leaves the window. Transaction log entry `(tx_id, receipt date, member-list reference)` for up to 3 years. No time of day, no hash |
| Gatekeeper | BlindShare\_key, Enc\_FullPacketHash, σ\_V | After posting, or at once on failure | Its posting on its match board |
| Match board | — | — | Postings, for 2 hours |
| F, I | n, FullPacketHash′ in the clear, and ContentHash if not submitted | After submitting, or on quorum timeout | Match log: ContentHash index, FullPacketHash encrypted, up to 3 years |
| Table builder | Seeds and drained routes | After the drain period (**open**) | The current routing table |
| Foundation | A date-range key | After three years. Destroying it deletes that range's entries at every server | Date-range keys |

**Investigation.** An investigator who holds a date range's key decrypts FullPacketHash from an F or I log and asks every server to search its log. The server that served as C returns the tx\_id once it has verified the investigator's authorization, and the validator's transaction log maps the tx\_id to a member-list entry.

**Audit.** A submitter supplies ContentHash, n and any optional fields from their own past transaction. The governance body recomputes FullPacketHash and searches the named parties' systems for any copy outside the logs listed above.

## Observables per party

Each row assumes that party's full state is exposed, keys included. See Protocol paper Table 3 for the formal basis.

| Party (fully exposed) | Holds | Cannot determine |
| --- | --- | --- |
| Registry observer | ContentHash, verdict, optional fields, coarse timestamp | Device; manufacturer |
| First relay | Device IP; timing; routing code; next relay; opaque payload; the line's key, pseudonym and tag | Credential; content; destination identity |
| Second relay | Previous relay; destination; the publication mark | Device IP; credential; content |
| C | T (opaque), key\_ref, FullPacketHash, BlindShare\_key, verdict, σ\_V, tx\_id, its log | Cred\_HW; ContentHash |
| V | Cred\_HW, member lists, claim, verdict, Enc\_FullPacketHash, tx\_id, transaction log | FullPacketHash; ContentHash |
| Gatekeeper | FullPacketHash, verdict, Enc\_FullPacketHash, BlindShare\_key, σ\_V, σ\_C | Cred\_HW; ContentHash |
| Match board reader | FullPacketHash, verdict, σ\_C, σ\_GK | Device; ContentHash |
| F or I | ContentHash, n, FullPacketHash′, verdict, optional fields, match log | Credential; manufacturer |
| Global passive observer | Sizes and timing only | Everything readable |

Filler is in every party's traffic. No single party tells a filler packet from a real one with the same mark (simulation, Protocol Appendix B.6). Where no device uses the delay, the relays know that the 2 places with a 24-hour mark hold filler. These are the same 2 places on every device, so this names no device. A content channel server learns that a packet was not matched after the fact.

### Two-party combinations that correlate (outside the single-server claim)

- **V + C**, linked through tx\_id or Enc\_FullPacketHash.
- **V + any one gatekeeper**, linked through Enc\_FullPacketHash.

**The verdict is a public attribute of the content.** It partitions the record population: a party that sees a verdict few records share has fewer candidates.

**Network identity.** Only the first relays see the device IP. A first relay that is also the destination of another path in the same transaction can join the two only by timing.

## Registry record

A finalized record is **42 bytes** for a capture with no optional fields. Each optional field, the metadata hash and the parent ContentHash (edits only), adds 32 bytes: 74 bytes with one, 106 bytes with both.

| Field | Size | Notes |
| --- | --- | --- |
| ContentHash | 32 B | SHA-256 of the candidate image |
| verdict | 1 B | V's verdict: a 6-bit Modification Flag and a 2-bit deviation bucket (four classes), zero for an unedited capture. |
| flags | 1 B | Which optional fields follow: bit 0 h(metadata), bit 1 parent ContentHash, other bits zero |
| Timestamp | 8 B | Posting time, coarsened |
| h(metadata) (optional) | 32 B | Enables selective disclosure without putting values on-chain |
| Parent ContentHash (optional, edits only) | 32 B | Lets holders of both images check the relationship directly |

The record contains no device identifier, no manufacturer identifier, and no identity of C or a gatekeeper. It names neither F nor I and holds no signature. σ\_V never leaves C and the gatekeepers, and σ\_C and σ\_GK stay on the match boards. The MACs of F and I, which cover every field of the submission, are checked and dropped by the Registry Nodes at intake.

**Sibling records:** one candidate image per transaction means a capture producing several candidate images (raw, ISP-processed, an adjustment) runs each through its own separate transaction, so their records may finalize close together. A registry observer could then link them to each other, though not to a device.

## Software-validator flow (summary)

An edited image uses the same 19 legs as a capture. The Certified Media Processing Software (CMPS) takes the device role, and its developer's server is V. The CMPS holds a 32-byte software credential, Cred\_SW, which it generates at install and registers with its developer's validator. It derives the header and token key from Cred\_SW as a device does from Cred\_HW. Registration and attestation are set out in the Integration paper, Section 5.1.

1. The CMPS opens a file that verifies against the registry and keeps its ContentHash as the parent.
2. It tracks every tool used and its intensity until save.
3. At save, it replays the recorded tools on patches of the parent image, compares each Predicted Result with the saved image, and combines the comparisons into the Deviation Score. Patch locations are chosen unpredictably, after edits are final.
4. It submits a new transaction for the saved image.
5. The claim carries the five tool-class bits, the parent record's undeclared-change bit and the Deviation Score. V judges it and returns the verdict.

**Requirements and limits:**

- The parent ContentHash travels only in the content channel. In the credential channel it would give the developer's validator the user's credential next to the parent ContentHash.
- A declared operation that adds or changes content cannot be replayed. It sets the content class bit and is left out of the Deviation Score.
- A software credential is not rooted in hardware, so an edited record carries a weaker guarantee than a capture.
- The developer's validator runs the judgment software and applies the threshold, and no second party checks each judgment. The rules are published, so they can be audited.

## Open items

1. **Publication mark field:** its size and encoding. A first or second relay can change the mark, for example to release a delayed submission early. No check is specified.
2. **24-hour mark:** its time of day and encoding. The mark time plus the time to empty the queue must fall before midnight, or V can reject a header as too old.

   **Batched release:** batch size and interval, and whether the 300 s second-relay hold also applies to a delayed submission.
3. **Claim mix for filler:** how a device learns it.
4. **Match boards:** the rule that content servers do not report what they matched has no control.
5. **V-Ring** with several validators, and whether the table generation selects it.
6. **Encodings:** Deviation Score, verdict bit positions, key-derivation info strings.
7. **Routing:** how long an old generation drains; whether first relays bundle; whether it is acceptable that table holders see which lines share an operator.
8. **Decoys:** the control on decoy operators' records.
9. **Validator continuity:** items listed in that section.
