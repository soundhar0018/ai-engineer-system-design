# Lab 5: Fix a RAG Bot That Hallucinates

*Goes with Lecture 30. Pause the video at "Your turn", work here, then compare.*

A customer writes: "Your bot said the X200 laptop has a 3-year warranty. It's 2. Fix this now." You have the logs. Find every failure and fix them in the right order.

## Facts

**Question:** What is the warranty on the X200 laptop?

**Answer given:** "The X200 has a three-year warranty [1]."

| Rank | Retrieved chunk | What is in it |
|---|---|---|
| 1 | Premium Care plan | 3 years, but it is a paid add-on |
| 2 | Laptop FAQ | General information |
| 3 | Warranty policy | The real policy, cut off: "The standard warranty lasts..." |

- The prompt does not require grounding, exact citations or "I don't know"
- Nothing checks the answer before it is sent
- Documents have no product or document-type tags

## Your turn

1. List every failure and name its stage: ranking, packing, prompt, verification, ingestion.
2. Write one fix for each stage.
3. Which tests prove the fix worked?
4. What do you tell the customer?
5. The interviewer says: "You have one day. What ships first?"

## Check yourself

- [ ] I found more than one cause
- [ ] I matched each fix to a stage
- [ ] I showed before and after numbers
- [ ] I had a one-day plan and a full plan

## Model answer

Watch the rest of Lecture 30, or open the worksheet PDF in that lecture's **Resources** on Udemy.
