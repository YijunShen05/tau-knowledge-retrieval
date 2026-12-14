# Building a Policy Wiki for Banking Agents

NYU Shanghai · Data Mining · Yijun Shen

[Final report](final/Final-Report.pdf) · [中文报告](final/Final-Report-zh.pdf) · [Results and trajectories for 97 tasks](FINAL_RESULTS.md) · [Reproduction guide](REPRODUCE.md)

A banking employee needs to compare policies, ask about customer needs and verify account conditions before acting. This project organizes the 698 articles in τ-Banking into a policy Wiki and a separate guide to banking operations. It tests whether the employee can complete the same task reliably across four conversations.

## Results

The principal experiment uses DeepSeek Flash as the employee and simulated customer. Each condition runs the same four seeds on 97 tasks. The [v1.0.1 evaluator](https://github.com/sierra-research/tau2-bench/releases/tag/v1.0.1) regrades the 1,552 conversations originally collected under v1.0.0.

| Policy access | Trials passed | pass¹ | Tasks passed four times | pass⁴ |
| --- | ---: | ---: | ---: | ---: |
| BM25 | 123 / 388 | 31.70% | 10 / 97 | 10.31% |
| Wiki only | 122 / 388 | 31.44% | 15 / 97 | 15.46% |
| BM25 + Wiki | **134 / 388** | **34.54%** | **21 / 97** | **21.65%** |
| Gold (designated articles) | 208 / 388 | 53.61% | 37 / 97 | 38.14% |

**Consistency improved most on tasks the employee could already solve sometimes.** On 14 of the 21 tasks the combined setup passed in every trial, BM25 passed one to three trials. The combined setup also solved five tasks at least once that neither method solved alone. Coverage remained a limitation. BM25 passed at least once on 55 tasks, compared with 48 for the combined setup.

Both Wiki conditions include tool guidance and a clarification instruction. The comparison with BM25 measures the combined intervention. Gold gives the employee the designated articles at the outset.

## Explore the project

| Material | What to inspect |
| --- | --- |
| [Policy Wiki](final/builds/dsh-wiki-readable-clean-full/workspace/wiki/index.md) · [Tool guide](final/builds/dsh-tool-wiki-internal/workspace/wiki/tool-index.md) | Compare product terms, inspect procedures and follow links to original articles. Open the HTML sources locally to jump to specific sections. |
| [Generation skill](final/builds/dsh-wiki-readable-clean-full/skills/bank-policy-wiki/SKILL.md) · [Tool guide skill](final/builds/dsh-tool-wiki-internal/skills/internal-tool-wiki/SKILL.md) | Rules for extraction, evidence tracking, navigation and verification. |
| [Policy build code](final/builds/dsh-wiki-readable-clean-full/workspace/work/) · [Audit](final/builds/dsh-wiki-readable-clean-full/workspace/audit/summary.md) | The frozen Wiki contains 120 pages and 473 knowledge units. The tool guide has 74 pages covering 51 tools. |
| [Experiment code](final/baseline/ds4x/) · [Trial scores](final/baseline/runs/regrade-v1.0.1/trials.csv) · [Lookup calls](evidence/final/lookup-calls.csv) | See the retrieval adapter, trial runners, paired scores and tool counts. |
| [Evidence audit](final/builds/dsh-decision-evidence-97/) · [Task taxonomy](final/builds/dsh-task-taxonomy-97/workspace/output/) | Supplementary model annotations. Official benchmark scores are computed independently. |
| [Case notes in Chinese](final/builds/presentation-analysis/032-101-and-14-regressions.md) · [Task 101 supplement](final/baseline/runs/flash-gpt52-combo-101-4x/scores.json) | Compare missed exceptions, customer preferences, ranking errors and regressions. The four extra conversations are separate from the main sample. |
| [English LaTeX](final/Final-Report.tex) · [中文 LaTeX](final/Final-Report-zh.tex) | Source for both seven-page reports. |

## Verify locally

From the repository root, run the following with Python 3.10 or later. The check uses the standard library and makes no network or model calls.

```sh
python3 final/verify_final.py
```

The public export contains the synthetic benchmark conversations, calls, tool responses and recorded judgments. It excludes private service logs, raw provider response objects, hidden reasoning and credentials. See [REPRODUCE.md](REPRODUCE.md) for independent evaluator replay.

## Earlier baseline

[Original proposal, experiments and instructions](BASELINE.md) · [Original results](RESULTS.md) · [Task 006 dialogue examples](examples/task006.md)

The earlier baseline used a GPT-5.2 customer and the original scoring rules. Its scores are separate from the final results above.

[Shi et al., τ-Knowledge](https://proceedings.mlr.press/v306/shi26ah.html) · [Official benchmark](https://github.com/sierra-research/tau2-bench) · [Upstream license](UPSTREAM-LICENSE) · [LLM-Wiki retriever](https://github.com/WeAgentAI/LLM-Wiki)
