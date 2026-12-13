# TACITUS projects and research

[Organization home](https://github.com/TACITUS-me) · [System design](SYSTEM.md) · [Two worked examples](ADVANTAGE.md) · [Website](https://tacitus.me/)

## Maintained GitHub directory

The directory covers the projects TACITUS recommends for current work. The links in the last column open the latest checks for each repository. A successful software test covers the named workflow. It cannot establish political accuracy or the availability of a hosted service.

| Project | Responsibility | Verification |
| --- | --- | --- |
| [Policy examples](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) | Pin a tested compiler revision and reproduce two handoffs | [Starter](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS/actions/workflows/maintained-reference.yml) |
| [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) | Build evidence packets and preserve versions and source spans | [Reference checks](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/actions/workflows/policy-reference.yml) |
| [Workbench](https://github.com/sargonxg/tacitus-workbench) | Inspect drafts and source records locally | [Interface](https://github.com/sargonxg/tacitus-workbench/actions/workflows/interface.yml) · [Native import](https://github.com/sargonxg/tacitus-workbench/actions/workflows/native-acceptance.yml) |
| [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) | Compare discourse and inspect supporting passages | [Verification](https://github.com/sargonxg/DOXA-by-TACITUS/actions/workflows/ci.yml) |
| [Middle East research atlas](https://github.com/sargonxg/Syria-political-analysis) | Explore dated historical records and export a selection | [Research toolkit](https://github.com/sargonxg/Syria-political-analysis/actions/workflows/ci.yml) |
| [TCGC](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) | Evaluate how a model represents conflict statements in an experimental benchmark | [Corpus checks](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK/actions/workflows/ci.yml) |
| [Organization documentation](https://github.com/TACITUS-me/.github) | Maintain this directory, worked examples and community guidance | [Directory checks](../scripts/check_profile.py) |

Each project retains its own license, data rights and release history. The [directory file](repositories.json) lists the recommended repositories. GitHub visibility is checked separately and can include older projects during consolidation.

## Reproduction record · 13 December 2026

The [pinned starter check](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS/actions/runs/49113578027) ran the 57 reference tests, replayed the historical Syria briefing, compared the team handoff with the recorded export and reproduced the NIST source comparison.

The [Workbench interface check](https://github.com/sargonxg/tacitus-workbench/actions/runs/49113221848) and [native acceptance run](https://github.com/sargonxg/tacitus-workbench/actions/runs/49113221886) passed at [5d23ec8](https://github.com/sargonxg/tacitus-workbench/commit/5d23ec81ae800be5330dbceca5e41885b90e79e8). The latter ran 117 tests with no skips. Native builds now use the [bundled libraries](https://github.com/sargonxg/tacitus-workbench/blob/main/docs/CORE_INTEGRATION.md), eliminating a separate checkout. The policy reader flags unmatched time intervals without editing the source or export.

## Hugging Face — models, datasets and demos

[Organization: tacitusme](https://huggingface.co/tacitusme) · [Founder research: Giuliocc](https://huggingface.co/Giuliocc)

The links below group datasets, models and demonstrations by use. Check the individual cards for provenance, evaluation limits and reuse rights.

### Organization research: diplomatic reasoning

- [Diplomatic reasoning](https://huggingface.co/datasets/tacitusme/diplomatic-reasoning)
- [UN General Debate diplomatic reasoning](https://huggingface.co/datasets/tacitusme/ungdc-diplomatic-reasoning)
- [Diplomatic contrast diagnostics](https://huggingface.co/datasets/tacitusme/diplomatic-contrast-diagnostics)
- [Security Council vote diagnostics](https://huggingface.co/datasets/tacitusme/security-council-vote-diagnostics)
- [TACITUS organization card](https://huggingface.co/spaces/tacitusme/README)

### DOXA — discourse and framing

**Datasets:** [doxa-pilot](https://huggingface.co/datasets/Giuliocc/doxa-pilot) · [doxa-conflict-context](https://huggingface.co/datasets/Giuliocc/doxa-conflict-context) · [doxa-methods](https://huggingface.co/datasets/Giuliocc/doxa-methods) · [doxa-bias-bench](https://huggingface.co/datasets/Giuliocc/doxa-bias-bench) · [doxa-evidence-benchmark](https://huggingface.co/datasets/Giuliocc/doxa-evidence-benchmark) · [doxa-research-atlas](https://huggingface.co/datasets/Giuliocc/doxa-research-atlas) · [doxa-wording-benchmark](https://huggingface.co/datasets/Giuliocc/doxa-wording-benchmark) · [doxa-context-bias](https://huggingface.co/datasets/Giuliocc/doxa-context-bias) · [doxa-matched-coverage](https://huggingface.co/datasets/Giuliocc/doxa-matched-coverage) · [doxa-study-evidence](https://huggingface.co/datasets/Giuliocc/doxa-study-evidence)

**Models:** [doxa-linear](https://huggingface.co/Giuliocc/doxa-linear) · [doxa-evidence-model](https://huggingface.co/Giuliocc/doxa-evidence-model) · [doxa-evidence-verifier](https://huggingface.co/Giuliocc/doxa-evidence-verifier) · [doxa-wording-encoder](https://huggingface.co/Giuliocc/doxa-wording-encoder)

**Spaces:** [doxa-lab](https://huggingface.co/spaces/Giuliocc/doxa-lab) · [doxa-scorecard](https://huggingface.co/spaces/Giuliocc/doxa-scorecard)

### Wind Tunnel — population and response research

**Datasets:** [windtunnel-response-data](https://huggingface.co/datasets/Giuliocc/windtunnel-response-data) · [civisphere-population](https://huggingface.co/datasets/Giuliocc/civisphere-population) · [windtunnel-ces-cross-wave](https://huggingface.co/datasets/Giuliocc/windtunnel-ces-cross-wave)

**Models:** [windtunnel-response-baseline](https://huggingface.co/Giuliocc/windtunnel-response-baseline) · [windtunnel-response-encoder](https://huggingface.co/Giuliocc/windtunnel-response-encoder) · [windtunnel-response-cross-wave](https://huggingface.co/Giuliocc/windtunnel-response-cross-wave)

**Spaces:** [windtunnel-lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab)

### TACITUS — source and evidence research

**Datasets:** [tacitus-evidence-data](https://huggingface.co/datasets/Giuliocc/tacitus-evidence-data) · [tacitus-actors-data](https://huggingface.co/datasets/Giuliocc/tacitus-actors-data) · [tacitus-events-data](https://huggingface.co/datasets/Giuliocc/tacitus-events-data) · [tacitus-civic-benchmark](https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark) · [tacitus-experiment-runs](https://huggingface.co/datasets/Giuliocc/tacitus-experiment-runs) · [tacitus-evidence-suite](https://huggingface.co/datasets/Giuliocc/tacitus-evidence-suite)

**Models:** [tacitus-actors-base](https://huggingface.co/Giuliocc/tacitus-actors-base) · [tacitus-evidence-base](https://huggingface.co/Giuliocc/tacitus-evidence-base) · [tacitus-events-base](https://huggingface.co/Giuliocc/tacitus-events-base)

**Spaces:** [TACITUS_Share](https://huggingface.co/spaces/Giuliocc/TACITUS_Share) · [tacitus-source-lab](https://huggingface.co/spaces/Giuliocc/tacitus-source-lab)

## Curated research collections

- [TACITUS system map](https://huggingface.co/collections/Giuliocc/tacitus-system-map-6b136ed560e2f62b33bc4c7c)
- [TACITUS Source Toolkit](https://huggingface.co/collections/Giuliocc/tacitus-source-toolkit-6b0b0d1caaaa15fadc889d78)
- [DOXA political bias measurement](https://huggingface.co/collections/Giuliocc/doxa-political-bias-measurement-6b09debfc9f8ad32195dfa43)
- [DOXA discourse and AI evaluation](https://huggingface.co/collections/Giuliocc/doxa-political-discourse-and-ai-evaluation-6b09ba1615d7e021c1cf7433)
- [Wind Tunnel population responses and human validation](https://huggingface.co/collections/Giuliocc/wind-tunnel-population-responses-and-human-validation-6b09e8b46000e7910fd4cb4e)

## Hosted product entry points

- [TACITUS App](https://app.tacitus.me/): authenticated pilot; hosted generation paused according to project documentation.
- [Wind Tunnel](https://windtunnel.tacitus.me/): audience-research product; simulated estimates require human validation.
- [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS): local installation and public research Spaces.

## Maintenance rules

Keep at most seven public TACITUS repositories across both accounts, including this profile. A public archive still counts. Check consumers and preserve source notices before retiring a dependency. Run the [directory checks](../README.md) after changing a project link.

[Report a broken link or documentation issue](https://github.com/TACITUS-me/.github/issues) · [Security policy](../SECURITY.md)
