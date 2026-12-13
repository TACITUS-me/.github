# TACITUS

**Software for policy teams that need to show what a source says, what they concluded and what remains open.**

[Website](https://tacitus.me/) · [Open the App](https://app.tacitus.me/) · [Research on Hugging Face](https://huggingface.co/tacitusme) · [Discuss a pilot](mailto:hello@tacitus.me)

## What did the brief leave out?

A draft cites paragraph 4 of Security Council resolution 2254 correctly. It gives the six-month target for governance and mentions the process for drafting a constitution. **The same paragraph also sets out an 18-month timetable for elections under the new constitution.** That part disappears from the draft.

[Read the draft beside the source](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/examples/syria-negotiation/agent-step-2/draft.md) · [Read the resolution](https://documents.un.org/doc/undoc/gen/n15/443/34/pdf/n1544334.pdf) · [Inspect the example in Workbench](https://github.com/sargonxg/tacitus-workbench/blob/main/apps/workbench/docs/policy-workflow.md)

In Workbench, load the recorded Syria briefing and select the third item. The **Check the timetable** cue highlights the words “within 18 months” in the source. A reviewer can then decide whether the omission changes the brief. The resolution records what the Council supported in 2015. It does not establish what happened next.

<details>
<summary><strong>Reproduce the briefing locally with Python 3.11+, Git and Bash</strong></summary>

```sh
git clone --recurse-submodules https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS.git
cd Open_Starting_Kpipeline_TACITUS/maintained-pipeline/reference-pipeline
bash scripts/golden_path_syria.sh
```

Open `build/syria-agent/step-2/draft.md` and compare the third item with its quotation. The script rebuilds the evidence packet and replays two saved responses without contacting a model provider. It checks that the result matches the recorded file byte for byte.

</details>

## Work with TACITUS

| | What you can do |
| --- | --- |
| <img src="assets/tacitus-guide.v1.webp" width="48" alt="TACITUS guide"> | **[TACITUS App](https://app.tacitus.me/)** · Give a colleague the sources, instructions and worked example behind a piece of work. The team workspace is an authenticated pilot. [See the handoff format](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/docs/app-import.md). |
| <img src="assets/doxa-analyst.v1.webp" width="66" alt="DOXA owl"> | **[DOXA](https://github.com/sargonxg/DOXA-by-TACITUS)** · Compare how two speakers describe the same event. Follow each proposed reading back to the words that prompted it. [Try DOXA Lab](https://huggingface.co/spaces/Giuliocc/doxa-lab). |
| <img src="assets/wind-tunnel-kite.v1.webp" width="66" alt="Wind Tunnel kite"> | **[Wind Tunnel](https://windtunnel.tacitus.me/)** · Rehearse alternative survey questions before fieldwork. Simulated responses suggest hypotheses to test with people. [Explore the polling lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab). |

## Public projects

| Start with a task | Repository |
| --- | --- |
| Reproduce a briefing or a team handoff | [Policy examples](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) |
| Trace evidence through successive document editions | [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) |
| Inspect a draft, its citations and the passages it draws on | [Workbench](https://github.com/sargonxg/tacitus-workbench) |
| Compare language and framing across documents | [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) |
| Examine historical conflict observations and their provenance | [Middle East research atlas](https://github.com/sargonxg/Syria-political-analysis) |
| Test how models represent actors, claims and commitments | [Conflict grammar benchmark](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) |
| Find the project directory, contribution guide and support contacts | [Organization documentation](https://github.com/TACITUS-me/.github) |

[Project checks and research directory](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md) · [System design](https://github.com/TACITUS-me/.github/blob/main/docs/SYSTEM.md) · [Evaluation guide](https://github.com/TACITUS-me/.github/blob/main/docs/ADVANTAGE.md)

[Reproduce both handoffs and the NIST comparison](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS/actions/runs/49113578027) · [Workbench acceptance results](https://github.com/sargonxg/tacitus-workbench/actions/runs/49113221886)

## Research and collaboration

Our [diplomatic reasoning datasets](https://huggingface.co/tacitusme) and [models, evaluation data and demos](https://huggingface.co/Giuliocc) have individual source notes and terms. Start with the [contrast diagnostics](https://huggingface.co/datasets/tacitusme/diplomatic-contrast-diagnostics) to examine how a small wording change affects a proposed interpretation.

TACITUS was founded by [Giulio Catanzariti](https://github.com/sargonxg). For a pilot, [tell us about a recurring briefing or handoff](mailto:hello@tacitus.me) and the detail your reviewers most often have to recover.

[Contribute](https://github.com/TACITUS-me/.github/blob/main/CONTRIBUTING.md) · [Security](https://github.com/TACITUS-me/.github/blob/main/SECURITY.md) · [Support](https://github.com/TACITUS-me/.github/blob/main/SUPPORT.md) · [Code of conduct](https://github.com/TACITUS-me/.github/blob/main/CODE_OF_CONDUCT.md)
