<p align="center"><picture><img src="assets/hero-dark.webp" width="100%" alt="Axel Coiffard-Donaty. Self-taught, independent research. I find the bugs that don't crash. Spiking neural networks, on-device inference, computational neuroscience. Open to full-time roles and contracts."></picture></p>

<p align="center"><a href="https://github.com/search?q=is%3Apr+author%3AAxelNoun+is%3Amerged+-user%3AAxelNoun&type=pullrequests"><img src="assets/counters.svg" width="100%" alt="Pull requests merged upstream, pull requests in review, open-source projects, and Qwen3.5 decode from 73 to 80 tok/s in ExecuTorch. Counts refreshed by GitHub Actions."></a></p>

<p align="center">
  <a href="mailto:axel.cffrd.dnty@icloud.com"><img src="assets/tag-email.svg" height="38" alt="Email"></a>
  <a href="https://www.linkedin.com/in/axel-coiffard-donaty-208a9a183/"><img src="assets/tag-linkedin.svg" height="38" alt="LinkedIn"></a>
  <a href="https://x.com/AxelNoun"><img src="assets/tag-x.svg" height="38" alt="X: @AxelNoun"></a>
  <a href="#what-im-looking-for"><img src="assets/tag-open.svg" height="38" alt="Open to full-time roles and contracts"></a>
</p>
<p align="center"><img src="https://komarev.com/ghpvc/?username=AxelNoun&label=profile%20views&color=8ec3e6&style=for-the-badge&abbreviated=true" alt="Profile views"></p>

### I find the bugs that don't crash.

A parameter order that silently permutes a model's predictive draws. A CI step that stays green when its command fails. An error guard that can never fire. I work on **spiking neural networks, computational neuroscience and efficient inference**, and most of what I do comes down to one question: *is the number this tool gives me actually true?*

I'm self-taught: oncology, then bioinformatics, then AI for proteins, and now neuromorphic computing. With no lab behind me, I built my track record where anyone can check it: in other people's code, reviewed and merged by their maintainers.

Right now I'm chasing the question I can't put down: does the *feeling* of being conscious start in the brainstem or in the cortex? I'm building [open models of both theories](https://github.com/AxelNoun/selector-or-gain) to see exactly where they disagree, and I post every step on [X](https://x.com/AxelNoun).

<p align="center"><picture><img src="assets/plate-neuro-dark.webp" width="32%" alt="Vol. I, neuroscience: listening to neurons. A brain sculpted in a fine wire net, circled by beaded orbits."></picture>&nbsp;<picture><img src="assets/plate-neuromorphic-dark.webp" width="32%" alt="Vol. II, neuromorphic: compute only on events. Stacked wave-shaped layers in a fine wire net."></picture>&nbsp;<picture><img src="assets/plate-ai-dark.webp" width="32%" alt="Vol. III, AI: route tokens, sort by expert. A knot sculpted in a fine wire net."></picture></p>
<p align="center"><sub>Where my work sits: recording brains, chips that compute on events, and models that only activate what they need.</sub></p>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## Selected contributions

| Project | What I fixed or built |
|:--|:--|
| **PyTorch ExecuTorch** <br><sub>Meta · on-device inference</sub> | [**#20685**](https://github.com/pytorch/executorch/pull/20685) · Runtime **Mixture-of-Experts expert-sort** for the MLX backend's decode path: two custom ops, a wire-compatible FlatBuffer field, C++ interpreter changes, and a stride bug traced down into MLX's `matmul.cpp`. <br><sub>💬 *"Tested locally. Improves Qwen3.5 perf from 73 tok/sec to 80 tok/sec. Great job!"* — reviewer</sub> |
| **HSSM** <br><sub>Brown University · cognitive modelling</sub> | [**#1371**](https://github.com/lnccbrown/HSSM/pull/1371) · The `racing_diffusion_3` parameter order didn't match the simulator's. Fits looked fine; **posterior-predictive draws were silently wrong**. Fix plus a test over 21 model/likelihood pairs. <br><sub>💬 *"Looks good, and thanks for catching the issue."* — maintainer</sub> |
| **pyhgf** <br><sub>computational psychiatry</sub> | [**#451**](https://github.com/ComputationalPsychiatry/pyhgf/pull/451) · Fixed the **batched weight gradient of binary layers** in `rshgf.DeepNetwork`, a bug that changed the results of releases 0.3.1 and 0.3.2. The maintainer kept the regression test: it fails on the old code and passes on the fix. |
| **Brian2** <br><sub>spiking network simulator</sub> | [**#1861**](https://github.com/brian-team/brian2/pull/1861) · Removed a ~80 ms `gc.collect()` from every `Network.run()` when the warning it served is disabled, with a regression test. <br><sub>💬 *"This makes perfect sense to me, and everything looks good."* — maintainer</sub> |
| **python-neo** <br><sub>electrophysiology I/O</sub> | [**#1891**](https://github.com/NeuralEnsemble/python-neo/pull/1891) · Spike2 (CED) files stopped loading with sonpy ≥ 1.9.12, which ships three import layouts by version and platform. Restored reading and re-enabled the CED tests. Invited onto the project's authors list. <br><sub>💬 *"Looks great. Thanks."* — maintainer</sub> |
| **DeepLabCut** <br><sub>pose estimation</sub> | [**#3445**](https://github.com/DeepLabCut/DeepLabCut/pull/3445) · pandas 3 Copy-on-Write: made ten in-place mutations of read-only arrays safe across eight modules. <br><sub>💬 *"great PR, thanks for your contribution!"* — maintainer</sub> |
| **PyHealth** <br><sub>UIUC · clinical ML</sub> | [**#1179**](https://github.com/sunlabuiuc/PyHealth/pull/1179) · Support for the **MEDS** medical-event data standard: a typed Parquet scan path, a schema guard, tests, docs and a MIMIC-IV demo (+1.5k lines). |
| **SpikingJelly** <br><sub>SNN framework</sub> | [**#839**](https://github.com/fangwei123456/spikingjelly/pull/839) · In BF16 the fused CLIF Triton kernel rounded the sigmoid to exactly 1.0, so **surrogate gradients fell to zero**. Evaluating the even derivative at −\|αx\| restores them; Triton now matches PyTorch bit for bit across 7 surrogates × 3 dtypes × 40 seeds (Sigmoid was 0/40). |
| **PyHealth** <br><sub>UIUC · EEG foundation model</sub> | [**#1730**](https://github.com/sunlabuiuc/PyHealth/pull/1730) · Ported **LaBraM**, an EEG foundation model, with referential TUAB and TUEV tasks. With the released weights it matches the official code to **2.1e-14** in float64. |
| **braindecode** <br><sub>Inria · deep learning on EEG</sub> | [**#1686**](https://github.com/braindecode/braindecode/pull/1686) · Minimum-phase FIR filters in `FilterBankLayer` were **applied non-causally**; fixed, among 20 merged braindecode PRs. |

#### Latest merges <sub>· live</sub>

<!-- live:start -->
- `2026-12-30` **[braindecode/braindecode #2124](https://github.com/braindecode/braindecode/pull/2124)**: FIX TUHAbnormal, NMT: read labels from the dataset folders only
- `2026-12-30` **[braindecode/braindecode #2125](https://github.com/braindecode/braindecode/pull/2125)**: FIX SleepPhysionetChallenge2018: refuse unknown subjects
- `2026-12-30` **[open-neuromorphic/communications #178](https://github.com/open-neuromorphic/communications/pull/178)**: fix(context): keep gitignored files out of the bundle and reject unknown --since refs
- `2026-12-30` **[open-neuromorphic/ops-bots #10](https://github.com/open-neuromorphic/ops-bots/pull/10)**: fix(pr): keep the draft when GitHub does not open the PR
- `2026-12-30` **[open-neuromorphic/ops-bots #9](https://github.com/open-neuromorphic/ops-bots/pull/9)**: fix(context): fail closed on unknown audience tiers in library queries and bundle builder

<sub>Refreshed daily by GitHub Actions · last run 2026-12-31</sub>
<!-- live:end -->

<!-- open:start -->
**In review right now: [151 pull requests](https://github.com/search?q=is%3Apr+author%3AAxelNoun+is%3Aopen+-user%3AAxelNoun&type=pullrequests) in 33 projects.**

Largest groups: [executorch](https://github.com/pytorch/executorch/pulls?q=is%3Apr+author%3AAxelNoun+is%3Aopen) (36) · [genn](https://github.com/genn-team/genn/pulls?q=is%3Apr+author%3AAxelNoun+is%3Aopen) (13) · [spikeinterface](https://github.com/SpikeInterface/spikeinterface/pulls?q=is%3Apr+author%3AAxelNoun+is%3Aopen) (11) · [vbi](https://github.com/ins-amu/vbi/pulls?q=is%3Apr+author%3AAxelNoun+is%3Aopen) (8) · [pynwb](https://github.com/NeurodataWithoutBorders/pynwb/pulls?q=is%3Apr+author%3AAxelNoun+is%3Aopen) (7) · [brainprep](https://github.com/brainprepdesk/brainprep/pulls?q=is%3Apr+author%3AAxelNoun+is%3Aopen) (6).
<!-- open:end -->

### Where my code is merged

| Project | Field | Merged (live) |
|:--|:--|:--:|
| [PyTorch ExecuTorch](https://github.com/pytorch/executorch/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | on-device inference runtime (Meta) | [![merged PRs in PyTorch ExecuTorch](https://img.shields.io/github/issues-search/pytorch/executorch?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/pytorch/executorch/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [pyhgf](https://github.com/ComputationalPsychiatry/pyhgf/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | hierarchical Gaussian filters, computational psychiatry | [![merged PRs in pyhgf](https://img.shields.io/github/issues-search/ComputationalPsychiatry/pyhgf?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/ComputationalPsychiatry/pyhgf/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [Brian2](https://github.com/brian-team/brian2/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | spiking neural network simulator | [![merged PRs in Brian2](https://img.shields.io/github/issues-search/brian-team/brian2?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/brian-team/brian2/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [HSSM](https://github.com/lnccbrown/HSSM/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | hierarchical sequential sampling models (Brown) | [![merged PRs in HSSM](https://img.shields.io/github/issues-search/lnccbrown/HSSM?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/lnccbrown/HSSM/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [python-neo](https://github.com/NeuralEnsemble/python-neo/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | electrophysiology file I/O | [![merged PRs in python-neo](https://img.shields.io/github/issues-search/NeuralEnsemble/python-neo?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/NeuralEnsemble/python-neo/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [PyHealth](https://github.com/sunlabuiuc/PyHealth/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | clinical machine learning (UIUC) | [![merged PRs in PyHealth](https://img.shields.io/github/issues-search/sunlabuiuc/PyHealth?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/sunlabuiuc/PyHealth/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [SpikingJelly](https://github.com/fangwei123456/spikingjelly/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | spiking neural network framework | [![merged PRs in SpikingJelly](https://img.shields.io/github/issues-search/fangwei123456/spikingjelly?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/fangwei123456/spikingjelly/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [NeuroConv](https://github.com/catalystneuro/neuroconv/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | neurophysiology data to NWB | [![merged PRs in NeuroConv](https://img.shields.io/github/issues-search/catalystneuro/neuroconv?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/catalystneuro/neuroconv/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [PyNWB](https://github.com/NeurodataWithoutBorders/pynwb/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | Python API for the NWB neurodata format | [![merged PRs in PyNWB](https://img.shields.io/github/issues-search/NeurodataWithoutBorders/pynwb?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/NeurodataWithoutBorders/pynwb/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [DeepLabCut](https://github.com/DeepLabCut/DeepLabCut/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | markerless pose estimation | [![merged PRs in DeepLabCut](https://img.shields.io/github/issues-search/DeepLabCut/DeepLabCut?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/DeepLabCut/DeepLabCut/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [braindecode](https://github.com/braindecode/braindecode/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | deep learning on EEG (Inria) | [![merged PRs in braindecode](https://img.shields.io/github/issues-search/braindecode/braindecode?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/braindecode/braindecode/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [SpikeInterface](https://github.com/SpikeInterface/spikeinterface/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | spike sorting and electrophysiology | [![merged PRs in SpikeInterface](https://img.shields.io/github/issues-search/SpikeInterface/spikeinterface?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/SpikeInterface/spikeinterface/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [PCNtoolkit](https://github.com/predictive-clinical-neuroscience/PCNtoolkit/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | normative modelling (Donders) | [![merged PRs in PCNtoolkit](https://img.shields.io/github/issues-search/predictive-clinical-neuroscience/PCNtoolkit?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/predictive-clinical-neuroscience/PCNtoolkit/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [ssm-simulators](https://github.com/lnccbrown/ssm-simulators/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | sequential sampling simulators (Brown) | [![merged PRs in ssm-simulators](https://img.shields.io/github/issues-search/lnccbrown/ssm-simulators?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/lnccbrown/ssm-simulators/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [GeNN](https://github.com/genn-team/genn/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | GPU-enhanced neuronal networks | [![merged PRs in GeNN](https://img.shields.io/github/issues-search/genn-team/genn?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/genn-team/genn/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [NIR](https://github.com/neuromorphs/NIR/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | neuromorphic intermediate representation | [![merged PRs in NIR](https://img.shields.io/github/issues-search/neuromorphs/NIR?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/neuromorphs/NIR/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |
| [OpenRAG](https://github.com/linagora/openrag/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) | retrieval-augmented generation (Linagora) | [![merged PRs in OpenRAG](https://img.shields.io/github/issues-search/linagora/openrag?query=is%3Apr%20author%3AAxelNoun%20is%3Amerged&label=merged&style=flat-square&color=8EC3E6&labelColor=242524)](https://github.com/linagora/openrag/pulls?q=is%3Apr+author%3AAxelNoun+is%3Amerged) |

<details>
<summary><b>All merged pull requests, one line each</b></summary>
<br>

<!-- merged:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/merged-dark.png">
  <img alt="Timeline of the merge dates of the pull requests listed below, one row per project, June to December 2026." src="assets/merged-light.png" width="100%">
</picture>

| Project | What I fixed or built | Maintainer's words |
|---|---|---|
| [pytorch/executorch #20685](https://github.com/pytorch/executorch/pull/20685) | Runtime MoE expert-sort for the MLX backend: two custom ops, a wire-compatible FlatBuffer field, C++ interpreter changes, a serialization fix, and a stride bug traced into Apple's MLX `matmul.cpp` | "Tested locally. Improves Qwen3.5 perf from 73 tok/sec to 80 tok/sec. Great job!" |
| [pytorch/executorch #22372](https://github.com/pytorch/executorch/pull/22372) | Vulkan quantizer lifted integer scalars as float32 and broke integer indexing; fix + test + Buck target | merged, no changes requested |
| [pytorch/executorch #22373](https://github.com/pytorch/executorch/pull/22373) | Four error guards that could never fire (unraised exceptions, always-true `assert`) made to actually raise; tests | merged |
| [pytorch/executorch #23798](https://github.com/pytorch/executorch/pull/23798) | [muse-glimmer] Fix bf16 positional embedding interpolation on CPU | merged |
| [pytorch/executorch #24203](https://github.com/pytorch/executorch/pull/24203) | Enforce per-dim upper bounds for DYNAMIC_BOUND inputs in set_input | merged |
| [pytorch/executorch #24202](https://github.com/pytorch/executorch/pull/24202) | Raise InternalError for non-CPU constant storage in the emitter | merged |
| [pytorch/executorch #24484](https://github.com/pytorch/executorch/pull/24484) | [XNNPACK] Compose stacked activations in FuseActivationPass instead of overwriting | merged |
| [pytorch/executorch #25078](https://github.com/pytorch/executorch/pull/25078) | [XNNPACK] Run softmax in NCHW | merged |
| [pytorch/executorch #25079](https://github.com/pytorch/executorch/pull/25079) | [XNNPACK] Define a statically quantized bias once per consumer | merged |
| [pytorch/executorch #25076](https://github.com/pytorch/executorch/pull/25076) | Use Python's sign convention in executorch_prim::mod | merged |
| [pytorch/executorch #25077](https://github.com/pytorch/executorch/pull/25077) | portable: return early from amax/amin on an empty input | merged |
| [pytorch/executorch #25080](https://github.com/pytorch/executorch/pull/25080) | [XNNPACK] Do not delegate bilinear upsampling with a fractional scale factor | merged |
| [pytorch/executorch #25213](https://github.com/pytorch/executorch/pull/25213) | Use Python's rounding in executorch_prim::floordiv.int | merged |
| [pytorch/executorch #25317](https://github.com/pytorch/executorch/pull/25317) | Test the floordiv.int and mod.int division identity in prim ops | merged |
| [pytorch/executorch #26072](https://github.com/pytorch/executorch/pull/26072) | Return early on empty input in optimized log_softmax | merged |
| [pytorch/executorch #25878](https://github.com/pytorch/executorch/pull/25878) | Take the optimized dequantize_per_channel path only for a float output | merged |
| [pytorch/executorch #25900](https://github.com/pytorch/executorch/pull/25900) | Scale the kept elements in portable native_dropout | merged |
| [pytorch/executorch #26067](https://github.com/pytorch/executorch/pull/26067) | Require the default dim order in the softmax and log_softmax argument check | merged |
| [pytorch/executorch #26120](https://github.com/pytorch/executorch/pull/26120) | Match eager for NaN in portable bucketize | merged |
| [pytorch/executorch #26751](https://github.com/pytorch/executorch/pull/26751) | Compute portable group_norm moments in two passes | merged |
| [pytorch/executorch #25970](https://github.com/pytorch/executorch/pull/25970) | Fix quantize_arm for zero points far from the quantized range | merged |
| [pytorch/executorch #26821](https://github.com/pytorch/executorch/pull/26821) | [XNNPACK] Lower max.dim without indices to a static reduction | merged |
| [pytorch/executorch #26822](https://github.com/pytorch/executorch/pull/26822) | [XNNPACK] Support PReLU and 2D pooling on inputs that are not 4D | merged |
| [sunlabuiuc/PyHealth #1179](https://github.com/sunlabuiuc/PyHealth/pull/1179) | MEDS (Medical Event Data Standard) dataset support: typed Parquet scan path, schema guard, tests, docs, MIMIC-IV demo (+1,526 lines) | "lgtm" |
| [sunlabuiuc/PyHealth #1203](https://github.com/sunlabuiuc/PyHealth/pull/1203) | External review of an OMOP drug-recommendation task: found a self-leakage bug and a fixture that could not detect the regression it targeted; two hardening commits integrated | author merged my commits |
| [sunlabuiuc/PyHealth #1187](https://github.com/sunlabuiuc/PyHealth/pull/1187) | Add PTB-XL dataset support (ECG) | merged |
| [sunlabuiuc/PyHealth #1344](https://github.com/sunlabuiuc/PyHealth/pull/1344) | Normalise URL paths with posixpath in clean_path | merged |
| [sunlabuiuc/PyHealth #1470](https://github.com/sunlabuiuc/PyHealth/pull/1470) | Key the TUAB/TUEV metadata home cache by root | merged |
| [sunlabuiuc/PyHealth #1472](https://github.com/sunlabuiuc/PyHealth/pull/1472) | Fix SleepStagingSleepEDF on nights without every stage; harden SleepEDFDataset metadata | merged |
| [sunlabuiuc/PyHealth #1509](https://github.com/sunlabuiuc/PyHealth/pull/1509) | Add the Helsinki neonatal EEG dataset and SeizureDetectionHelsinki | merged |
| [sunlabuiuc/PyHealth #1520](https://github.com/sunlabuiuc/PyHealth/pull/1520) | Add the HUP iEEG epilepsy dataset and SOZLocalizationHUP | merged |
| [sunlabuiuc/PyHealth #1474](https://github.com/sunlabuiuc/PyHealth/pull/1474) | Log skipped TUH recordings and accept float rates in EEGAbnormalTUAB | merged |
| [sunlabuiuc/PyHealth #1476](https://github.com/sunlabuiuc/PyHealth/pull/1476) | Add EEGNet (Lawhern et al., 2018) for EEG signal classification | merged |
| [sunlabuiuc/PyHealth #1512](https://github.com/sunlabuiuc/PyHealth/pull/1512) | Add the AHEPA dementia EEG dataset and DementiaClassificationAHEPA | merged |
| [sunlabuiuc/PyHealth #1505](https://github.com/sunlabuiuc/PyHealth/pull/1505) | Add the HMC sleep staging database and SleepStagingHMC | merged |
| [sunlabuiuc/PyHealth #1600](https://github.com/sunlabuiuc/PyHealth/pull/1600) | Size TUEV event windows with round() so float resample rates work | merged |
| [sunlabuiuc/PyHealth #1601](https://github.com/sunlabuiuc/PyHealth/pull/1601) | Require 200 Hz when TUEV/TUAB compute the stft field | merged |
| [sunlabuiuc/PyHealth #1730](https://github.com/sunlabuiuc/PyHealth/pull/1730) | Add LaBraM, an EEG foundation model, with referential TUAB and TUEV tasks | merged |
| [sunlabuiuc/PyHealth #1766](https://github.com/sunlabuiuc/PyHealth/pull/1766) | Add Brain Network Transformer for connectome classification | merged |
| [sunlabuiuc/PyHealth #1767](https://github.com/sunlabuiuc/PyHealth/pull/1767) | Add the HBN-EEG dataset and a psychopathology regression task | merged |
| [sunlabuiuc/PyHealth #1774](https://github.com/sunlabuiuc/PyHealth/pull/1774) | Add an HBN-EEG response time regression task | merged |
| [sunlabuiuc/PyHealth #1805](https://github.com/sunlabuiuc/PyHealth/pull/1805) | Follow the paper's fine-tuning schedule in the LaBraM TUH example | merged |
| [sunlabuiuc/PyHealth #1507](https://github.com/sunlabuiuc/PyHealth/pull/1507) | Stop float error in split ratios from changing split sizes | merged |
| [sunlabuiuc/PyHealth #1833](https://github.com/sunlabuiuc/PyHealth/pull/1833) | Relax the MNE pin from ~=1.10.0 to >=1.10,<2 | merged |
| [lnccbrown/HSSM #1371](https://github.com/lnccbrown/HSSM/pull/1371) | Parameter order permuted between HSSM and ssm-simulators: fits were fine, predictive draws silently wrong; fix + test over 21 model/likelihood pairs | "Looks good, and thanks for catching the issue." |
| [lnccbrown/HSSM #1411](https://github.com/lnccbrown/HSSM/pull/1411) | The balanced-panel error message suggested `sort_values('participant_id')`, an unstable sort that scrambles each participant's trial order (which the RL likelihood reads) and still passes validation; stable sort suggested, docstrings, tests | "…this is a real bug and a clean fix." |
| [lnccbrown/HSSM #1415](https://github.com/lnccbrown/HSSM/pull/1415) | Follow-up to #1411 from the maintainer's review: the test of the balanced-panel check sorted with the default (unstable) sort that #1410 warns against; it now uses `kind="stable"` | "lgtm! thanks @AxelNoun" |
| [lnccbrown/HSSM #1448](https://github.com/lnccbrown/HSSM/pull/1448) | fix(utils): index log-likelihood draws by position, not coordinate value | merged |
| [lnccbrown/HSSM #1450](https://github.com/lnccbrown/HSSM/pull/1450) | fix(utils): find missing-RT rows by the rt column in _rearrange_data | merged |
| [lnccbrown/HSSM #1454](https://github.com/lnccbrown/HSSM/pull/1454) | fix(rldm): give the angle LAN -1/1 choices for 0/1 responses | merged |
| [lnccbrown/HSSM #1455](https://github.com/lnccbrown/HSSM/pull/1455) | fix(hssm): reorder fixed-vector parameters with the rows _rearrange_data moves | merged |
| [lnccbrown/HSSM #1502](https://github.com/lnccbrown/HSSM/pull/1502) | fix(utils): refuse Bambi's multi-column responses in log_likelihood | merged |
| [lnccbrown/HSSM #1414](https://github.com/lnccbrown/HSSM/pull/1414) | fix(plotting): simulate cartoon predicted RTs at the simulator's default step | merged |
| [lnccbrown/HSSM #1503](https://github.com/lnccbrown/HSSM/pull/1503) | fix(dist): simulate fixed-vector parameters with their values | merged |
| [lnccbrown/HSSM #1549](https://github.com/lnccbrown/HSSM/pull/1549) | Restore floatX through set_floatX in the fixed-vector fixture (#1527) | merged |
| [DeepLabCut #3445](https://github.com/DeepLabCut/DeepLabCut/pull/3445) | pandas 3 Copy-on-Write: ten in-place mutations on read-only arrays made safe across eight modules | "definitely correct and very helpful!" |
| [brian-team/brian2 #1861](https://github.com/brian-team/brian2/pull/1861) | ~80 ms `gc.collect()` per `Network.run()` skipped when the warning it served is disabled; regression test | "This makes perfect sense to me, and everything looks good." |
| [brian-team/brian2 #1885](https://github.com/brian-team/brian2/pull/1885) | Developer guidelines refresh (scope I proposed in #1827/#1829) | "Thanks, LGTM!" |
| [brian-team/brian2 #1896](https://github.com/brian-team/brian2/pull/1896) | Dangling pointer diagnosed in #1893: the random state now stores the Cython random-number buffers by value instead of the address of a buffer freed on refill, so `restore()` no longer reads freed memory; older stored states handled with a warning; test | "Thanks, LGTM!" |
| [brian-team/brian2 #1903](https://github.com/brian-team/brian2/pull/1903) | Return copies, not views on C++ dynamic arrays, from x[:] and StateMonitor accessors (regression since 2.10) | merged |
| [brian-team/brian2 #1928](https://github.com/brian-team/brian2/pull/1928) | Fix `linspace` and `where` dropping units when a plain `0` is combined with a quantity | merged |
| [brian-team/brian2 #1891](https://github.com/brian-team/brian2/pull/1891) | Fix BinomialFunction sampling in generated code (Cython bias for p > 0.5, exact constants, underflow check) | merged |
| [NeuralEnsemble/python-neo #1891](https://github.com/NeuralEnsemble/python-neo/pull/1891) | `CedRawIO` broken by sonpy ≥ 1.9.12 (three import layouts by version and platform); CED tests re-enabled; test extra fixed | "Looks great. Thanks." — added to the neo 0.14.6 author list |
| [NeuralEnsemble/python-neo #1912](https://github.com/NeuralEnsemble/python-neo/pull/1912) | CI step stayed green when `git ls-remote` failed (exit status of `echo`); `pipefail`, emptiness check, error annotation; backed by log counts | approved by two maintainers |
| [NeuralEnsemble/python-neo #1911](https://github.com/NeuralEnsemble/python-neo/pull/1911) | Python 3.9 dropped from a matrix that had failed weekly since February | approved |
| [NeuralEnsemble/python-neo #1913](https://github.com/NeuralEnsemble/python-neo/pull/1913) | Apply the sonpy platform marker to the ced and all extras | merged |
| [catalystneuro/neuroconv #1855](https://github.com/catalystneuro/neuroconv/pull/1855) | `spike2` extra had a PEP 508 marker that could never be satisfied; platform-aware test | "This is ready to go" |
| [catalystneuro/neuroconv #1914](https://github.com/catalystneuro/neuroconv/pull/1914) | Re-enable Spike2 real-data tests on platforms with sonpy wheels | merged |
| [catalystneuro/neuroconv #2362](https://github.com/catalystneuro/neuroconv/pull/2362) | Read multi-animal CSV files in `DeepLabCutInterface` | merged |
| [catalystneuro/neuroconv #2399](https://github.com/catalystneuro/neuroconv/pull/2399) | Select the electrodes of the right units in `add_sorting_to_nwbfile` | merged |
| [fangwei123456/spikingjelly #692](https://github.com/fangwei123456/spikingjelly/pull/692) | Dead assertion on an attribute never defined in the repository's history | merged |
| [fangwei123456/spikingjelly #808](https://github.com/fangwei123456/spikingjelly/pull/808) | Fix empty intervals and boundary rounding in time-based frame splitting | merged |
| [fangwei123456/spikingjelly #809](https://github.com/fangwei123456/spikingjelly/pull/809) | Download the SSC archives in SpikingSpeechCommands | merged |
| [fangwei123456/spikingjelly #833](https://github.com/fangwei123456/spikingjelly/pull/833) | fix(op_counter): fix rules that crash or miscount in the FLOP, memory and AC counters | merged |
| [fangwei123456/spikingjelly #832](https://github.com/fangwei123456/spikingjelly/pull/832) | fix(op_counter): cover ATen ops missing from FLOP and memory-access rules | merged |
| [fangwei123456/spikingjelly #835](https://github.com/fangwei123456/spikingjelly/pull/835) | fix(nir_exchange): report unsupported modules in export_to_nir | merged |
| [fangwei123456/spikingjelly #839](https://github.com/fangwei123456/spikingjelly/pull/839) | fix(clif): keep positive-tail Sigmoid surrogate gradients in the Triton kernel | merged |
| [fangwei123456/spikingjelly #840](https://github.com/fangwei123456/spikingjelly/pull/840) | fix(neuron): build FlexSN Triton kernels on a first call under torch.compile | merged |
| [fangwei123456/spikingjelly #841](https://github.com/fangwei123456/spikingjelly/pull/841) | fix(examples): make checkpoints and dataset caches loadable with torch.load weights_only default | merged |
| [fangwei123456/spikingjelly #842](https://github.com/fangwei123456/spikingjelly/pull/842) | fix(examples): repair argument defaults, class counts and plots in classification examples | merged |
| [fangwei123456/spikingjelly #838](https://github.com/fangwei123456/spikingjelly/pull/838) | test: skip native CUDA layout cases when the extension is not built | merged |
| [fangwei123456/spikingjelly #846](https://github.com/fangwei123456/spikingjelly/pull/846) | fix(torch2triton): use round-half-to-even and emit non-finite float constants | merged |
| [fangwei123456/spikingjelly #847](https://github.com/fangwei123456/spikingjelly/pull/847) | fix(ops): validate neuron parameters on every provider and match Triton surrogates exactly | merged |
| [fangwei123456/spikingjelly #850](https://github.com/fangwei123456/spikingjelly/pull/850) | fix(neuron): stop ILC nodes from mutating their input sequence | merged |
| [fangwei123456/spikingjelly #851](https://github.com/fangwei123456/spikingjelly/pull/851) | fix(neuron): keep MPBN threshold folding exact under soft reset | merged |
| [fangwei123456/spikingjelly #852](https://github.com/fangwei123456/spikingjelly/pull/852) | fix(neuron): validate sequence length in fixed-T neurons | merged |
| [fangwei123456/spikingjelly #853](https://github.com/fangwei123456/spikingjelly/pull/853) | fix(op_counter): divide NeuroMC conv MACs by groups, as the reference does | merged |
| [fangwei123456/spikingjelly #854](https://github.com/fangwei123456/spikingjelly/pull/854) | fix(lynxi_exchange): honor non-zero v_reset and BatchNorm track_running_stats | merged |
| [fangwei123456/spikingjelly #865](https://github.com/fangwei123456/spikingjelly/pull/865) | fix(functional): let t_last_seq_to_ann_forward run random modules such as Dropout | merged |
| [fangwei123456/spikingjelly #868](https://github.com/fangwei123456/spikingjelly/pull/868) | fix(datasets): fix SpeechCommands weights, Bullying10k split order, NAV Gesture event loss and sub-dataset links | merged |
| [fangwei123456/spikingjelly #870](https://github.com/fangwei123456/spikingjelly/pull/870) | fix(neuron): seed GatedLIFNode with Torch, support soft reset in SimpleLIFNode, and clean extra_repr | merged |
| [fangwei123456/spikingjelly #872](https://github.com/fangwei123456/spikingjelly/pull/872) | docs: note the TE GELU approximation in FP8 conversion and BatchNorm with temporal chunks | merged |
| [fangwei123456/spikingjelly #873](https://github.com/fangwei123456/spikingjelly/pull/873) | fix(ann2snn): skip conv-bn fusion for convolution modules called more than once | merged |
| [fangwei123456/spikingjelly #855](https://github.com/fangwei123456/spikingjelly/pull/855) | fix(profiler, op_counter): fix hook profiler crashes and let Lemaire strict mode accept Flatten | merged |
| [fangwei123456/spikingjelly #866](https://github.com/fangwei123456/spikingjelly/pull/866) | fix(neuron): reject state shape changes in stateful modules outside BaseNode | merged |
| [fangwei123456/spikingjelly #867](https://github.com/fangwei123456/spikingjelly/pull/867) | fix(layer): explicit errors for VotingLayer, DropConnectLinear and empty sequences; accept output_size in ConvTranspose | merged |
| [fangwei123456/spikingjelly #869](https://github.com/fangwei123456/spikingjelly/pull/869) | fix(model): pass fc_hw only to the OTTT VGG classifier and split SpikeDHS get_params | merged |
| [fangwei123456/spikingjelly #871](https://github.com/fangwei123456/spikingjelly/pull/871) | fix: small fixes in lava_exchange, Gaussian kernel shapes and ChannelShardBatchNorm momentum | merged |
| [fangwei123456/spikingjelly #875](https://github.com/fangwei123456/spikingjelly/pull/875) | fix(ann2snn): follow nn.MultiheadAttention when attn_mask and is_causal are both given | merged |
| [fangwei123456/spikingjelly #874](https://github.com/fangwei123456/spikingjelly/pull/874) | fix(ann2snn): convert indexed MultiheadAttention outputs and restart single-step SDPA accumulation | merged |
| [fangwei123456/spikingjelly #890](https://github.com/fangwei123456/spikingjelly/pull/890) | fix(model): reject fc_hw with the full OTTT VGG classifier | merged |
| [fangwei123456/spikingjelly #891](https://github.com/fangwei123456/spikingjelly/pull/891) | fix(datasets): report sub-dataset copies and warn before NAV Gesture rebuilds | merged |
| [fangwei123456/spikingjelly #904](https://github.com/fangwei123456/spikingjelly/pull/904) | fix(neuron): skip the voltage buffer in explicit-precision IF and PLIF | merged |
| [ComputationalPsychiatry/pyhgf #448](https://github.com/ComputationalPsychiatry/pyhgf/pull/448) | Use all volatility and value children in the unbounded volatility update | merged |
| [ComputationalPsychiatry/pyhgf #449](https://github.com/ComputationalPsychiatry/pyhgf/pull/449) | Fix remove_node on nodes with several edges, and drop the coupling function of a removed value child | merged |
| [ComputationalPsychiatry/pyhgf #450](https://github.com/ComputationalPsychiatry/pyhgf/pull/450) | Fix add_edges dropping value children, ignoring coupling_fn and mismatching coupling strengths | merged |
| [ComputationalPsychiatry/pyhgf #451](https://github.com/ComputationalPsychiatry/pyhgf/pull/451) | Fix the batched weight gradient of binary layers in rshgf.DeepNetwork (changes results of 0.3.1 and 0.3.2) | merged |
| [INM-6/microcircuit-PD14-model #111](https://github.com/INM-6/microcircuit-PD14-model/pull/111) | Describe how thalamocortical inputs scale in the model description | merged |
| [NeurodataWithoutBorders/aqnwb #407](https://github.com/NeurodataWithoutBorders/aqnwb/pull/407) | Fix writeDataBlock writing one element for a block of length 0 | merged |
| [NeurodataWithoutBorders/aqnwb #408](https://github.com/NeurodataWithoutBorders/aqnwb/pull/408) | Fix ElectricalSeries.electrodes storing global indices instead of table rows | merged |
| [NeurodataWithoutBorders/pynwb #2288](https://github.com/NeurodataWithoutBorders/pynwb/pull/2288) | Fix creating an electrode table region from a slice | merged |
| [NeurodataWithoutBorders/pynwb #2290](https://github.com/NeurodataWithoutBorders/pynwb/pull/2290) | Fix get_unit_spike_times with a negative index and in_interval | merged |
| [NeurodataWithoutBorders/pynwb #2291](https://github.com/NeurodataWithoutBorders/pynwb/pull/2291) | Skip empty items when splitting a tags string in add_interval | merged |
| [NeurodataWithoutBorders/pynwb #2292](https://github.com/NeurodataWithoutBorders/pynwb/pull/2292) | Fix a zero-rate TimeSeries whose data length is not known | merged |
| [NeurodataWithoutBorders/pynwb #2293](https://github.com/NeurodataWithoutBorders/pynwb/pull/2293) | Check the number of channels of 3D ElectricalSeries data | merged |
| [NeurodataWithoutBorders/pynwb #2294](https://github.com/NeurodataWithoutBorders/pynwb/pull/2294) | Do not check 2D SpikeEventSeries data against the electrodes | merged |
| [SpikeInterface/spikeinterface #4921](https://github.com/SpikeInterface/spikeinterface/pull/4921) | Fix `select_periods` dropping metadata, recording, times and empty segments | merged |
| [SpikeInterface/spikeinterface #4922](https://github.com/SpikeInterface/spikeinterface/pull/4922) | Fix saving a recording when only some segments have a `t_start` | merged |
| [SpikeInterface/spikeinterface #4923](https://github.com/SpikeInterface/spikeinterface/pull/4923) | Fix binary save when only some segments have a time vector | merged |
| [SpikeInterface/spikeinterface #4984](https://github.com/SpikeInterface/spikeinterface/pull/4984) | Accept arrays in `BaseSorting.time_to_sample_index` without a recording | merged |
| [SpikeInterface/spikeinterface #4992](https://github.com/SpikeInterface/spikeinterface/pull/4992) | Pass `percentage` and `maximum_rate` to the `random_spikes` selection | merged |
| [SpikeInterface/spikeinterface #4994](https://github.com/SpikeInterface/spikeinterface/pull/4994) | Fix `depth_order` with `channel_ids` | merged |
| [SpikeInterface/spikeinterface #5013](https://github.com/SpikeInterface/spikeinterface/pull/5013) | Fix the pykilosort, spykingcircus and rtsort wrappers | merged |
| [SpikeInterface/spikeinterface #5012](https://github.com/SpikeInterface/spikeinterface/pull/5012) | Keep the time bins of `interpolate_motion` when the recording is rebuilt | merged |
| [SpikeInterface/spikeinterface #4985](https://github.com/SpikeInterface/spikeinterface/pull/4985) | Fix spike labels in `export_to_phy` when the sorting has empty units | merged |
| [SpikeInterface/spikeinterface #5023](https://github.com/SpikeInterface/spikeinterface/pull/5023) | Use `delta_time` for the agreement spike trains of `compare_multiple_sorters` | merged |
| [SpikeInterface/spikeinterface #4995](https://github.com/SpikeInterface/spikeinterface/pull/4995) | Keep repeated steps in `get_preprocessing_list_from_file` | merged |
| [SpikeInterface/spikeinterface #5025](https://github.com/SpikeInterface/spikeinterface/pull/5025) | Return only the requested channels in `directional_derivative` | merged |
| [SpikeInterface/spikeinterface #5026](https://github.com/SpikeInterface/spikeinterface/pull/5026) | Check the output folder on the host in `run_sorter_container` | merged |
| [SpikeInterface/spikeinterface #5028](https://github.com/SpikeInterface/spikeinterface/pull/5028) | Copy binary recordings with a file offset in Kilosort wrappers | merged |
| [SpikeInterface/spikeinterface #4983](https://github.com/SpikeInterface/spikeinterface/pull/4983) | Fix partial reads of channel-major binary files (`time_axis=1`) | merged |
| [SpikeInterface/spikeinterface #5029](https://github.com/SpikeInterface/spikeinterface/pull/5029) | Fix correlogram order in `plot_potential_merges` | merged |
| [SpikeInterface/spikeinterface #5052](https://github.com/SpikeInterface/spikeinterface/pull/5052) | Keep all init arguments in the kwargs of the Phy and Kilosort extractors | merged |
| [SpikeInterface/spikeinterface #5047](https://github.com/SpikeInterface/spikeinterface/pull/5047) | Search the whole chunk in `matched_filtering` peak detection | merged |
| [SpikeInterface/spikeinterface #4993](https://github.com/SpikeInterface/spikeinterface/pull/4993) | Keep the requested channel order in `aggregate_channels` | merged |
| [SpikeInterface/spikeinterface #5027](https://github.com/SpikeInterface/spikeinterface/pull/5027) | Build the pre-peeler sorting with one array per segment in `tridesclous2` and `lupin` | merged |
| [SpikeInterface/spikeinterface #5040](https://github.com/SpikeInterface/spikeinterface/pull/5040) | Add `is_categorical_` to every tree of GradientBoosting models on load | merged |
| [SpikeInterface/spikeinterface #5094](https://github.com/SpikeInterface/spikeinterface/pull/5094) | Fix `get_main_channels` with `peak_sign="neg"` and `peak_mode="at_index"` | merged |
| [SpikeInterface/spikeinterface #5097](https://github.com/SpikeInterface/spikeinterface/pull/5097) | Raise an error in `silence_periods` with `mode="noise"` for unsigned recordings | merged |
| [SpikeInterface/spikeinterface #5098](https://github.com/SpikeInterface/spikeinterface/pull/5098) | Fix `SortingAnalyzer.compute` when an extension class is unknown | merged |
| [SpikeInterface/spikeinterface #5102](https://github.com/SpikeInterface/spikeinterface/pull/5102) | Use templates in uV in `estimate_sparsity` | merged |
| [SpikeInterface/spikeinterface #5103](https://github.com/SpikeInterface/spikeinterface/pull/5103) | Fix `compute_motion` and `correct_motion` with `select_kwargs` | merged |
| [braindecode/braindecode #1655](https://github.com/braindecode/braindecode/pull/1655) | FIX TUH: add_physician_reports no longer reads the _date.txt side file as the report | merged |
| [braindecode/braindecode #1686](https://github.com/braindecode/braindecode/pull/1686) | FIX FilterBankLayer: apply minimum-phase FIR filters causally | merged |
| [braindecode/braindecode #1762](https://github.com/braindecode/braindecode/pull/1762) | FIX BaseConcatDataset.split: raise when the split column has missing values | merged |
| [braindecode/braindecode #1763](https://github.com/braindecode/braindecode/pull/1763) | FIX create_fixed_length_windows: explicit error when the window exceeds the offset interval | merged |
| [braindecode/braindecode #1824](https://github.com/braindecode/braindecode/pull/1824) | FIX channels_shuffle: draw the channel mask and the permutation from one generator | merged |
| [braindecode/braindecode #1825](https://github.com/braindecode/braindecode/pull/1825) | FIX filterbank: mark the frequency bands of bad channels as bad | merged |
| [braindecode/braindecode #1827](https://github.com/braindecode/braindecode/pull/1827) | FIX MOABBDataset: keep trials in place when first_samp is not 0 | merged |
| [braindecode/braindecode #1828](https://github.com/braindecode/braindecode/pull/1828) | FIX NMT: match Labels.csv by record name without recording_ids too | merged |
| [braindecode/braindecode #1832](https://github.com/braindecode/braindecode/pull/1832) | FIX FilterBankLayer: default iir_params output to ba and keep the caller's dict | merged |
| [braindecode/braindecode #1833](https://github.com/braindecode/braindecode/pull/1833) | FIX EEGRegressor: compare squeezed predictions with their own target | merged |
| [braindecode/braindecode #1834](https://github.com/braindecode/braindecode/pull/1834) | FIX create_fixed_length_windows: refuse offsets outside the recording | merged |
| [braindecode/braindecode #1839](https://github.com/braindecode/braindecode/pull/1839) | FIX aggregate_probas: do not read outside the buffer of Fortran-ordered logits | merged |
| [braindecode/braindecode #1848](https://github.com/braindecode/braindecode/pull/1848) | FIX ChannelLayer: do not copy a positioned scalp derivation into its anode | merged |
| [braindecode/braindecode #1849](https://github.com/braindecode/braindecode/pull/1849) | FIX MOABBDataset: add interval[0] once to trials that MOABB already shifted | merged |
| [braindecode/braindecode #1860](https://github.com/braindecode/braindecode/pull/1860) | FIX models: printing or get_output_shape() no longer builds lazy layers | merged |
| [braindecode/braindecode #1866](https://github.com/braindecode/braindecode/pull/1866) | FIX CodeBrain: keep the kernel norm in a copy fed through its buffers | merged |
| [braindecode/braindecode #1867](https://github.com/braindecode/braindecode/pull/1867) | FIX AttentionBaseNet: size fca and ge attention for even temporal kernels | merged |
| [braindecode/braindecode #1868](https://github.com/braindecode/braindecode/pull/1868) | FIX MEDFormer: size the patch position table by the largest patch count | merged |
| [braindecode/braindecode #1869](https://github.com/braindecode/braindecode/pull/1869) | FIX Pratibha2: a constant channel z-scores to 0 at any finite value | merged |
| [braindecode/braindecode #1871](https://github.com/braindecode/braindecode/pull/1871) | FIX get_config: keep NumPy scalar arguments as Python numbers | merged |
| [braindecode/braindecode #1931](https://github.com/braindecode/braindecode/pull/1931) | FIX EEGDINO: refuse more input channels than n_channel_embeddings | merged |
| [braindecode/braindecode #1932](https://github.com/braindecode/braindecode/pull/1932) | FIX MEGGPT.encode_tokens: average features only over the kept steps before lengths | merged |
| [braindecode/braindecode #1933](https://github.com/braindecode/braindecode/pull/1933) | FIX PBT: keep the fixed class token in a non-persistent buffer so .to() moves it | merged |
| [braindecode/braindecode #1934](https://github.com/braindecode/braindecode/pull/1934) | FIX NeuroRVQ, NeuroRVQTokenizer: read an inferred rate within 1e-6 Hz of an integer as that integer | merged |
| [braindecode/braindecode #1935](https://github.com/braindecode/braindecode/pull/1935) | FIX Labram decoder mode: ignore ch_names and refuse patch_size > n_times at construction | merged |
| [braindecode/braindecode #2124](https://github.com/braindecode/braindecode/pull/2124) | FIX TUHAbnormal, NMT: read labels from the dataset folders only | merged |
| [braindecode/braindecode #2125](https://github.com/braindecode/braindecode/pull/2125) | FIX SleepPhysionetChallenge2018: refuse unknown subjects | merged |
| [genn-team/genn #778](https://github.com/genn-team/genn/pull/778) | Fix FFI type of Int64 | merged |
| [kmheckel/spyx #83](https://github.com/kmheckel/spyx/pull/83) | fix(nir): raise instead of skipping layers to_nir cannot export | merged |
| [kmheckel/spyx #84](https://github.com/kmheckel/spyx/pull/84) | fix(data): angle_code never fires its last channel below max_val | merged |
| [kmheckel/spyx #86](https://github.com/kmheckel/spyx/pull/86) | fix(nir): export conv dilation, groups and strided SAME padding | merged |
| [kmheckel/spyx #88](https://github.com/kmheckel/spyx/pull/88) | fix(data): stop GrainLoader after one epoch | merged |
| [kmheckel/spyx #89](https://github.com/kmheckel/spyx/pull/89) | fix(nir): connect recurrent subgraph input to the neuron | merged |
| [kmheckel/spyx #90](https://github.com/kmheckel/spyx/pull/90) | fix(quant): keep recurrent weights in fp32 | merged |
| [kmheckel/spyx #91](https://github.com/kmheckel/spyx/pull/91) | fix(phasor): decode spikes at the centre of their time bin | merged |
| [kmheckel/spyx #92](https://github.com/kmheckel/spyx/pull/92) | fix(experimental): differentiate packed_quant_dense inside scan and jit | merged |
| [linagora/openrag #1525](https://github.com/linagora/openrag/pull/1525) | fix(chunking): count the replayed row before adding it to a table chunk | merged |
| [lnccbrown/ssm-simulators #417](https://github.com/lnccbrown/ssm-simulators/pull/417) | Fix racing_diffusion_model stopping rule on same-step crossings | merged |
| [lnccbrown/ssm-simulators #430](https://github.com/lnccbrown/ssm-simulators/pull/430) | Write uniform mixture rows in the one-hot layout when separate_response_channels=True | merged |
| [lnccbrown/ssm-simulators #431](https://github.com/lnccbrown/ssm-simulators/pull/431) | Fix the sign in the angle and conflict_gamma boundary docstrings | merged |
| [neuromorphs/NIR #201](https://github.com/neuromorphs/NIR/pull/201) | fix: Use full kernel shape in Conv2d output shape inference | merged |
| [neuromorphs/NIR #213](https://github.com/neuromorphs/NIR/pull/213) | fix: propagate type_check to nested subgraphs in NIRGraph.from_dict | merged |
| [neuromorphs/NIR #214](https://github.com/neuromorphs/NIR/pull/214) | fix: small consistency fixes in Linear, Conv2d and NIRGraph | merged |
| [neuromorphs/NIR #216](https://github.com/neuromorphs/NIR/pull/216) | fix: copy node weights only once in NIRGraph.to_dict | merged |
| [neuromorphs/NIR #204](https://github.com/neuromorphs/NIR/pull/204) | fix: Account for groups in Conv1d and Conv2d input channels | merged |
| [open-neuromorphic/communications #178](https://github.com/open-neuromorphic/communications/pull/178) | fix(context): keep gitignored files out of the bundle and reject unknown --since refs | merged |
| [open-neuromorphic/open-neuromorphic.github.io #585](https://github.com/open-neuromorphic/open-neuromorphic.github.io/pull/585) | fix(hardware): correct ODIN and ROLLS synapse counts and py-spinnaker2 link | merged |
| [open-neuromorphic/ops-bots #4](https://github.com/open-neuromorphic/ops-bots/pull/4) | fix(social): keep published state when another platform is saved | merged |
| [open-neuromorphic/ops-bots #5](https://github.com/open-neuromorphic/ops-bots/pull/5) | fix(onr): retry license lookups after transient arXiv failures instead of caching them as unknown | merged |
| [open-neuromorphic/ops-bots #6](https://github.com/open-neuromorphic/ops-bots/pull/6) | fix(social): grey out review buttons while a video is being published | merged |
| [open-neuromorphic/ops-bots #10](https://github.com/open-neuromorphic/ops-bots/pull/10) | fix(pr): keep the draft when GitHub does not open the PR | merged |
| [open-neuromorphic/ops-bots #7](https://github.com/open-neuromorphic/ops-bots/pull/7) | fix(context): redact more credential formats in context bundles | merged |
| [open-neuromorphic/ops-bots #8](https://github.com/open-neuromorphic/ops-bots/pull/8) | fix(library): never overwrite library.json after a failed load | merged |
| [open-neuromorphic/ops-bots #9](https://github.com/open-neuromorphic/ops-bots/pull/9) | fix(context): fail closed on unknown audience tiers in library queries and bundle builder | merged |
| [predictive-clinical-neuroscience/PCNtoolkit #623](https://github.com/predictive-clinical-neuroscience/PCNtoolkit/pull/623) | fix: score compare_hbr_models on the fit data | merged |
| [predictive-clinical-neuroscience/PCNtoolkit #645](https://github.com/predictive-clinical-neuroscience/PCNtoolkit/pull/645) | fix: account for offset uncertainty in BLR.transfer | merged |
| [predictive-clinical-neuroscience/PCNtoolkit #656](https://github.com/predictive-clinical-neuroscience/PCNtoolkit/pull/656) | fix: use log mean density for HBR logp | merged |
<!-- merged:end -->
</details>

### Diagnoses maintainers agreed with

- [pytorch/pytorch #200949](https://github.com/pytorch/pytorch/issues/200949) — `grid_sample` on CPU returns wrong values for fp16/bf16 when a gather offset exceeds 32,767 (int16 offset overflow in the vectorized kernel). Labelled "module: correctness (silent)".
- [brian2 #1893](https://github.com/brian-team/brian2/issues/1893) — `restore(restore_random_state=True)` uses a dangling pointer after a RNG buffer refill (Cython target). Maintainer: "I agree with the analysis and the proposed solution." Fixed in [#1896](https://github.com/brian-team/brian2/pull/1896), merged.
- [ml-explore/mlx-lm #1700](https://github.com/ml-explore/mlx-lm/issues/1700) — fused Metal KL/JS kernels reused one threadgroup buffer for max and sum exchanges without a barrier; my fix ([#1719](https://github.com/ml-explore/mlx-lm/pull/1719)) was reproduced independently on an M5 Max (26/50 → 0/50 mismatches). Closed by the maintainers for review capacity, not on technical grounds.
- [PCNtoolkit #600](https://github.com/predictive-clinical-neuroscience/PCNtoolkit/issues/600) — MLL/MSLL used the posterior mean of log p instead of log p(y | D, x) (Jensen bias). Collaborator: "To me it makes sense… I would change it."

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## Built in the open

My own repositories say what has been validated and what hasn't. A clean negative result counts as a result.

<p align="center"><a href="https://github.com/AxelNoun/neurovis3d"><img src="assets/card-neurovis3d.svg" width="49%" alt="NeuroVis3D: live diagnostics for spiking neural networks trained with surrogate gradients"></a>&nbsp;<a href="https://github.com/AxelNoun/tpl-lab"><img src="assets/card-tpl-lab.svg" width="49%" alt="TPL-Lab: a pre-registered falsification test on Allen Neuropixels data"></a></p>
<p align="center"><a href="https://github.com/AxelNoun/kinoscope"><img src="assets/card-kinoscope.svg" width="49%" alt="KinoScope: kinase-inhibitor affinity prediction under a leakage-free evaluation protocol"></a>&nbsp;<a href="https://github.com/AxelNoun/discoursekit"><img src="assets/card-discoursekit.svg" width="49%" alt="discoursekit: linguistic measures for discourse research"></a></p>
<p align="center"><a href="https://github.com/AxelNoun/neurovisnn"><img src="assets/card-neurovisnn.svg" width="49%" alt="Neurovisnn: audited circuit animations for spiking neural networks, in a standard notation"></a>&nbsp;<a href="https://github.com/AxelNoun/selector-or-gain"><img src="assets/card-selector-or-gain.svg" width="49%" alt="selector-or-gain: two models of the role of the brainstem in conscious access, with predictions frozen before the data"></a></p>

<!-- projects:start -->
- [discoursekit](https://github.com/AxelNoun/discoursekit) — linguistic measures for discourse research; UAX #29 tokenizer that passes the official conformance test, MATTR, embedding-based coherence, permutation-test segmentation. 344 tests, `ruff` and `mypy` clean, doctests run as tests.
- [kinoscope](https://github.com/AxelNoun/kinoscope) — kinase–inhibitor affinity prediction under a leakage-free, four-regime evaluation protocol (random, cold-drug, cold-target, temporal) with an automated leakage audit in CI and Hypothesis property tests. No model trained yet; the README says so.
- [tpl-lab](https://github.com/AxelNoun/tpl-lab) — a pre-registered falsification test of a geometric conjecture on Allen Neuropixels recordings; decision rule frozen before the data; 12/12 refuted. Latest release: [v0.1.0](https://github.com/AxelNoun/tpl-lab/releases/tag/v0.1.0).
- [neurovis3d](https://github.com/AxelNoun/neurovis3d) — diagnostics for spiking neural networks (snnTorch): dead-neuron ratio, sparsity, temporal gradient signature. Work in progress; indicators not yet validated against analytical ground truth.
- [neurovisnn](https://github.com/AxelNoun/neurovisnn) — audited circuit animations for spiking neural networks: a network and its spikes in, a video, figures and the numbers behind them out, in the notation of Senk et al. (2022) and recounted against the data. Pre-alpha: the README lists what works and what does not.
- [selector-or-gain](https://github.com/AxelNoun/selector-or-gain) — two models of the role of the brainstem in conscious access, a selector or a gain, tested on open data with predictions frozen before the data were opened. So far: two confirmatory tests are inconclusive and one is for the selector model, on values read from a published figure.
<!-- projects:end -->

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## Activity <sub>· live</sub>

<p align="center"><img src="assets/activity.svg" width="100%" alt="My GitHub contributions over the last 12 months, drawn as a spike raster. Refreshed daily."></p>

## Toolbox

<p>
  <img src="https://img.shields.io/badge/Python-242524?style=for-the-badge&logo=python&logoColor=CFCFCA" alt="Python">
  <img src="https://img.shields.io/badge/C++-242524?style=for-the-badge&logo=cplusplus&logoColor=CFCFCA" alt="C++">
  <img src="https://img.shields.io/badge/Cython-242524?style=for-the-badge" alt="Cython">
  <img src="https://img.shields.io/badge/PyTorch-242524?style=for-the-badge&logo=pytorch&logoColor=CFCFCA" alt="PyTorch">
  <img src="https://img.shields.io/badge/ExecuTorch-242524?style=for-the-badge&logo=pytorch&logoColor=CFCFCA" alt="ExecuTorch">
  <img src="https://img.shields.io/badge/MLX-242524?style=for-the-badge&logo=apple&logoColor=CFCFCA" alt="MLX">
  <img src="https://img.shields.io/badge/snnTorch-242524?style=for-the-badge" alt="snnTorch">
  <img src="https://img.shields.io/badge/Brian2-242524?style=for-the-badge" alt="Brian2">
  <img src="https://img.shields.io/badge/SpikingJelly-242524?style=for-the-badge" alt="SpikingJelly">
  <img src="https://img.shields.io/badge/NWB-242524?style=for-the-badge" alt="NWB">
  <img src="https://img.shields.io/badge/NumPy-242524?style=for-the-badge&logo=numpy&logoColor=CFCFCA" alt="NumPy">
  <img src="https://img.shields.io/badge/pandas-242524?style=for-the-badge&logo=pandas&logoColor=CFCFCA" alt="pandas">
  <img src="https://img.shields.io/badge/pytest-242524?style=for-the-badge&logo=pytest&logoColor=CFCFCA" alt="pytest">
  <img src="https://img.shields.io/badge/GitHub_Actions-242524?style=for-the-badge&logo=githubactions&logoColor=CFCFCA" alt="GitHub Actions">
</p>

| | |
|:--|:--|
| **Spiking & neuroscience** | snnTorch · SpikingJelly · Brian2 · Neo · NeuroConv / NWB · Allen Neuropixels · HSSM · pyhgf |
| **Inference & systems** | PyTorch · ExecuTorch (XNNPACK, Vulkan, MLX backends) · MLX · dynamic shapes · quantisation paths |
| **Health & bio data** | PyHealth · MEDS · PTB-XL · MIMIC-IV · RDKit · ESM-2 · PyTorch Geometric |
| **Engineering practice** | pytest & Hypothesis · mypy `--strict` · ruff · CI · packaging · pre-registration |

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## What I'm looking for

**Full-time roles** in neuromorphic and event-driven computing, neurotech and BCI, computational-neuroscience tooling, or ML inference. I'm also open to **contracts**: bugs that falsify results, scientific-stack migrations (pandas 3, NumPy 2, Python 3.14, Cython), correctness and evaluation reviews of ML and scientific code.

Based in France (CET). French native, English for written work. Long term, I want to bring computational models closer to clinical medicine.

The fastest way to reach me is [email](mailto:axel.cffrd.dnty@icloud.com). I'm glad to start with a written exchange or a short trial task on your codebase.

<p align="center"><picture><img src="assets/footer-dark.webp" width="100%" alt="Thanks for reading. Let’s build things that compute only when something happens."></picture></p>
