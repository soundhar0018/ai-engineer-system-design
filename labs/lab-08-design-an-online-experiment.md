# Lab 8: Design an Online Experiment

*Goes with Lecture 38. Pause the video at "Your turn", work here, then compare.*

NovaMind wants a router that sends simple support questions to a small model. Finance sees a 40% saving. The support lead fears a drop in quality. Offline tests look promising. Design the experiment that settles it.

## Facts

| Fact | Value |
|---|---|
| Conversations | 200,000 a day |
| Resolution rate | 62% |
| Cost per conversation | about 4 cents |
| Share sent to the small model | about 50% |
| Offline quality change | −1 point, not statistically significant |

## Your turn

1. What kind of test is this? Choose primary, secondary and guardrail metrics, and a margin.
2. How do you randomize? What do you stratify by?
3. Roughly how many conversations per group? How long do you run it?
4. What happens before the 50/50 split?
5. Write the decision rule before you see any data.
6. Results after 14 days: resolution 62.1% (control) and 61.8% (router), difference −0.3 with a confidence interval of −0.4 to −0.2; cost 4.0 cents and 2.5 cents. Do you ship?

## Check yourself

- [ ] I chose a non-inferiority test and can explain why
- [ ] The margin was agreed with the business first
- [ ] I ran full weeks even though the sample filled quickly
- [ ] I looked at individual customers, not only the average

## Model answer

Watch the rest of Lecture 38, or open the worksheet PDF in that lecture's **Resources** on Udemy.
