# LLM judge prompt template

Replace the parts in [brackets]. Use temperature 0 and, if you can, a different model family from the one you are judging.

```text
You are checking one answer from [assistant name].

Criterion: [one specific, observable criterion]
Pass means: [definition]
Fail means: [definition]
Do not reward length or style.

Question: [question]
Source text: [retrieved passages]
Expert reference: [reference answer, if you have one]
Answer to check: [answer]

First give your reason and quote the exact words that support it.
Then give the verdict. Return JSON only:
{"criterion": "...", "reason": "...", "verdict": "pass" or "fail"}
```

Before you trust it, have two people label the same sample. Compare judge-to-person agreement with person-to-person agreement for **each** criterion. `calculators/interview_math.py` has a `cohens_kappa` function.
