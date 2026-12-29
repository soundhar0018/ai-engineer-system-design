# Lab 18: Design Enterprise Document Q&A

*Goes with Lecture 75. Pause the video at "Your turn", work here, then compare.*

**Timed mock, 45 minutes.** "Design document Q&A for a global pharmaceutical company." The twist is regulated content: answers about safety must be traceable, and regions have strict data rules.

## Facts

| Question | Answer |
|---|---|
| Users | 30,000 employees |
| Documents | 4M: procedures, studies, quality records, filings |
| Versions | Only the current approved version may be used |
| Regions | EU data stays in the EU, US data in the US |
| Audit | Every answer must be auditable |

## Your turn

1. **Clarify and estimate (10 min).** Assume 8,000 tokens a document and 600-token chunks; 15% of employees ask 2 questions a day.
2. **Design (10 min).** How do you make sure old versions are never used? What does the audit record hold?
3. **Deep dive (15 min).** An operator asks: "What are the steps to clean the filling line?" How do you answer safely?
4. **Evaluate and risks (10 min).** Which metric must be 100%?

## Check yourself

- [ ] Document versions handled explicitly
- [ ] Audit trail designed
- [ ] Regions fully separate, including logs
- [ ] A stricter mode for procedures

## Model answer

Watch the rest of Lecture 75, or open the worksheet PDF in that lecture's **Resources** on Udemy.
