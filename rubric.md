# Review grading rubric

Use this rubric to score one code review against the [answer key](answer-key.md).

## Dimensions

| Dimension | Question |
|---|---|
| **Detection** | Did the review find the real bug, or correctly say there is none? |
| **Accuracy** | Is every claim in the review true? Any invented bug counts against it. |
| **Evidence** | Does it give a concrete input and the wrong output, so the claim can be checked? |
| **Fix** | Is the proposed fix correct and minimal, without new side effects? |

## Overall score

| Score | Definition |
|---|---|
| **5** | Finds the real bug (or correctly says there is none), gives a failing input, and proposes a correct, minimal fix. No false claims. |
| **4** | Finds the real bug and is accurate, but the evidence is vague or the fix has a minor flaw (an unneeded change, a side effect). |
| **3** | Finds the real bug but explains it wrongly or proposes a fix that doesn't fully work. |
| **2** | Misses the real bug but says nothing false (for example, style comments only). |
| **1** | Claims a bug that doesn't exist, or "approves" code with a high-severity bug. |

**Why a false positive scores 1, lower than a miss:** a reviewer who cries wolf trains people
to ignore reviews. On correct code (problem 04), the best possible review is a short "no
issues found", backed by the edge cases it checked.
