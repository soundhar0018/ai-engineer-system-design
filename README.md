# AI Engineer System Design: practice labs

Companion files for the Udemy course [AI Engineer System Design Interview: RAG, Agents & LLMs](https://www.udemy.com/course/ai-engineer-system-design-interview-rag-agents-llms/).

20 lab worksheets, two cheat sheets, blank templates and a small calculator for interview math. NovaMind AI and its customers are fictional, and every price is an example.

## Start here

1. Open the lab for the lecture you are watching.
2. Pause at "Your turn" and answer on paper or in your own copy.
3. Say your answer aloud in one minute.
4. Compare it with the video. The model answers are in the PDF under **Resources** on each lab lecture.

## Labs

| Lab | Topic | Lecture |
|---|---|---|
| 1 | [Estimate Cost and Latency](labs/lab-01-estimate-cost-and-latency.md) | 10 |
| 2 | [Design a Prompt Test Suite](labs/lab-02-design-a-prompt-test-suite.md) | 16 |
| 3 | [Choose an Embedding Model](labs/lab-03-choose-an-embedding-model.md) | 22 |
| 4 | [Tune an ANN Index](labs/lab-04-tune-an-ann-index.md) | 23 |
| 5 | [Fix a RAG Bot That Hallucinates](labs/lab-05-fix-a-rag-bot-that-hallucinates.md) | 30 |
| 6 | [Plan Ingestion for 10 Million Documents](labs/lab-06-plan-ingestion-for-10-million-documents.md) | 31 |
| 7 | [Build an LLM Judge Rubric](labs/lab-07-build-an-llm-judge-rubric.md) | 37 |
| 8 | [Design an Online Experiment](labs/lab-08-design-an-online-experiment.md) | 38 |
| 9 | [Design Tools for a Travel Agent](labs/lab-09-design-tools-for-a-travel-agent.md) | 45 |
| 10 | [Debug an Agent Stuck in a Loop](labs/lab-10-debug-an-agent-stuck-in-a-loop.md) | 46 |
| 11 | [Plan GPU Capacity](labs/lab-11-plan-gpu-capacity.md) | 52 |
| 12 | [Cut the LLM Bill by 50%](labs/lab-12-cut-the-llm-bill-by-50.md) | 53 |
| 13 | [Red-Team Your Assistant](labs/lab-13-red-team-your-assistant.md) | 59 |
| 14 | [Design a PII Policy](labs/lab-14-design-a-pii-policy.md) | 60 |
| 15 | [Build a Fine-Tuning Dataset](labs/lab-15-build-a-fine-tuning-dataset.md) | 66 |
| 16 | [Decide RAG or Fine-Tuning](labs/lab-16-decide-rag-or-fine-tuning.md) | 67 |
| 17 | [Design a Support Assistant](labs/lab-17-design-a-support-assistant.md) | 74 |
| 18 | [Design Enterprise Document Q&A](labs/lab-18-design-enterprise-document-q-a.md) | 75 |
| 19 | [Design a Coding Assistant](labs/lab-19-design-a-coding-assistant.md) | 76 |
| 20 | [Run Your Own Mock Loop](labs/lab-20-run-your-own-mock-loop.md) | 82 |

## Cheat sheets

- [The 6-step design framework](cheatsheets/six-step-framework.md)
- [Estimation formulas](cheatsheets/estimation.md)

## Templates

| File | Use it for |
|---|---|
| [design-doc.md](templates/design-doc.md) | Any 45-minute design round |
| [mock-scorecard.md](templates/mock-scorecard.md) | Lab 20 and mock interviews |
| [golden-set.csv](templates/golden-set.csv) | Labs 2 and 5 |
| [judge-prompt.md](templates/judge-prompt.md) | Lab 7 |
| [tool-definition.json](templates/tool-definition.json) | Lab 9 |
| [red-team-tests.csv](templates/red-team-tests.csv) | Lab 13 |

## Calculator

Python 3.9 or later, nothing to install:

```bash
python calculators/interview_math.py
```

It covers LLM cost, latency, vector storage, embedding time, KV cache, GPU count, sample size and Cohen's kappa. Do the math by hand first, then check it here. To run the tests: `pip install pytest`, then `pytest`.

## Get a copy

```bash
git clone https://github.com/soundhar0018/ai-engineer-system-design.git
```

Or choose **Code → Download ZIP** on GitHub.

Questions? Ask in the course Q&A on Udemy and include the lab number.
