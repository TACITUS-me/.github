# How to evaluate TACITUS

[Organization home](https://github.com/TACITUS-me) · [Project checks](ECOSYSTEM.md) · [System design](SYSTEM.md)

Start with two tasks that let a second analyst check the result without an account.

## 1. Recover a missing qualification

[Replay the Syria briefing](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS). Open the [recorded draft](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/examples/syria-negotiation/agent-step-2/draft.md) at the third claim. The quotation includes both the governance target and the election timetable. The draft carries forward only the first.

In [Workbench](https://github.com/sargonxg/tacitus-workbench/blob/main/apps/workbench/docs/policy-workflow.md), select the item marked **Check the timetable**. Workbench looks for English intervals beginning with “within” and highlights wording absent from the cited draft item. Equivalent paraphrases may trigger a prompt. The same duration can also refer to two different events. Read the passage before making a change.

A possible revision for discussion is below.

> In paragraph 4, the Council supported a Syrian-led process with a six-month target for establishing credible, inclusive and non-sectarian governance and setting a schedule and process for drafting a new constitution. It also supported free and fair elections under that constitution within 18 months, under UN supervision, with all Syrians, including the diaspora, eligible to participate.

Check this wording against the [original text](https://documents.un.org/doc/undoc/gen/n15/443/34/pdf/n1544334.pdf). The paragraph records what the Council supported in 2015. An assessment of implementation would require other sources. The proposed revision leaves the original recording intact.

## 2. Find a reference that moved

The [NIST comparison](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/tree/main/reference-pipeline/examples/citation-guidance) traces one instruction across two editions. The wording survives, but the reference changes from MS-2.5-008 to MS-2.5-003. Reusing the final identifier in the earlier draft points to a different action.

From the starter's `maintained-pipeline/reference-pipeline` directory, run the following commands.

```sh
PYTHONPATH=src python3 examples/citation-guidance/compile.py --output build/citation-guidance
cmp examples/citation-guidance/proof.json build/citation-guidance/proof.json
diff -r examples/citation-guidance/compiled build/citation-guidance/compiled
```

## Judge the usefulness of the handoff

Ask a second reader to locate the governing passage, name the omitted condition, recover the exact edition and explain which inferences remain open. Record elapsed time and disagreements. Repeat with the usual drafting method on a different, comparable file. The two exercises establish reproducibility on known examples. A claim of better accuracy or faster review needs independent cases and readers.
