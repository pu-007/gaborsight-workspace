# GaborSight Lab v0.6.0 — Configurable Visual Experiments and Training History

**GaborSight Lab** is an experimental MoonBit + [Rabbita](https://mooncakes.io/docs/moonbit-community/rabbita) web application for visual experiments, teaching, and structured perceptual training. It runs entirely in the local browser and connects display calibration, practice, formal trials, interruption recovery, threshold estimates, long-term history, backup, and export into one workflow. Records stay in the current browser profile; the app does not upload personal records.

Version **0.6.0** turns Lab into a complete local experiment workflow: configurable presets and custom experiments, immutable configuration snapshots, four full adaptive experiment protocols alongside the demos, a long-term history and trend center, versioned local backup and restore, cross-tab write coordination, and contrast sensitivity reporting through the published [GaborSight Science 0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) package.

> **Experimental software.** GaborSight Lab is an experimental training and teaching tool, not a medical device. It does not provide medical diagnosis, visual acuity measurement, or clinical efficacy claims. Short staircases and complete flows are not substitutes for clinical measurement, and the flanker-spacing experiment is an exploratory estimate.

## 中文摘要

GaborSight Lab 0.6.0 是 MoonBit + Rabbita 编写的本地视觉实验与训练应用。本版提供五种训练模式（单图检测、三图侧向掩蔽、清晰图像、移图、拥挤与方向识别），包含四个完整实验协议及配套演示、四种实验预设与自定义配置、不可变 `config_snapshot`、长期历史中心与阶梯轨迹/趋势图、版本化本地备份与只读导入、跨标签并发保护，并升级到已发布 Science 0.6.0 接入对比敏感度（1/C，仅适用于单图检测与三图无侧翼对照；不表示视力或临床结果）。旧 0.1.0–0.5.0 记录与备份保持只读兼容。[中文 README](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/README.md) · [实验配置](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/experiment-configuration.md) · [历史中心](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/history.md) · [备份与恢复](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/backup-and-restore.md) · [版本变更](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/changelog.md)。

## Highlights

- **Five training modes:** single Gabor detection, three-Gabor lateral masking, clear-image discrimination, moving Gabor, and crowding / crowding opening-direction recognition.
- **Four complete experiment protocols plus demos:** three independent three-Gabor protocols and a clear-image full experiment, with separate protocol IDs, storage keys, staircase sessions, stopping rules, and threshold units; four-question demos remain separate.
- **Experiment presets and custom configuration:** quick demo, standard practice, full flow, and custom parameters; validated forms with immutable `config_snapshot` records and independent `:cfg:<fingerprint>` storage keys.
- **Long-term history center:** current checkpoints, long-term archives, and validated imported read-only records, with filtering, session details, staircase trajectories, multi-session trends, and condition comparisons.
- **Versioned local backup and restore:** `gabor-sight-backup` v1 export, preview/cancel workflow, read-only import namespace, content-id idempotency, conflict rejection, quarantine of unverified originals, and rollback on failed writes.
- **Cross-tab concurrency protection:** global exclusive Web Locks serialize compare/write, idempotency, conflict handling, and archive-index updates; `storage` events freeze stale tabs; synchronous fallback and `pagehide` recovery preserve `FocusLost`.
- **Published Science 0.6.0 dependency:** the app resolves registry `pu-007/gaborsight-science@0.6.0` and reports reciprocal contrast sensitivity for the applicable Michelson-threshold protocols.

## Changes since 0.5.0

Compared with the 0.5.0 release source commit [`6a0af3a53544777565f03f71097143f8ec5e6a0e`](https://github.com/pu-007/gaborsight-lab/tree/6a0af3a53544777565f03f71097143f8ec5e6a0e):

- **Full diff:** [`6a0af3a...12fa035`](https://github.com/pu-007/gaborsight-lab/compare/6a0af3a53544777565f03f71097143f8ec5e6a0e...12fa03529962718606214f534bcd47a3a263fad4)
- **Release source record:** [`12fa035`](https://github.com/pu-007/gaborsight-lab/tree/12fa03529962718606214f534bcd47a3a263fad4) · [changelog](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/changelog.md)
- New experiment configuration, history, backup/restore, full experiment modes, cross-tab coordination, and contrast-sensitivity integration; existing records and protocol meanings are preserved.

## Five training modes

| Mode | Task | Demo and full paths | Threshold unit | Notes |
|---|---|---|---|---|
| Single Gabor detection | Choose the interval containing the Gabor | Practice/formal sessions with standard or full presets | Michelson contrast | Geometric staircase, separate slots per spatial frequency (2 and 4 cpd); 0.4 start, 0.5/2.0 multipliers, 0.1–0.9 range, 2 reversals or 12 valid trials |
| Three-Gabor lateral masking | Both intervals contain flankers; choose the interval with the center target | Four-question demo plus three independent full protocols | Michelson contrast or wavelength `λ` | Fixed-spacing center contrast, fixed-contrast spacing, and matched unflanked control; spacing is exploratory |
| Clear-image discrimination | Choose the interval with the higher-contrast Gabor | Four-question linear demo plus full experiment | Relative increment `Δ` | Full protocol uses geometric staircase and independent protocol/storage keys |
| Moving Gabor | Judge the direction of the center Gabor relative to two references | Four-direction single-interval practice/formal sessions | Degrees (`°`) | Linear staircase from 1.0°, 0.1° step, 0.2–1.5° range, 2 reversals or 12 valid trials |
| Crowding and opening direction | Detect the center Tumbling E in a 5×5 array, or judge its opening direction | Center-presence two-interval task; opening direction is an independent 4AFC protocol | Michelson contrast | Direction protocol `crowding_opening_direction_4afc_v1` has its own storage key, results, and export |

**Demos are not formal measurements.** Four-question demos keep their original protocol IDs, fixed rules, and `estimator_unavailable` missing-threshold semantics. Practice does not consume formal trials or change staircase state. Every invalid attempt (focus loss, late frame, timeout, duplicate input, or save failure) retains its reason and does not move the staircase.

## Four complete experiment protocols and demos

The full experiments use independent protocol IDs, storage keys, `staircase.Session` configurations, stopping rules, and export fields:

| Protocol | Protocol ID | Staircase configuration | Threshold unit |
|---|---|---|---|
| Three-Gabor · fixed spacing, center contrast | `triplet_center_contrast_2ifc_full_v1` | Linear, start 0.4, range 0.1–0.9, step 0.1, 2 reversals, 12 valid-trial limit | `michelson_ratio` |
| Three-Gabor · fixed contrast, spacing | `triplet_flanker_spacing_2ifc_full_v1` | Linear, start 3, range 2–8, step 0.5λ, 2 reversals, 12 valid-trial limit | `lambda` (with `threshold_deg` in export) |
| Matched unflanked control | `triplet_unflanked_control_2ifc_full_v1` | Same linear center-contrast configuration as fixed spacing | `michelson_ratio` |
| Clear-image full experiment | `clear_image_2ifc_full_v1` | Geometric, start Δ 0.4, range 0.02–1.0, multipliers 0.8 / 1.25, 2 reversals, 12 valid-trial limit | `relative_increment` |

Full mode records include `staircase_config`, the valid response sequence, per-attempt `session_step` / `transition_moved` / `transition_reversal`, threshold or explicit missing reason, `log10_sd`, and reversal count. Stop reasons distinguish `reversal_target`, `valid_trial_limit`, and `user_stopped`.

**Interpretation boundary:** the fixed-spacing center-contrast condition and the matched unflanked control are the primary interpretable measurements. The spacing-full experiment is an **exploratory estimate**: 0.5λ spacing steps flip carrier phase at the target, the 3-down/1-up rule assumes a monotonic difficulty order that lateral masking does not guarantee, and the result must not be interpreted as a standard psychophysical threshold or receptive-field size. See [the Science lateral-masking note](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/lateral-masking.md) and [Lab three-target protocols](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/three-target.md).

## Experiment presets, custom configuration, and immutable snapshots

- **Presets:** quick demo, standard practice, full flow, and custom experiment.
- **Configuration route:** forms validate parameters without silently clamping out-of-range input; drafts are explicit, and invalid values produce actionable errors.
- **Immutable snapshots:** non-default configurations save an immutable `config_snapshot` in checkpoints and use independent `:cfg:<fingerprint>` storage keys. Existing sessions lock their snapshot; starting a new configuration keeps old history rather than overwriting it.
- **Stable defaults:** the standard default configuration keeps its original storage keys, legacy record interpretation, and export fields. Changing a draft, switching presets, or recalibrating does not rewrite past records.
- **Custom-record identity:** reading a custom history entry reconstructs its configuration identity from the stored `config_snapshot` and archive key, not from the current draft.

Details: [experiment configuration](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/experiment-configuration.md).

## Long-term history center, staircase trajectories, and trends

The history center (`?view=history`) aggregates:

- current session checkpoints,
- long-term archive snapshots, and
- validated imported read-only records.

It supports filtering by mode/protocol/type/status/date, session details, per-trial staircase trajectories, multi-experiment trend charts, and matched-condition comparisons. Records with different protocols, configurations, units, calibrations, or types are never forced into one trend; missing thresholds are shown as missing reasons, not plotted as zero. Demos, legacy read-only records, and exploratory spacing estimates are clearly labeled. Old 0.1.0–0.5.0 keys are discovered and shown read-only, including a dedicated read-only route for 0.5.0 sessions. Corrupt or unverified entries are surfaced without entering trends or recovery paths.

Details: [history center](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/history.md).

## Local backup, restore, and export

- **Format:** `gabor-sight-backup` v1 covers current slots, long-term archives, and imported records.
- **Preview before import:** the backup page (`?mode=backup`) validates and previews the file in the browser; the user can confirm or cancel, and confirming does not overwrite live training slots.
- **Read-only import namespace:** imported records are read-only, do not enter live training slots, and are excluded from recovery when isolated/unverified.
- **Idempotency and conflicts:** content identifiers make repeat imports idempotent; the same identifier with different content is shown as a conflict and is not overwritten.
- **Validation and quarantine:** invalid records are rejected; unverified originals are retained in isolation and do not enter history or trends.
- **Atomicity and rollback:** writes that fail partway roll back imported records in reverse order and can be retried; a failed retry writes only the record, not the question, and does not change the staircase again.
- **Exports:** JSON and CSV downloads preserve protocol IDs, calibration, attempts, validity/stop reasons, staircase transitions, thresholds or missing reasons, and source metadata.

Details: [backup and restore](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/backup-and-restore.md).

## Cross-tab concurrency protection

Multiple tabs of the same browser profile coordinate through a global exclusive Web Lock around checkpoint compare/write, idempotency and conflict handling, and long-term archive-index updates. The archive callback runs inside the same lock as the checkpoint save, preventing concurrent archive writes from dropping index entries. Supporting behavior:

- `storage` events freeze stale tabs and offer reload instead of letting old state overwrite new records.
- Ended sessions cannot be revived by an old tab.
- A delayed async save holding the lock does not cause a `pagehide` handler to overwrite its record; `pagehide` performs a synchronous comparison write and preserves `FocusLost`.
- When Web Locks are unavailable, the app degrades to synchronous compare/write/readback and conflict notices.
- Retry after a save failure retries the write only; the question, staircase step, and answer are not re-recorded.

## Contrast sensitivity and the Science 0.6.0 dependency

Lab 0.6.0 depends on the published registry package `pu-007/gaborsight-science@0.6.0` (362 files; registry ZIP SHA-256 `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc`; also listed are Rabbita `0.18.0`). The build identity stamp in `cmd/web/science_stamp.mbt` records the registry source and checksum, and `scripts/science-stamp.mbtx check-registry` verifies the resolved archive.

Contrast sensitivity is reported only where a Michelson detection threshold is directly interpretable:

- **Applicable:** single Gabor detection and the matched unflanked three-Gabor control (both demo and full protocols) with `threshold_unit == michelson_ratio` and a valid threshold. The app calls `@photometry.contrast_sensitivity` rather than reimplementing `1/C`.
- **Not applicable:** three-Gabor center-contrast and spacing conditions, clear-image discrimination (`relative_increment`), moving Gabor, and crowding/direction protocols return `not_applicable_protocol`. They are not converted into a contrast-sensitivity value.
- **Explicit reasons:** missing, invalid, overflowing, or unconvertible thresholds report `threshold_missing`, `invalid_threshold`, `out_of_range`, or `conversion_error`.
- **Preserved originals:** the original `threshold` and `threshold_unit` remain unchanged.
- **Display and export:** applicable results render a `#contrast-sensitivity` section marked “not visual acuity or a clinical result”. JSON appends `contrast_sensitivity`, `contrast_sensitivity_unit`, `contrast_sensitivity_source`, and `contrast_sensitivity_reason` to `result`; CSV appends the same four columns after existing columns (empty value for missing numbers) without changing original column order or values.
- **Legacy records:** historical applicable records show the derived value in detail views; 0.5.0 sessions open through “View 0.5.0 legacy sessions” (`history=registry-050`) read-only while retaining original values and source.

Boundary details: [application contract](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/application.md).

## Compatibility and upgrading from earlier versions

- **Legacy sessions:** 0.1.0–0.5.0 storage keys remain readable; old records open read-only with original values and source. 0.5.0 has a dedicated read-only entry point.
- **Legacy backups:** old 0.3.0–0.5.0 exports that lack the four `contrast_sensitivity*` fields are accepted for read-only import. Current 0.6.0 exports require all four fields and reject missing, partial, or tampered values.
- **Stable defaults:** the default standard configuration retains original storage keys and export fields. Custom/non-default configurations add `config_snapshot` and `:cfg:` keys; old records are not rewritten.
- **Before upgrading:** export a local backup from the old version if you want an independent snapshot. Upgrading does not delete existing browser records, and imported read-only records never write into live training slots.
- **Data location:** records are stored in this browser profile's `localStorage`; there is no account, encryption, cloud sync, or automatic upload.

## Installation and running

The app is distributed as a source package on Mooncakes, not as a hosted binary. Mooncakes provides source, documentation, and regression scripts; hosting a public site requires assembling the static entry, styles, built JavaScript, and third-party notices.

### Online demo

An online static demo is available at **<https://pu-007.github.io/gaborsight-lab/>**. It is built from the repository `main` branch and reports lab version `0.6.0` and Science `0.6.0` in its `version.json`. The demo uses the browser only for local display and interaction and does not upload records.

### Run from source

Requirements: MoonBit (`moon 0.1.20261218`, `moonc v1.0.0-rc3` verified), Node.js, and Python 3 for the test tooling.

```sh
git clone https://github.com/pu-007/gaborsight-lab.git
cd gaborsight-lab
moon update
moon tree
moon check --deny-warn
moon test --deny-warn
moon build
python3 -m http.server 4178 --bind 127.0.0.1
```

Open <http://127.0.0.1:4178/>. Linux/WSL is the verified platform for building, browser regression, and CI; Windows has recorded RC3 formatting checks and builds; macOS is not verified. Browser tests require `playwright==1.66.0` and Chromium in Linux/WSL.

### Use the Mooncakes source package

```sh
moon add pu-007/gaborsight-lab@0.6.0
```

Pinning this exact coordinate resolves the published source and its fixed science dependency; building the downloaded source with `moon build --target js` produces `cmd/web/web.js`. Mooncakes page: [pu-007/gaborsight-lab@0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0).

## Verification evidence

- **Unit tests:** `moon fmt --check`, `moon check --deny-warn`, `science-stamp check-registry`, and JS `moon test --deny-warn` passed **98/98** (including contrast-sensitivity conversion, applicability, export, and backup compatibility tests); `.mbti` unchanged.
- **Browser and quality matrices:** WSL Linux isolated headless Chromium runs passed all ten quality groups (`smoke`, `backup`, `integration`, `config`; `cross-mode`, `resilience`, `tabs`, `history`, `a11y`, `visual`), plus `single-demo`, `modes-browser`, `triplet-browser` with independent recomputation, `clear_demo --combined` with recomputation, `full_modes` (including contrast-sensitivity tamper mutations), `full_mode_edges`, `legacy_registry`, and `backup_reference`. The tests include cross-tab races, delayed async saves, missing Web Locks, lost `storage` events, backup conflicts, and quota-failure rollback.
- **Same-commit CI at release source `12fa035`:** [Lab run 52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) and [Lab quality run 52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) passed.
- **Published archive verification:** registry metadata confirms version `0.6.0`, MIT license, not yanked, `latest_version=0.6.0`, build status success, and dependencies Rabbita `0.18.0` + Science `0.6.0`. The downloaded archive is 206 files / 4,371,898 bytes with SHA-256 `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5`; all 206 files were compared against the source tree at `12fa035` and match (modulo line-ending normalization; `.github` and `.gitignore` are excluded from the package, and `AGENT.md` is materialized as a copy of `AGENTS.md`).
- **Test scope:** automated accessibility checks are not a real screen-reader session; headless Chromium is not a physical display measurement; unit/browser tests do not establish long-term user outcomes.

## Release provenance

| Field | Value |
|---|---|
| Module | `pu-007/gaborsight-lab` |
| Version | `0.6.0` |
| Git source SHA | `12fa03529962718606214f534bcd47a3a263fad4` |
| Release source tree | [12fa03529962718606214f534bcd47a3a263fad4](https://github.com/pu-007/gaborsight-lab/tree/12fa03529962718606214f534bcd47a3a263fad4) |
| Release source CI | [Lab 52678934533](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934533) · [Lab quality 52678934499](https://github.com/pu-007/gaborsight-lab/actions/runs/52678934499) — both passed |
| Mooncakes registry archive | 206 files, 4,371,898 bytes |
| Mooncakes registry ZIP SHA-256 | `4dcd82a0fc56d485e179f6ef66ff1c866a8366172495c83e24473d2d5dc97ef5` |
| License | MIT |
| Install / source package | `moon add pu-007/gaborsight-lab@0.6.0` · [Mooncakes docs](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) |

**About GitHub source archives.** GitHub's automatically attached `Source code (zip)` and `Source code (tar.gz)` archives are generated separately from the Mooncakes package. They are different artifacts; the SHA-256 above applies to the Mooncakes registry archive and must not be attributed to GitHub's auto-generated source archives.

**Repository main after release.** Commit [`ede27ebe1f4402471bf6168a051d51da2b0534a9`](https://github.com/pu-007/gaborsight-lab/tree/ede27ebe1f4402471bf6168a051d51da2b0534a9) on `main` adds the static GitHub Pages build and public-demo verification tooling. It is not part of the published 0.6.0 package, whose content is fixed at source commit `12fa035`. The online demo linked above is deployed from `main` and reports version `0.6.0`.

## Known limitations

- **Not clinical:** short staircases (standard practice) are workflow and teaching configurations; complete flows use longer reversal/valid-trial limits, but simulated or local results are not clinical measurements. The three-Gabor spacing full experiment is exploratory and must not be interpreted as a standard psychophysical threshold or receptive-field size.
- **Display and devices:** browser presentation, compositor scaling, physical brightness, optical onset timing, and viewing distance were not measured on physical hardware. Headless Chromium is not a physical multi-window display; physical focus behavior, luminance, and timing need separate measurement.
- **Accessibility and users:** automated AX checks are not real screen-reader testing; no long-term user training data, external third-party adoption, or clinical outcomes are claimed.
- **Storage:** `localStorage` only in one browser profile; no encryption, account sync, or cloud backup; import is whole-file validation with rollback, not a large database transaction.
- **Platforms:** Lab targets JavaScript only; Linux/WSL is the verified browser-test platform, Windows is verified for formatting/build/unit tests, and macOS is not verified.
- **Contrast sensitivity scope:** values are reported only for applicable Michelson-threshold protocols, preserve the original threshold and unit, and do not represent visual acuity or a clinical result; non-applicable protocols report explicit reasons instead of estimating a value.

## Documentation and links

- [Repository](https://github.com/pu-007/gaborsight-lab) · [README (中文)](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/README.md) · [Changelog](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/changelog.md)
- [Training and records](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/training.md) · [Testing](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/testing.md) · [Quality matrix](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/quality-matrix.md)
- [Third-party sources and licenses](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/third-party.md) · [Release guide](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/docs/release.md)
- [Mooncakes package](https://mooncakes.io/docs/pu-007/gaborsight-lab@0.6.0) · [Online demo](https://pu-007.github.io/gaborsight-lab/)
- [License (MIT)](https://github.com/pu-007/gaborsight-lab/blob/12fa03529962718606214f534bcd47a3a263fad4/LICENSE)
