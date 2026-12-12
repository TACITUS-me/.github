# TACITUS system architecture

[Organization home](https://github.com/TACITUS-me) · [Ecosystem directory](ECOSYSTEM.md)

## The problem

Policy teams repeatedly reconstruct the same context: what happened, which actor said what, what a document actually supports, which assumptions are contested, and why a previous decision was made. A conversational AI system alone does not preserve that institutional knowledge in a reliable, reviewable form.

TACITUS is building reusable knowledge infrastructure for such teams, starting with diplomacy and political analysis. The intended customer outcome is less repeated source reconstruction, better handoffs and a clearer basis for review — benefits to be measured, not assumed.

## Architecture and boundaries

| Layer | Responsibility | Public implementation or evidence | Maturity |
| --- | --- | --- | --- |
| Source grounding | Identify source editions, exact passages, timestamps and locators; preserve source terms | [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open), [Source Lab](https://huggingface.co/spaces/Giuliocc/tacitus-source-lab) | Offline reference and research demo |
| Knowledge structure | Typed entities, claims, evidence relationships and explicit interpretations | [Pipeline ontology](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/docs/ontology.md) | Reference implementation |
| Context compilation | Select evidence and task instructions within a bounded context; export reusable capsules | [Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open), [DIALECTICA](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3) | Reference compiler; Rust research engine |
| Team workspace | Save context versions and artefacts, select material and review a handoff | [TACITUS App](https://app.tacitus.me/), [App import contract](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/docs/app-import.md) | Authenticated pilot; hosted generation paused |
| Analysis and review | Compare framing; inspect a draft and source evidence; preserve qualifications | [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS), [Workbench](https://github.com/sargonxg/tacitus-workbench) | Local tools; hosted acceptance separate |
| Audience research | Compare modeled responses and evaluate with observed survey evidence | [Wind Tunnel](https://windtunnel.tacitus.me/), [Polling Lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab) | Research; not representative polling |
| Evaluation | Evaluate source attribution, reasoning, framing, temporal consistency and response estimates | [TCGC](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK), [HF research](https://huggingface.co/tacitusme) | Research artifacts and diagnostics |

This is a conceptual map. The existence of a component does not prove a live integration between components.

## A concrete policy workflow

1. Collect authorized source editions and record exact passages.
2. Create typed evidence records and distinguish source statements from interpretations.
3. Choose the question, constraints and output format.
4. Compile a bounded packet of passages, relationships, instructions and review questions.
5. Draft or analyze using an explicit model/provider configuration or an offline workflow.
6. Inspect the draft against evidence; flag missing qualifications and unsupported conclusions.
7. Preserve accepted decisions, open questions and a context receipt for reuse.

[Run the golden path](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/docs/GOLDEN_PATH.md). The historical Syria exercise demonstrates the workflow; it is not a current situation assessment.

## Product direction

- **TACITUS App:** the general team knowledge and context workspace, with repeatable analytical workflows and reviewable outputs.
- **DOXA:** a focused instrument for comparison of political discourse and framing, not an automatic arbiter of neutrality or truth.
- **Wind Tunnel:** an instrument for hypothesis generation, scenario comparison and survey design, not a replacement for representative human surveys.
- **Research engines:** DIALECTICA, AGON and KAIROS investigate complementary questions in context compilation, conflict representation and temporal analysis. Their independent maturation and contracts must precede production integration.

Potential commercial offerings include bounded team pilots, institutional knowledge handoff, source-linked analytical review, and research collaboration. Availability, pricing and acceptance are separate from this roadmap.

## What good looks like

For each workflow, measure citation coverage and accuracy, retained qualifications, unsupported claims, reviewer agreement, user completion time, cost per accepted output and portability of the context packet. Compare with a plain model baseline on the same held-out tasks. Publish failures and limitations alongside positive results.

Do not infer that graph-based context necessarily improves quality or reduces total costs. Do not infer that synthetic audience results predict actual public opinion. Human review, data rights and access control are design requirements.

## Engineering and research ownership

The [GitHub organization](https://github.com/TACITUS-me) is the public orientation point; maintained repositories may remain under [the founder's account](https://github.com/sargonxg). Hugging Face hosts public research under [tacitusme](https://huggingface.co/tacitusme) and [Giuliocc](https://huggingface.co/Giuliocc). Each project retains its own canonical repository, license, release history and security boundaries.

[Reviewer checklist](https://github.com/sargonxg/sargonxg/blob/main/docs/INSPECTABLE_ADVANTAGE.md) · [Contributing](../CONTRIBUTING.md) · [Security](../SECURITY.md)
