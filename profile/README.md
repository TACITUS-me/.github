# TACITUS

Reusable context for teams working with knowledge.

TACITUS helps a team capture its sources, working rules and the decisions behind an analysis. Build capsules of context and attach artefacts—templates, examples and earlier work—to guide AI generation for policy and political work. Hand the same context to another person or agent, including the team's recorded rationale and open questions.

[Company website](https://tacitus.me/) · [Explore the App](https://app.tacitus.me/) · [Technology](https://tacitus.me/structures/) · [Research and evaluation](https://tacitus.me/research/)

## Three products, one research family

| TACITUS App | Wind Tunnel | DOXA |
| :--- | :--- | :--- |
| <img src="assets/tacitus-guide.v1.webp" width="59" height="88" alt="TACITUS’s original notebook-carrying guide"> | <img src="assets/wind-tunnel-kite.v1.webp" width="85" height="88" alt="Kite, Wind Tunnel’s teal pixel bird"> | <img src="assets/doxa-analyst.v1.webp" width="85" height="88" alt="DOXA’s pixel owl reading two passages"> |
| Reuse team context in AI-assisted writing and hand work to people or agents. | Explore modeled audience responses and plan research with people. | Compare political framing and evidence in documents and speech. |
| [Open App](https://app.tacitus.me/) · [How it works](https://tacitus.me/product/) | [Open Wind Tunnel](https://windtunnel.tacitus.me/) · [Methodology working paper](https://tacitus.me/research/wind-tunnel/paper/) | [Code and local installation](https://github.com/sargonxg/DOXA-by-TACITUS) |

Each companion identifies its product. Findings, model limitations and human review remain explicit in the working tools.

## What TACITUS-me is

[Organization advantage](https://github.com/TACITUS-me/.github/blob/main/docs/ADVANTAGE.md): orientation + starter, not a dump of every experiment.

## Reviewer checklist

Engineering teams auditing TACITUS should start with the founder's [inspectable advantage matrix](https://github.com/sargonxg/sargonxg/blob/main/docs/INSPECTABLE_ADVANTAGE.md): offline evidence graphs, local inspectors, framing scorecards, and research engines — with explicit non-claims.

## Start with working code

The [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) ([Syria→Workbench golden path](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/docs/GOLDEN_PATH.md)) builds source-linked graphs and bounded context from exact passages and authored interpretations. It includes a generic team-knowledge ontology, task layers, BM25 selection, bounded graph expansion and explicit App import.

A compact graph connects evidence, decisions and qualifications so a task can select a bounded context packet. Capsules and artefacts make the selected material reusable by people and agents. Evaluation must measure answer quality and token use together.

```sh
git clone https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open.git
cd TACITUS-Knowledge-Pipeline-open/reference-pipeline
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

[Build and import a complete handoff](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/docs/app-import.md) · [Organization starter with a pinned implementation](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS)

## Inspect the approach

- Source editions and exact quotations keep the evidence identifiable.
- Ontologies define record types and relationships. Task layers select relevant context and review questions.
- Capsules and artefacts carry working knowledge and output structure into another task.
- Authored interpretations and model proposals have explicit review states.
- Evaluation covers evidence retention, attribution, qualifications and the total cost of accepted work.

The App uses Google sign-in. Hosted generation is paused. The public compiler and its recorded-response tests run without a model account. Earlier model evaluation produced mixed results. Consistent answer-quality and efficiency gains remain to be measured.

## Where the code lives

Active code spans this organization and the founder's account ([@sargonxg](https://github.com/sargonxg)). This table is the maintained index; the full list with licenses is the [public project map](https://github.com/sargonxg/sargonxg/blob/main/docs/PUBLIC_PROJECT_MAP.md).

| Repository | What it is | Status |
| :--- | :--- | :--- |
| [TACITUS Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) | Source-linked graphs and bounded context from exact passages; offline policy workflows | Reference implementation, tested in CI, Apache-2.0 |
| [Open starter](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) | Early notebooks with a pinned copy of the maintained pipeline | Reference, Apache-2.0 |
| [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) | Compare framing and evidence of prejudice in documents and transcripts; runs locally | Runnable, releases available |
| [Workbench](https://github.com/sargonxg/tacitus-workbench) | Inspect claims, citations and omissions beside source passages | Local tool, hosted multiuser use unsupported |
| [Middle East political analysis](https://github.com/sargonxg/Syria-political-analysis) | Historical conflict atlas and source toolkit | Runnable research toolkit |
| [TCGC benchmark](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) | Conflict-grammar corpus and scorer | Alpha |
| [DIALECTICA](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3) | Rust capsule compiler and knowledge-engine development | Research, in development |
| [AGON](https://github.com/sargonxg/AGON) | Experimental Rust conflict and evidence engine | Research, in development |
| [KAIROS](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS) | Experimental Rust temporal analysis for policy and institutional text | Research, in development |

Archived historical predecessors remain under this organization for provenance ([A2 PRAXIS cloud prototype](https://github.com/TACITUS-me/A2_PRAXIS_CLOUD_TACITUS), [DIALECTICA A2](https://github.com/TACITUS-me/DIALECTICA_by_TACITUS_A2)) and are not active product surfaces.

Source material and third-party projects retain their own terms. Where a repository declares no license, its README states the terms.

[Security policy](https://github.com/TACITUS-me/.github/blob/main/SECURITY.md) · [Contributing](https://github.com/TACITUS-me/.github/blob/main/CONTRIBUTING.md) · [Support](https://github.com/TACITUS-me/.github/blob/main/SUPPORT.md) · [Code of conduct](https://github.com/TACITUS-me/.github/blob/main/CODE_OF_CONDUCT.md)

[Build a context system with TACITUS](https://tacitus.me/consulting/) · [Contact](mailto:hello@tacitus.me)
