# Detailed Technical Report: Matched-CZ Workload-Regime Execution & Post-Measurement Calibration on Live IQM Crystal Processors

## 1. Experimental Design & Matched-`CZ` Protocol (`20` Live Jobs, `80` PUBs, `41,984` Shots, `19.25` Credits)

- **Processors & Calibration Windows (`2026-12-13 UTC`):**
  - **`iqm_garnet` (`20Q` Square-Lattice Crystal, `0.50` credits/billed second):** Calibration Set `07812df3-2b4e-485c-869d-c38f5e4afb33`, `13` completed jobs (`1` `10`-PUB pre-execution characterization screen + `12` benchmark jobs), `36` PUBs, `27,136` physical shots, `7.00` settled credits. Benchmark jobs executed in mirror-counterbalanced order (`Forward` on `10Q`, `Reverse` on `12Q`) at `2,048` matched shots per arm.
  - **`iqm_emerald` (`54Q` Square-Lattice Crystal, `0.75` credits/billed second):** Calibration Set `c4624b70-b1e9-4087-b01e-8aee0dd59b8e`, `7` completed jobs (`1` `10`-PUB pre-execution characterization screen + `6` co-batched benchmark jobs), `44` PUBs, `14,848` physical shots, `12.25` settled credits. Because `54Q` Station Control compilation incurs `~1.9 s` server startup per submitted batch, co-batching `[10Q Pocket, 12Q Core-Bath]` inside one job per arm (`1,024` matched shots/workload = `2,048` shots/job) amortized server compilation startup once per arm while guaranteeing identical execution windows across both widths.
- **Logical Workloads (`100.0%` Identical Compiled `CZ` Counts Across All Arms):**
  - **`crystal_pocket_10q` (`10Q` Active-Space Pocket Hotspot Interference):** `44` logical `CX` gates (`46.0` compiled native `CZ` gates across every tested arm on both `iqm_garnet` and `iqm_emerald`); ideal Shannon entropy `3.928156` bits; ideal global parity `<Z^10> = +0.252778`.
  - **`crystal_core_bath_12q` (`12Q` Coupled Core-Bath Trotter Interference):** `51` logical `CX` gates (`53.0` compiled native `CZ` gates across every tested arm on both `iqm_garnet` and `iqm_emerald`); ideal Shannon entropy `4.061069` bits; ideal global parity `<Z^12> = +0.107040`.
- **Zero-Extra-Job Post-Measurement Calibration Isolation:** Every Prometheus hardware execution (`Sampling Execution`, `Expectation Ensemble`, `Client-Timed Control v2`, and `Client-Timed Control v1`) is reported **both** as `100%` unmitigated raw physical shot counts (`Raw Hardware`) and after post-measurement readout calibration (`Calibrated`) parameterized strictly from the single `10`-PUB (`2,560`-shot) pre-execution characterization job per processor (`0` additional calibration jobs).

---

## 2. Complete Cell-by-Cell 10-Arm Benchmark Matrices (`40` Evaluated Cell-Arms, Zero Placeholders)

### 2.1 Cell 1: `iqm_garnet` (`20Q`) - `10Q` Active-Space Pocket Interference (`2,048` Shots/Arm, Forward Order, `46.0` Matched `CZ`, Ideal Entropy `3.9282` Bits, Ideal `<Z^10> = +0.2528`)

| Execution Arm | IQM Resonance Job ID | PUBs | Shots | `CZ` (↓) | `PRX` (↓) | Client `delay` (↓) | `F_B` (↑) | `F_H` (↑) | `D_KL` Bits (↓) | `TVD` (↓) | `HOP` (↑) | `XEB` (↑) | Entropy Bits | `|Delta <Z^K>|` (↓) | `%` `F_H` vs. Best Stock (↑) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Prometheus Sampling Execution (Calibrated) | `01a270a4-d017-722b-94ba-8a2e4ce5237e` | `1` | `2048` | **`46.0`** | `193.00` | **`0.0`** | **`0.7686`** | **`0.5907`** | **`0.8740`** | **`0.4683`** | `0.9242` | **`52.78`** | `6.2474` | `0.1588` | **`+33.9%`** |
| Prometheus Sampling Execution (Raw Hardware) | `01a270a4-d017-722b-94ba-8a2e4ce5237e` | `1` | `2048` | **`46.0`** | `193.00` | **`0.0`** | `0.7223` | `0.5217` | `1.0795` | `0.5381` | `0.8950` | `43.75` | `6.7292` | `0.1961` | `+18.2%` |
| Prometheus Expectation Ensemble (Calibrated) | `01a270b1-15f3-723d-be3f-4aa726631fbe` | `4` | `2048` | **`46.0`** | **`184.50`** | **`0.0`** | `0.6786` | `0.4605` | `1.2918` | `0.5959` | `0.8856` | `39.03` | `7.2414` | `0.1864` | `+4.3%` |
| Prometheus Expectation Ensemble (Raw Hardware) | `01a270b1-15f3-723d-be3f-4aa726631fbe` | `4` | `2048` | **`46.0`** | **`184.50`** | **`0.0`** | `0.6313` | `0.3985` | `1.5308` | `0.6541` | `0.8477` | `32.05` | `7.6114` | `0.2127` | `-9.7%` |
| Prometheus Client-Timed Control v2 (Calibrated) | `01a270ac-d973-7260-9e48-71ae2d689825` | `4` | `2048` | **`46.0`** | `218.50` | `41.0` | `0.7031` | `0.4943` | `1.2072` | `0.5651` | `0.9098` | `41.78` | `7.1940` | `0.1880` | `+12.0%` |
| Prometheus Client-Timed Control v2 (Raw Hardware) | `01a270ac-d973-7260-9e48-71ae2d689825` | `4` | `2048` | **`46.0`** | `218.50` | `41.0` | `0.6528` | `0.4262` | `1.4461` | `0.6286` | `0.8716` | `34.20` | `7.5925` | `0.2137` | `-3.4%` |
| Prometheus Client-Timed Control v1 (Calibrated) | `01a270a4-ea95-7006-860d-201cce5d4651` | `4` | `2048` | **`46.0`** | `242.50` | `68.0` | `0.6851` | `0.4694` | `1.2775` | `0.5876` | `0.8919` | `37.34` | `7.3377` | `0.2091` | `+6.4%` |
| Prometheus Client-Timed Control v1 (Raw Hardware) | `01a270a4-ea95-7006-860d-201cce5d4651` | `4` | `2048` | **`46.0`** | `242.50` | `68.0` | `0.6356` | `0.4040` | `1.5298` | `0.6488` | `0.8569` | `30.32` | `7.7140` | `0.2264` | `-8.5%` |
| Qiskit SABRE O3 Stock (Unprobed Live Target) | `01a270a0-d074-754a-82e2-c45cb9fad32e` | `1` | `2048` | **`46.0`** | `193.00` | **`0.0`** | `0.6469` | `0.4185` | `1.5324` | `0.6286` | `0.9219` | `41.24` | `6.1835` | `0.2665` | `-5.2%` |
| Quantinuum TKET Stock (Unprobed Live Target) | `01a270a4-b5dd-77da-b902-b563f7be52e0` | `1` | `2048` | **`46.0`** | `185.00` | **`0.0`** | `0.6643` | `0.4413` | `1.4536` | `0.6065` | **`0.9502`** | `47.02` | `6.2186` | **`0.0916`** | `+0.0%` |
### 2.2 Cell 2: `iqm_garnet` (`20Q`) - `12Q` Coupled Core-Bath Trotter Interference (`2,048` Shots/Arm, Mirror-Reverse Order, `53.0` Matched `CZ`, Ideal Entropy `4.0611` Bits, Ideal `<Z^12> = +0.1070`)

| Execution Arm | IQM Resonance Job ID | PUBs | Shots | `CZ` (↓) | `PRX` (↓) | Client `delay` (↓) | `F_B` (↑) | `F_H` (↑) | `D_KL` Bits (↓) | `TVD` (↓) | `HOP` (↑) | `XEB` (↑) | Entropy Bits | `|Delta <Z^K>|` (↓) | `%` `F_H` vs. Best Stock (↑) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Prometheus Sampling Execution (Calibrated) | `01a270a5-204b-71b7-98a6-9a6cd425d025` | `1` | `2048` | **`53.0`** | `224.00` | **`0.0`** | **`0.7779`** | **`0.6052`** | `0.8738` | **`0.4488`** | `0.9647` | **`197.79`** | `6.7882` | `0.0964` | **`+141.2%`** |
| Prometheus Sampling Execution (Raw Hardware) | `01a270a5-204b-71b7-98a6-9a6cd425d025` | `1` | `2048` | **`53.0`** | `224.00` | **`0.0`** | `0.7286` | `0.5308` | `1.0872` | `0.5198` | `0.9634` | `160.03` | `7.2654` | `0.1012` | `+111.5%` |
| Prometheus Expectation Ensemble (Calibrated) | `01a270b3-810d-724a-9db9-f8f9f7613c7d` | `4` | `2048` | **`53.0`** | `214.25` | **`0.0`** | `0.7742` | `0.5994` | **`0.8336`** | `0.4507` | `0.9642` | `193.64` | `6.9581` | `0.1408` | `+138.9%` |
| Prometheus Expectation Ensemble (Raw Hardware) | `01a270b3-810d-724a-9db9-f8f9f7613c7d` | `4` | `2048` | **`53.0`** | `214.25` | **`0.0`** | `0.7247` | `0.5253` | `1.0565` | `0.5266` | `0.9619` | `157.71` | `7.3926` | `0.1256` | `+109.3%` |
| Prometheus Client-Timed Control v2 (Calibrated) | `01a270ad-872e-75cf-abfd-250b7eae25ec` | `4` | `2048` | **`53.0`** | `267.00` | `57.0` | `0.7340` | `0.5387` | `1.0403` | `0.5068` | `0.9506` | `154.01` | `7.3123` | `0.1497` | `+114.7%` |
| Prometheus Client-Timed Control v2 (Raw Hardware) | `01a270ad-872e-75cf-abfd-250b7eae25ec` | `4` | `2048` | **`53.0`** | `267.00` | `57.0` | `0.6845` | `0.4686` | `1.2778` | `0.5728` | `0.9473` | `124.96` | `7.7415` | `0.1305` | `+86.7%` |
| Prometheus Client-Timed Control v1 (Calibrated) | `01a270a5-06d5-74fc-9325-2d48a18102a5` | `4` | `2048` | **`53.0`** | `287.00` | `79.0` | `0.7351` | `0.5404` | `1.0149` | `0.5105` | `0.9565` | `170.36` | `7.2859` | **`0.0431`** | `+115.4%` |
| Prometheus Client-Timed Control v1 (Raw Hardware) | `01a270a5-06d5-74fc-9325-2d48a18102a5` | `4` | `2048` | **`53.0`** | `287.00` | `79.0` | `0.6875` | `0.4726` | `1.2445` | `0.5780` | `0.9536` | `137.48` | `7.7063` | `0.0719` | `+88.4%` |
| Qiskit SABRE O3 Stock (Unprobed Live Target) | `01a270a5-528b-761b-97ae-fe98b4bffae3` | `1` | `2048` | **`53.0`** | `224.00` | **`0.0`** | `0.5009` | `0.2509` | `2.4145` | `0.7676` | `0.9463` | `61.29` | `7.5994` | `0.1285` | `+0.0%` |
| Quantinuum TKET Stock (Unprobed Live Target) | `01a270a5-38ee-707d-8dfa-13d2dc0c51bc` | `1` | `2048` | **`53.0`** | **`214.00`** | **`0.0`** | `0.4945` | `0.2446` | `2.6168` | `0.7703` | **`0.9775`** | `45.81` | `7.4229` | `0.1061` | `-2.5%` |
### 2.3 Cell 3: `iqm_emerald` (`54Q`) - `10Q` Active-Space Pocket Interference (`1,024` Shots/Arm Co-Batched, `46.0` Matched `CZ`, Ideal Entropy `3.9282` Bits, Ideal `<Z^10> = +0.2528`)

| Execution Arm | IQM Resonance Job ID | PUBs | Shots | `CZ` (↓) | `PRX` (↓) | Client `delay` (↓) | `F_B` (↑) | `F_H` (↑) | `D_KL` Bits (↓) | `TVD` (↓) | `HOP` (↑) | `XEB` (↑) | Entropy Bits | `|Delta <Z^K>|` (↓) | `%` `F_H` vs. Best Stock (↑) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Prometheus Sampling Execution (Calibrated) | `01a270a6-89a8-75d1-a2f8-f5a16ce96bdd` | `1` | `1024` | **`46.0`** | `194.00` | **`0.0`** | **`0.8519`** | **`0.7258`** | **`0.5414`** | **`0.3305`** | `0.9521` | **`73.34`** | `5.6860` | **`0.1138`** | **`+2.6%`** |
| Prometheus Sampling Execution (Raw Hardware) | `01a270a6-89a8-75d1-a2f8-f5a16ce96bdd` | `1` | `1024` | **`46.0`** | `194.00` | **`0.0`** | `0.8245` | `0.6797` | `0.6493` | `0.3737` | `0.9434` | `65.11` | `5.9755` | `0.1532` | `-3.9%` |
| Prometheus Expectation Ensemble (Calibrated) | `01a270b3-c76a-77fd-931e-93145264c8ba` | `4` | `1024` | **`46.0`** | **`183.50`** | **`0.0`** | `0.8131` | `0.6612` | `0.7026` | `0.3940` | `0.9495` | `55.22` | `6.2190` | `0.1710` | `-6.5%` |
| Prometheus Expectation Ensemble (Raw Hardware) | `01a270b3-c76a-77fd-931e-93145264c8ba` | `4` | `1024` | **`46.0`** | **`183.50`** | **`0.0`** | `0.7862` | `0.6181` | `0.8163` | `0.4352` | `0.9395` | `49.47` | `6.4585` | `0.1942` | `-12.6%` |
| Prometheus Client-Timed Control v2 (Calibrated) | `01a270ad-ef21-74e7-b442-1bbc6b84e687` | `4` | `1024` | **`46.0`** | `219.75` | `41.0` | `0.7984` | `0.6374` | `0.7261` | `0.4180` | `0.9336` | `60.04` | `6.3013` | `0.1819` | `-9.9%` |
| Prometheus Client-Timed Control v2 (Raw Hardware) | `01a270ad-ef21-74e7-b442-1bbc6b84e687` | `4` | `1024` | **`46.0`** | `219.75` | `41.0` | `0.7703` | `0.5933` | `0.8452` | `0.4626` | `0.9229` | `53.30` | `6.5463` | `0.2020` | `-16.1%` |
| Prometheus Client-Timed Control v1 (Calibrated) | `01a270a6-a9f3-738b-b40f-54ed93c32f93` | `4` | `1024` | **`46.0`** | `243.75` | `68.0` | `0.7576` | `0.5740` | `0.8828` | `0.4749` | `0.9192` | `51.44` | `6.4018` | `0.2092` | `-18.8%` |
| Prometheus Client-Timed Control v1 (Raw Hardware) | `01a270a6-a9f3-738b-b40f-54ed93c32f93` | `4` | `1024` | **`46.0`** | `243.75` | `68.0` | `0.7312` | `0.5346` | `1.0021` | `0.5159` | `0.9082` | `45.64` | `6.6488` | `0.2215` | `-24.4%` |
| Qiskit SABRE O3 Stock (Unprobed Live Target) | `01a270a6-5241-73ee-a47d-86ed520f4ea8` | `1` | `1024` | **`46.0`** | `193.00` | **`0.0`** | `0.8409` | `0.7072` | `0.6284` | `0.3684` | **`0.9785`** | `66.98` | `5.4859` | `0.1258` | `+0.0%` |
| Quantinuum TKET Stock (Unprobed Live Target) | `01a270a6-6e84-75ac-96b1-4681aba4e54f` | `1` | `1024` | **`46.0`** | `185.00` | **`0.0`** | `0.4996` | `0.2496` | `2.4458` | `0.7055` | `0.8936` | `16.06` | `6.2014` | `0.2879` | `-64.7%` |
### 2.4 Cell 4: `iqm_emerald` (`54Q`) - `12Q` Coupled Core-Bath Trotter Interference (`1,024` Shots/Arm Co-Batched, `53.0` Matched `CZ`, Ideal Entropy `4.0611` Bits, Ideal `<Z^12> = +0.1070`)

| Execution Arm | IQM Resonance Job ID | PUBs | Shots | `CZ` (↓) | `PRX` (↓) | Client `delay` (↓) | `F_B` (↑) | `F_H` (↑) | `D_KL` Bits (↓) | `TVD` (↓) | `HOP` (↑) | `XEB` (↑) | Entropy Bits | `|Delta <Z^K>|` (↓) | `%` `F_H` vs. Best Stock (↑) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Prometheus Sampling Execution (Calibrated) | `01a270a6-89a8-75d1-a2f8-f5a16ce96bdd` | `1` | `1024` | **`53.0`** | `224.00` | **`0.0`** | `0.7861` | `0.6179` | `0.8210` | `0.4179` | `0.9784` | **`244.37`** | `6.2378` | `0.0236` | `-6.2%` |
| Prometheus Sampling Execution (Raw Hardware) | `01a270a6-89a8-75d1-a2f8-f5a16ce96bdd` | `1` | `1024` | **`53.0`** | `224.00` | **`0.0`** | `0.7551` | `0.5702` | `0.9399` | `0.4667` | `0.9775` | `210.37` | `6.5586` | `0.0504` | `-13.4%` |
| Prometheus Expectation Ensemble (Calibrated) | `01a270b3-c76a-77fd-931e-93145264c8ba` | `4` | `1024` | **`53.0`** | **`212.25`** | **`0.0`** | `0.7217` | `0.5209` | `1.0653` | `0.5233` | `0.9733` | `158.30` | `7.0938` | **`0.0121`** | `-20.9%` |
| Prometheus Expectation Ensemble (Raw Hardware) | `01a270b3-c76a-77fd-931e-93145264c8ba` | `4` | `1024` | **`53.0`** | **`212.25`** | **`0.0`** | `0.6894` | `0.4753` | `1.2164` | `0.5677` | `0.9727` | `138.04` | `7.3071` | `0.0426` | `-27.8%` |
| Prometheus Client-Timed Control v2 (Calibrated) | `01a270ad-ef21-74e7-b442-1bbc6b84e687` | `4` | `1024` | **`53.0`** | `264.50` | `60.0` | `0.7368` | `0.5428` | `1.0163` | `0.5106` | `0.9573` | `177.07` | `6.9548` | `0.0581` | `-17.6%` |
| Prometheus Client-Timed Control v2 (Raw Hardware) | `01a270ad-ef21-74e7-b442-1bbc6b84e687` | `4` | `1024` | **`53.0`** | `264.50` | `60.0` | `0.7087` | `0.5023` | `1.1418` | `0.5495` | `0.9561` | `155.26` | `7.1750` | `0.0738` | `-23.7%` |
| Prometheus Client-Timed Control v1 (Calibrated) | `01a270a6-a9f3-738b-b40f-54ed93c32f93` | `4` | `1024` | **`53.0`** | `284.50` | `83.0` | `0.7139` | `0.5097` | `1.0800` | `0.5339` | `0.9606` | `183.93` | `6.9631` | `0.0236` | `-22.6%` |
| Prometheus Client-Timed Control v1 (Raw Hardware) | `01a270a6-a9f3-738b-b40f-54ed93c32f93` | `4` | `1024` | **`53.0`** | `284.50` | `83.0` | `0.6872` | `0.4723` | `1.2003` | `0.5721` | `0.9590` | `160.43` | `7.1732` | `0.0504` | `-28.3%` |
| Qiskit SABRE O3 Stock (Unprobed Live Target) | `01a270a6-5241-73ee-a47d-86ed520f4ea8` | `1` | `1024` | **`53.0`** | `224.00` | **`0.0`** | **`0.8115`** | **`0.6586`** | **`0.7018`** | **`0.3987`** | **`0.9893`** | `228.67` | `6.0657` | `0.1012` | **`+0.0%`** |
| Quantinuum TKET Stock (Unprobed Live Target) | `01a270a6-6e84-75ac-96b1-4681aba4e54f` | `1` | `1024` | **`53.0`** | `214.00` | **`0.0`** | `0.6025` | `0.3631` | `1.6827` | `0.6788` | `0.9746` | `119.35` | `6.9733` | `0.0192` | `-44.9%` |

---

## 3. Complete 20-Job IQM Resonance Ledger & Settled GraphQL Billing Receipts

| # | IQM Resonance Job ID | Processor | Calibration Set ID | Execution Arm | Scope | PUBs | Shots/PUB | Total Shots | Compile (s) | Exec (s) | Billed (s) | Settled Credits |
| :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `01a2709c-e61d-7214-bd1c-3483a73ba749` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Pre-Execution Characterization Screen | `characterization_10pub_screen` | `10` | `256` | `2560` | `0.289` | `1.791` | `3.0` | `1.50` |
| `2` | `01a270a0-d074-754a-82e2-c45cb9fad32e` | `iqm_garnet` | `07812df3-2b4e...` | Qiskit SABRE O3 Stock | `crystal_pocket_10q` | `1` | `2048` | `2048` | `0.055` | `0.632` | `1.0` | `0.50` |
| `3` | `01a270a4-b5dd-77da-b902-b563f7be52e0` | `iqm_garnet` | `07812df3-2b4e...` | Quantinuum TKET Stock | `crystal_pocket_10q` | `1` | `2048` | `2048` | `0.085` | `0.784` | `1.0` | `0.50` |
| `4` | `01a270a4-d017-722b-94ba-8a2e4ce5237e` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Sampling Execution | `crystal_pocket_10q` | `1` | `2048` | `2048` | `0.049` | `0.815` | `1.0` | `0.50` |
| `5` | `01a270a4-ea95-7006-860d-201cce5d4651` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Client-Timed Control v1 (4-Frame) | `crystal_pocket_10q` | `4` | `512` | `2048` | `0.120` | `0.786` | `1.0` | `0.50` |
| `6` | `01a270a5-06d5-74fc-9325-2d48a18102a5` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Client-Timed Control v1 (4-Frame) | `crystal_core_bath_12q` | `4` | `512` | `2048` | `0.119` | `0.841` | `1.0` | `0.50` |
| `7` | `01a270a5-204b-71b7-98a6-9a6cd425d025` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Sampling Execution | `crystal_core_bath_12q` | `1` | `2048` | `2048` | `0.087` | `0.898` | `1.0` | `0.50` |
| `8` | `01a270a5-38ee-707d-8dfa-13d2dc0c51bc` | `iqm_garnet` | `07812df3-2b4e...` | Quantinuum TKET Stock | `crystal_core_bath_12q` | `1` | `2048` | `2048` | `0.081` | `0.928` | `2.0` | `1.00` |
| `9` | `01a270a5-528b-761b-97ae-fe98b4bffae3` | `iqm_garnet` | `07812df3-2b4e...` | Qiskit SABRE O3 Stock | `crystal_core_bath_12q` | `1` | `2048` | `2048` | `0.069` | `0.591` | `1.0` | `0.50` |
| `10` | `01a270a6-0eab-702a-8c08-95b106e9315d` | `iqm_emerald` | `c4624b70-b1e9...` | Prometheus Pre-Execution Characterization Screen | `characterization_10pub_screen` | `10` | `256` | `2560` | `0.222` | `2.698` | `3.0` | `2.25` |
| `11` | `01a270a6-5241-73ee-a47d-86ed520f4ea8` | `iqm_emerald` | `c4624b70-b1e9...` | Qiskit SABRE O3 Stock | `cobatched_10q_and_12q` | `2` | `1024` | `2048` | `0.164` | `2.539` | `3.0` | `2.25` |
| `12` | `01a270a6-6e84-75ac-96b1-4681aba4e54f` | `iqm_emerald` | `c4624b70-b1e9...` | Quantinuum TKET Stock | `cobatched_10q_and_12q` | `2` | `1024` | `2048` | `0.175` | `0.821` | `1.0` | `0.75` |
| `13` | `01a270a6-89a8-75d1-a2f8-f5a16ce96bdd` | `iqm_emerald` | `c4624b70-b1e9...` | Prometheus Sampling Execution | `cobatched_10q_and_12q` | `2` | `1024` | `2048` | `0.196` | `0.950` | `2.0` | `1.50` |
| `14` | `01a270a6-a9f3-738b-b40f-54ed93c32f93` | `iqm_emerald` | `c4624b70-b1e9...` | Prometheus Client-Timed Control v1 (4-Frame) | `cobatched_10q_and_12q` | `8` | `256` | `2048` | `0.270` | `1.204` | `2.0` | `1.50` |
| `15` | `01a270ac-d973-7260-9e48-71ae2d689825` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Client-Timed Control v2 (4-Frame) | `crystal_pocket_10q` | `4` | `512` | `2048` | `0.120` | `0.591` | `1.0` | `0.50` |
| `16` | `01a270ad-872e-75cf-abfd-250b7eae25ec` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Client-Timed Control v2 (4-Frame) | `crystal_core_bath_12q` | `4` | `512` | `2048` | `0.108` | `0.826` | `1.0` | `0.50` |
| `17` | `01a270ad-ef21-74e7-b442-1bbc6b84e687` | `iqm_emerald` | `c4624b70-b1e9...` | Prometheus Client-Timed Control v2 (4-Frame) | `cobatched_10q_and_12q` | `8` | `256` | `2048` | `0.541` | `0.040` | `1.0` | `0.75` |
| `18` | `01a270b1-15f3-723d-be3f-4aa726631fbe` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Expectation Ensemble (4-Frame) | `crystal_pocket_10q` | `4` | `512` | `2048` | `0.089` | `0.620` | `1.0` | `0.50` |
| `19` | `01a270b3-810d-724a-9db9-f8f9f7613c7d` | `iqm_garnet` | `07812df3-2b4e...` | Prometheus Expectation Ensemble (4-Frame) | `crystal_core_bath_12q` | `4` | `512` | `2048` | `0.128` | `0.796` | `1.0` | `0.50` |
| `20` | `01a270b3-c76a-77fd-931e-93145264c8ba` | `iqm_emerald` | `c4624b70-b1e9...` | Prometheus Expectation Ensemble (4-Frame) | `cobatched_10q_and_12q` | `8` | `256` | `2048` | `1.320` | `1.305` | `3.0` | `2.25` |

- **Total Reconciled Scope:** `20` unique IQM Resonance Job IDs (`0` failed jobs, `0` cross-repository duplicates across all `19` Prometheus Quantum repositories), `80` compiled PUBs, `41,984` chronological physical shot bitstrings, and `19.25` settled IQM Resonance credits.
