# TACITUS

**AI infrastructure for policy, diplomacy and evidence-intensive knowledge work.**

We are building a context layer for human judgment: software that turns documents, institutional knowledge and analytical decisions into reusable, inspectable context for people and AI agents.

A policy team should be able to ask a difficult question, identify the relevant evidence, preserve uncertainty and competing interpretations, and hand the work to another analyst without losing the reasoning behind it. TACITUS is designed around that problem.

[Website](https://tacitus.me/) · [TACITUS App](https://app.tacitus.me/) · [Research](https://tacitus.me/research/) · [Hugging Face research organization](https://huggingface.co/tacitusme) · [Contact](mailto:hello@tacitus.me)

## Explore the products

| TACITUS App | DOXA | Wind Tunnel |
| :--- | :--- | :--- |
| <img src="assets/tacitus-guide.v1.webp" width="59" height="88" alt="TACITUS notebook-carrying guide"> | <img src="assets/doxa-analyst.v1.webp" width="85" height="88" alt="DOXA pixel owl reading two passages"> | <img src="assets/wind-tunnel-kite.v1.webp" width="85" height="88" alt="Wind Tunnel teal pixel bird"> |
| **Institutional knowledge, ready to reuse.** Organize source passages, decisions, working rules and examples into context capsules and artefacts for the next task. | **Political discourse, made inspectable.** Compare framing, wording and evidence across documents and speech, with findings linked to source passages. | **Audience research, before fieldwork.** Compare alternative proposals or messages using modeled responses, then test hypotheses against human survey evidence. |
| [Open the App](https://app.tacitus.me/) · [Product guide](https://tacitus.me/product/) | [Source code](https://github.com/sargonxg/DOXA-by-TACITUS) · [Try DOXA Lab](https://huggingface.co/spaces/Giuliocc/doxa-lab) | [Wind Tunnel](https://windtunnel.tacitus.me/) · [Polling Lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab) |
| Authenticated pilot; hosted generation paused. | Runnable local tool and research demos. | Research product; simulated responses are not representative polling. |

## One system, from evidence to judgment

```mermaid
flowchart TD
    A["Sources: documents, transcripts, institutional records"] --> B["Knowledge Pipeline: passages, provenance, typed relationships"]
    B --> C["Context capsules and reusable artefacts"]
    C --> D["Task-specific selection and AI-assisted work"]
    D --> E["Review: citations, omissions, uncertainty, human decisions"]
    E --> C
    B --> F["DOXA: discourse and framing"]
    B --> G["Wind Tunnel: audience research"]
    H["Research engines and evaluation datasets"] -.-> B
    H -.-> D
```

This diagram describes the intended system architecture, not a claim that every service is integrated or production-ready. The public reference pipeline demonstrates a bounded source-to-context workflow today.

- **Knowledge Pipeline:** turn exact source passages and reviewed interpretations into an explicit graph and a task-specific context packet.
- **Context capsules and artefacts:** carry selected evidence, instructions, assumptions and output examples into repeatable work.
- **Workbench:** inspect a draft against its sources, check omitted qualifications and retain a record of what was selected.
- **Research engines:** investigate conflict structure, temporal reasoning and portable context compilation.
- **Evaluation:** compare model outputs with reference evidence, human judgments and held-out tasks; report limitations rather than treating model scores as truth.

[Architecture and product boundaries](https://github.com/TACITUS-me/.github/blob/main/docs/SYSTEM.md) · [Complete software and research directory](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md)

## Start with a real task

| If you want to… | Start here |
| :--- | :--- |
| Build an evidence-linked policy brief | [Knowledge Pipeline golden path](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/docs/GOLDEN_PATH.md) |
| Compare two accounts of a political event | [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) · [Scorecard demo](https://huggingface.co/spaces/Giuliocc/doxa-scorecard) |
| Inspect a draft beside its original sources | [Workbench policy workflow](https://github.com/sargonxg/tacitus-workbench/blob/main/apps/workbench/docs/policy-workflow.md) |
| Rehearse an audience-research question | [Wind Tunnel quick simulation](https://windtunnel.tacitus.me/quick-simulation) · [Methodology](https://tacitus.me/research/wind-tunnel/paper/) |
| Explore historical conflict data | [Middle East political analysis](https://github.com/sargonxg/Syria-political-analysis) |
| Evaluate diplomatic reasoning | [Hugging Face datasets](https://huggingface.co/tacitusme) · [TCGC benchmark](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) |

### Run the reference implementation locally

Python 3.11+; the offline tests need no model account.

```sh
git clone --recurse-submodules https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS.git
cd Open_Starting_Kpipeline_TACITUS/maintained-pipeline/reference-pipeline
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m tacitus_pipeline build \
  --input examples/team-handoff/collection.json \
  --ontology ontology/team-knowledge.json \
  --layer layers/team-handoff.json \
  --question "What context should travel with a team handoff?" \
  --app-export --output build/team-handoff
```

[Full starter guide](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) · [App import contract](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/docs/app-import.md)

![Actual policy draft and retained source evidence in Workbench](https://raw.githubusercontent.com/sargonxg/TACITUS-Knowledge-Pipeline-open/main/assets/showcase/policy-workflow-desktop.png)

*Historical policy exercise, not a current assessment. Exact citations are necessary but do not establish the truth of an interpretation.*

## Software and research

GitHub is our software and reproducibility layer. Hugging Face is our model, dataset, benchmark and demonstration layer. Active public code is distributed between this organization and the founder's account, [@sargonxg](https://github.com/sargonxg); research artifacts are distributed between [tacitusme](https://huggingface.co/tacitusme) and [Giuliocc](https://huggingface.co/Giuliocc).

| Family | Software | Research |
| :--- | :--- | :--- |
| Evidence and context | [Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) · [Workbench](https://github.com/sargonxg/tacitus-workbench) | [Source Toolkit](https://huggingface.co/collections/Giuliocc/tacitus-source-toolkit-6b0b0d1caaaa15fadc889d78) · [Source Lab](https://huggingface.co/spaces/Giuliocc/tacitus-source-lab) |
| Discourse analysis | [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) | [Political bias measurement](https://huggingface.co/collections/Giuliocc/doxa-political-bias-measurement-6b09debfc9f8ad32195dfa43) · [Discourse and AI evaluation](https://huggingface.co/collections/Giuliocc/doxa-political-discourse-and-ai-evaluation-6b09ba1615d7e021c1cf7433) |
| Audience research | [Wind Tunnel](https://windtunnel.tacitus.me/) | [Population responses and human validation](https://huggingface.co/collections/Giuliocc/wind-tunnel-population-responses-and-human-validation-6b09e8b46000e7910fd4cb4e) |
| Conflict and reasoning | [DIALECTICA](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3) · [AGON](https://github.com/sargonxg/AGON) · [KAIROS](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS) | [Diplomatic reasoning](https://huggingface.co/datasets/tacitusme/diplomatic-reasoning) · [Contrast diagnostics](https://huggingface.co/datasets/tacitusme/diplomatic-contrast-diagnostics) |
| Evaluation | [TCGC](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) | [Evidence Suite](https://huggingface.co/datasets/Giuliocc/tacitus-evidence-suite) · [Experiment receipts](https://huggingface.co/datasets/Giuliocc/tacitus-experiment-runs) |

[Full ecosystem directory: repositories, datasets, models and Spaces](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md) · [Hugging Face system map](https://huggingface.co/collections/Giuliocc/tacitus-system-map-6b136ed560e2f62b33bc4c7c)

## Engineering principles

**Traceability before fluency.** Distinguish a source statement, an authored interpretation and a model proposal. Preserve editions, locators and uncertainty.

**Context before generation.** Select relevant evidence and working knowledge deliberately rather than indiscriminately expanding prompts.

**Human review before acceptance.** Neither a model classification nor a citation match proves political truth; synthetic responses do not replace human research.

**Evidence before product claims.** Local execution, recorded tests, research prototypes and hosted production acceptance are different milestones. General answer-quality and token-efficiency gains remain to be established.

[Engineering reviewer checklist](https://github.com/sargonxg/sargonxg/blob/main/docs/INSPECTABLE_ADVANTAGE.md) · [Public project map](https://github.com/sargonxg/sargonxg/blob/main/docs/PUBLIC_PROJECT_MAP.md)

## Work with us

We are developing practical tools for policy teams, research institutions, diplomacy and other knowledge-intensive organizations. For a pilot or collaboration, start with one bounded workflow: source collection, context handoff, evidence review or analytical comparison.

Founded by [Giulio Catanzariti](https://github.com/sargonxg), TACITUS brings together experience in multilateral diplomacy and research on evidence-grounded AI.

[Discuss a pilot](https://tacitus.me/consulting/) · [hello@tacitus.me](mailto:hello@tacitus.me)

[Contributing](https://github.com/TACITUS-me/.github/blob/main/CONTRIBUTING.md) · [Security](https://github.com/TACITUS-me/.github/blob/main/SECURITY.md) · [Support](https://github.com/TACITUS-me/.github/blob/main/SUPPORT.md) · [Code of conduct](https://github.com/TACITUS-me/.github/blob/main/CODE_OF_CONDUCT.md)

Each repository and research artifact retains its own licensing and source terms. Archived predecessors are preserved for provenance, not recommended as current products.
