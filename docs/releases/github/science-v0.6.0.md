# GaborSight Science v0.6.0 — Reproducible Visual Psychophysics

**GaborSight Science** is a MoonBit library for reproducible visual psychophysics. It provides display geometry, linear-light photometry, Gabor and crowding stimuli, deterministic two-interval plans, adaptive staircase sessions, simulated observers, and psychometric fitting — with the same public API on native, JavaScript, Wasm, and Wasm GC, and without depending on a browser, DOM, database, or host clock.

Version **0.6.0** is an additive release over 0.5.0. It adds reciprocal contrast sensitivity, makes frame rendering faster while preserving pixel-for-pixel results, and completes the project's evidence trail with four-backend benchmarks and memory measurements, independent NumPy/SciPy cross-checks, staircase and simulated-observer robustness studies, a bilingual tutorial series, and runnable examples with independent Python references.

## 中文摘要

GaborSight Science 0.6.0 是面向可复现视觉心理物理的 MoonBit 库版本。本版新增 `photometry.contrast_sensitivity`（检测对比度阈值 `C ∈ (0, 1]` 的倒数敏感度 `1/C`），优化帧生成并保持四端输出一致，补充 17 场景基准、内存测量、NumPy 帧审计与 SciPy 同目标似然对照、阶梯与模拟观察者稳健性验证，以及中英文心理物理教程和可运行示例。现有 0.5.0 公开接口、示例和数据/CLI 格式保持兼容。中文入口：[快速上手](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/quickstart.md) · [文档索引](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/README.md) · [API 参考](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/api-reference.md)。

## Highlights

- **New `photometry.contrast_sensitivity(threshold~)`** with checked inputs and errors, for reporting reciprocal contrast sensitivity from a Michelson detection threshold.
- **Faster frame rendering with unchanged output.** Precomputed separable angles and reused background encoding speed up every benchmarked scenario on all four backends while preserving the exact gray8 reference bytes and the floating-point operations on sampled values.
- **Independent numerical verification.** NumPy frame audits across 11 scenarios with negative controls, an optional SciPy same-objective likelihood comparison, 23 benchmark schema/probe/statistics checks, and four-backend tests (139 each).
- **Staircase and simulated-observer robustness evidence.** Deterministic sweeps across short and long staircase configurations report estimation rate, missing reasons, bias, variance, RMSE, reversals, boundary hits, and baseline trajectories.
- **Bilingual tutorials and runnable examples.** A new tutorial series and six tutorial examples each ship with an independent Python reference and a documentation gate that checks links, anchors, tables, code fences, and translation pairs.

## Changes since 0.5.0

This release is compared against the 0.5.0 release source commit [`542278472aa2fcfddd4bd92305ab70de95037bfb`](https://github.com/pu-007/gaborsight-science/tree/542278472aa2fcfddd4bd92305ab70de95037bfb). The library implementation changes are concentrated in `photometry` (the new `contrast_sensitivity` function) and `frame` (rendering optimization and equivalence tests); the existing `staircase`, `observer`, and `fit` APIs are unchanged and gain expanded validation, examples, and documentation.

- **Full diff:** [`5422784...9687f4c`](https://github.com/pu-007/gaborsight-science/compare/542278472aa2fcfddd4bd92305ab70de95037bfb...9687f4c82bc9e3dfa822293c0aaa899fa19de201)
- **Public interface diff:** the generated `.mbti` difference adds only `photometry.contrast_sensitivity`; no public symbol was removed or renamed.
- **Release source record:** [`9687f4c`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201) · [development changelog](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/CHANGELOG.md)

### Contrast sensitivity

`photometry.contrast_sensitivity(threshold~ : Double) -> Double raise PhotometryError` returns the dimensionless reciprocal contrast sensitivity `S = 1 / C` for a Michelson detection threshold `C` in `(0, 1]`.

- Non-finite, zero, negative, and greater-than-one thresholds raise `InvalidContrast`.
- A reciprocal that overflows to infinity raises `OutOfRange`.
- The function converts a detection threshold only; a relative increment `Δ` from a discrimination task must first be combined with its reference contrast before being reported as sensitivity.

The release includes a boundary-case example ([`examples/contrast_sensitivity`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201/examples/contrast_sensitivity)), an independent Python validator ([`validation/contrast_sensitivity.py`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/validation/contrast_sensitivity.py)), and a dedicated tutorial ([English](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/tutorials/contrast-sensitivity.md) · [简体中文](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/tutorials/contrast-sensitivity.md)).

### Faster, consistent frame rendering

Frame generation now performs two deterministic optimizations:

1. It precomputes the separable angular coordinate arrays once per column and row using the same `signed_gap` calls and canvas coordinates as the per-pixel path.
2. It reuses the checked background sRGB/sample value for all background pixels instead of re-encoding each pixel, and caches the background sample in layout rendering.

The axis precomputation is skipped for windows whose area is not much larger than their side lengths, and the implementation falls back to the original per-pixel path if either axis raises, preserving error order and causes. The floating-point operations on every sampled value are unchanged. [`frame/precompute_wbtest.mbt`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/frame/precompute_wbtest.mbt) asserts bitwise equality between precomputed and per-pixel axis angles; four-backend tests, independent validators, and the NumPy frame audit confirm identical results within the documented tolerances and exact gray8 bytes.

**Measured before/after performance.** The benchmark record was collected on a Windows 11 AMD64 host (`Intel64 Family 6 Model 198 Stepping 2`) with MoonBit `moon 0.1.20261218`, `moonc v1.0.0-rc3+59b6157b9`, `moonrun 0.1.20261218`, and Node.js `v26.15.1`, using the default development build and `@bench.single_bench(count=5)` after one untimed render. The same host/session produced the `before` and `after` JSONL files retained in [`validation/results/`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201/validation/results). Across the 17 benchmark scenarios, observed median speedups ranged from:

| Backend | Observed median speedup range (17 scenarios, same host/session) |
|---|---|
| `native` | 1.26×–2.91× |
| `js` | 1.35×–3.13× |
| `wasm` | 1.12×–2.55× |
| `wasm-gc` | 1.51×–4.26× |

These numbers describe a specific host, toolchain, development build, and benchmark definition; they are not a general performance guarantee or a comparison with other libraries. `@bench` measures the library render call, not browser presentation, display latency, process startup, or file I/O. Full tables, memory metrics (process working set/RSS, theoretical buffer payload, and JS V8 heap reported separately), and chart sources are in [`docs/benchmarks.md`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/benchmarks.md).

### Numerical validation and external comparisons

- **Four-backend tests:** `moon test --target all --deny-warn` passes **139 tests on each** of native, JavaScript, Wasm, and Wasm GC. The deterministic frame reference matches **42,461 gray8 bytes** on all four targets, and Windows MSVC native (Visual Studio Build Tools 2026, MSVC `14.52.37025`, Windows SDK `10.0.26100.0`) passes 139/139 tests and the 42,461-byte frame reference.
- **NumPy frame audit:** an independent analytic NumPy reference audits **11 scenarios** (about 7.45 million pixels per backend) on native and wasm, including full-frame Nearest/Bayer rendering, local-window crop equality, multi-target overlays, rotations, contrast boundaries, and 4K indexing. Linear-light and sRGB absolute errors stay within `1e-12` (measured maxima `4.27e-14` and `2.85e-14`), all gray8 bytes match exactly, and negative controls detect a single-pixel mutation and a Bayer phase reset (1,721 bytes).
- **SciPy same-objective likelihood comparison:** SciPy 1.18.1 L-BFGS-B optimizes the same Weibull likelihood over 192 synthetic observations. The MoonBit fit and SciPy differ by `-9.62e-8` in threshold, `-1.6e-6` in slope, and `-2.94e-12` in log-likelihood, within the recorded tolerances.
- **Scope of external checks:** NumPy and SciPy validate formulas and the same objective on synthetic inputs. They are **not** a PsychoPy or Psychtoolbox parity run, and they do not measure physical display luminance, optical timing, or clinical outcomes.

### Staircase and simulated-observer robustness

The release documents and validates how short and long staircase configurations behave under deterministic simulated observers:

- **Robustness sweep:** 8 Weibull observers × 4 configurations (short linear, short geometric, 30-trial, and 60-trial) × 200 seeds, reporting estimation rate, missing-reason counts, bias, variance, RMSE, mean valid trials, reversals, boundary hits, and a 114-row baseline trajectory. The 3-down/1-up rule reaches its 79.37% target; an extreme threshold of 0.95 outside the `0.1–0.9` range exposes large bias and unestimable cases rather than hiding them.
- **Interpretation limits:** short staircases are useful for workflow and teaching; long/reversal-target schedules provide more evidence but still do not make a simulated result equivalent to another protocol or to clinical precision. Threshold estimates report a point estimate and `log10_sd`, not confidence intervals.
- **Evidence and guides:** [`examples/staircase_robustness`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201/examples/staircase_robustness) · [`validation/staircase_robustness.py`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/validation/staircase_robustness.py) · [`docs/validation.md`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/validation.md) · tutorials on [staircase reliability](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/tutorials/staircase-reliability.md) and [simulated observers](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/tutorials/simulated-observers.md) ([中文](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/tutorials/staircase-reliability.md)).
- **Interpretation boundaries:** the [three-Gabor lateral-masking note](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/lateral-masking.md) records why the spacing condition is an exploratory estimate and why flanker overlap and carrier phase prevent reading it as a standard psychophysical threshold or receptive-field size.

### Bilingual tutorials, documentation, and runnable examples

- **Tutorial series (English + 简体中文):** Weibull psychometrics, likelihood and fit diagnostics, simulated observers, staircase reliability, interleaved conditions, constant stimuli, multi-spatial-frequency and contrast sensitivity, sampling and aliasing, crowding and multi-targets, replay and numerical consistency, and formal proof scope. Entry point: [`docs/tutorials`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/README.md) · [中文](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/README.md).
- **Six tutorial examples with independent Python references:** `weibull_curves`, `constant_stimuli`, `likelihood_diagnostics`, `interleaved_conditions`, `sampling_limits`, and `multi_frequency`. Each example has an independent reference in [`validation/`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201/validation) and is checked on all four targets in CI.
- **Documentation gate:** `moonx scripts/docs.mbtx` checks local links, heading anchors, image paths, Markdown table columns, code fences, and English/Chinese translation pairs; the 20-topic matrix is in [`docs/topics.md`](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/topics.md).

## Installation

Verified toolchain: MoonBit `moon 0.1.20261218` / `moonc v1.0.0-rc3`. Native builds require a C compiler (MSVC on Windows); JavaScript builds require Node.js; Python 3.10+ is needed only for the independent reference checks.

```sh
moon add pu-007/gaborsight-science@0.6.0
```

Mooncakes: [pu-007/gaborsight-science@0.6.0](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0)

## Minimal runnable MoonBit example

After adding the dependency, import the `photometry` package in `moon.pkg`:

```text
import {
  "pu-007/gaborsight-science/photometry",
}

pkgtype(kind: "executable")
```

and run this `main.mbt`:

```moonbit
fn main {
  try @photometry.contrast_sensitivity(threshold=0.5) catch {
    InvalidContrast => println("invalid contrast threshold")
    OutOfRange => println("reciprocal overflow")
    _ => println("photometry error")
  } noraise {
    value => println(value)
  }
}
```

This prints `2`. More runnable examples are in [`examples/`](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201/examples), including `contrast_sensitivity`, `spacing`, `generate_stimulus`, and the six tutorial examples.

## Compatibility and upgrading

- **Compatibility:** existing 0.5.0 public APIs, example parameters, and data/CLI output formats remain valid. The generated interface adds `photometry.contrast_sensitivity`; no existing public symbol was removed or renamed.
- **Downstream projects:** continuing to pin `0.5.0` is unaffected. To use 0.6.0, update the dependency (for example `moon add pu-007/gaborsight-science@0.6.0`), review the additive `photometry` interface, and rerun your own examples and tests.
- **Data migration:** the library has no persistent data format or user-data migration. The new benchmark, memory, and audit records are additive validation artifacts.
- **Post-release repository documentation:** the repository documentation and standalone consumer examples were updated to the published version in commit [`14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c`](https://github.com/pu-007/gaborsight-science/tree/14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c) after the release. That commit updates changelog/README/consumer files; it is not part of the published 0.6.0 package, whose content is fixed at the release source commit `9687f4c82bc9e3dfa822293c0aaa899fa19de201`.

## Validation and formal proof scope

- **Tests and benchmarks:** 139 tests on each of four backends; 23 positive/negative validator cases for benchmark schema, probe bytes, and statistics; 17-scenario frame-generation benchmark and a separate memory suite; heavy external-reference workflow covering extended benchmarks, NumPy frame audit, external NumPy baseline, optional SciPy fit reference, and memory probes.
- **Formal proofs:** 22 Z3 proof targets pass with MoonBit RC3 and Z3 `4.15.4` on Linux/WSL (`frame` 18, `staircase` 2, `two_interval` 2). Proofs cover the declared discrete rules and premises; they do not prove floating-point accuracy or scientific/clinical validity. Windows currently cannot run `moon prove` because the proof harness fails with a `mkdir` anomaly before attempting goals.
- **Unverified scope:** macOS is not verified in this project; physical display luminance, compositor scaling, optical onset latency, and clinical outcomes require independent measurement.

## Release provenance

| Field | Value |
|---|---|
| Module | `pu-007/gaborsight-science` |
| Version | `0.6.0` |
| Git source SHA | `9687f4c82bc9e3dfa822293c0aaa899fa19de201` |
| Release source tree | [9687f4c82bc9e3dfa822293c0aaa899fa19de201](https://github.com/pu-007/gaborsight-science/tree/9687f4c82bc9e3dfa822293c0aaa899fa19de201) |
| Release source CI | [Science run 52651553376](https://github.com/pu-007/gaborsight-science/actions/runs/52651553376) — passed |
| Mooncakes registry archive | 362 files, 961,355 bytes |
| Mooncakes registry ZIP SHA-256 | `3d93a390fec88943ae62afce25046cdbdcfb6a5d40a143d06a079dd14ca64ffc` |
| License | MIT |
| Install | `moon add pu-007/gaborsight-science@0.6.0` · [Mooncakes docs](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0) |

**About GitHub source archives.** The `Source code (zip)` and `Source code (tar.gz)` archives attached automatically by GitHub are generated separately from the Mooncakes package. They are different artifacts from the Mooncakes registry ZIP; the SHA-256 above applies to the Mooncakes registry archive and must not be attributed to GitHub's auto-generated source archives.

**Repository-only extras.** The two standalone consumer modules under [`consumers/`](https://github.com/pu-007/gaborsight-science/tree/14b5a68033bdd9eaa85b5d14ef9ef6cadb8faf5c/consumers) (`gabor-stimulus-cli` and `psychophysics-sim`) are project-provided examples, not third-party adoption. They are excluded from the Mooncakes library archive and can be used as repository resources; the post-release documentation commit updated their dependency to the published 0.6.0 package.

## Known limitations

- Formal proofs cover declared discrete rules and premises only; they do not prove floating-point numerical accuracy or the scientific validity of an experimental design. `moon prove` is currently Linux/WSL-only here.
- NumPy and SciPy checks validate formulas and the same objective on synthetic data; they are not a PsychoPy/Psychtoolbox parity run and do not measure display timing.
- Simulated observers use synthetic Weibull responses. Physical luminance, viewing distance, optical timing, and clinical outcomes require separate measurement.
- JS/Wasm GC file-level audit coverage is constrained by the core `async/fs` target support; those targets are covered by the four-backend tests and generator contracts instead.
- Threshold estimates report point estimates and `log10_sd`; they are not confidence intervals. Short staircases remain workflow/teaching configurations, and the three-Gabor spacing condition is an exploratory estimate.

## Documentation and links

- [Repository](https://github.com/pu-007/gaborsight-science) · [English README](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/README.en.md) · [中文 README](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/README.zh-CN.md)
- [Quickstart](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/quickstart.md) · [简体中文快速上手](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/zh-CN/quickstart.md)
- [Methods & validation](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/methods-and-validation.md) · [Benchmarks](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/benchmarks.md) · [API reference](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/docs/api-reference.md)
- [Mooncakes package](https://mooncakes.io/docs/pu-007/gaborsight-science@0.6.0)
- [License (MIT)](https://github.com/pu-007/gaborsight-science/blob/9687f4c82bc9e3dfa822293c0aaa899fa19de201/LICENSE)
