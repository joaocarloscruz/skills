---
name: ai-evals
description: Measure whether an AI feature works or a change made it better - prompts, models, skills, agents, RAG. Use when comparing versions, building a test set or grader, or finding why retrieval answers are wrong.
---

# AI evals

An eval exists to make a decision. Write the decision first: "ship prompt B if it fixes at least a third of the failures and breaks nothing in billing".

1. **Read 50 real outputs** before building anything. Write down what's wrong with each and group the notes. The groups are what to measure. Metrics chosen before looking measure what's easy.
2. **Build the set from those failures,** plus ordinary cases and cases where the right answer is to refuse or ask. Hold some back, and never tune on them.
3. **Grade with code** wherever code can decide: a value, a format, a final state, a passing test.
4. **Grade the rest with a model,** one yes-or-no question per grader, with the pass and fail lines written out and examples of each. A 1 to 5 score hides disagreement. Check it against your own labels before trusting it, counting how often it misses failures and how often it invents them. Swap the order when comparing two outputs.
5. **Run it more than once.** Two versions on the same cases, several runs each, same model and settings. Write down the spread. A gap smaller than the spread is a tie.
6. **Read what flipped.** Five fixed and four broken is a different result from one fixed and none broken. Report by slice, since an average can hide the one that matters.

## Ways to fool yourself

- Dropping timeouts and crashes from the total.
- The agent being able to see the grader or the answers.
- Near-copies of one question in both the tuning set and the held-back one.
- Everything passes. The set is too easy to show a difference.
- Changing the prompt and the model at once.
- Grading the steps when only the outcome matters.

Report cost and time beside quality.

- **RAG:** read `references/rag.md`. Find out whether retrieval or generation failed before changing either.
- **A recorded paired comparison** (skill against no skill, old against new): read `references/paired-runs.md`, which uses `scripts/compare_runs.py`.
