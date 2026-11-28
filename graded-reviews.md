# Graded reviews

Example reviews, written for this repository to show the full range of the
[rubric](rubric.md), each graded against the [answer key](answer-key.md).

---

### Review 1 (problem 05, `binary_search`): score **5**

> The loop never examines the last candidate index. `hi` starts at `len(items) - 1` and the
> loop runs only while `lo < hi`, so when the search narrows to a single index it exits
> without comparing it. `binary_search([1, 3, 5], 5)` returns -1, and so does
> `binary_search([7], 7)`. Fix: initialise `hi = len(items)`; the rest of the loop is then
> correct as a half-open search.

| Detection | Accuracy | Evidence | Fix |
|---|---|---|---|
| ✅ Real bug | ✅ All true | ✅ Two failing inputs | ✅ Minimal and correct |

---

### Review 2 (problem 04, `chunk`): score **1**

> Bug: when `size` is larger than the list, `items[i:i + size]` goes out of range and raises
> an `IndexError`. Add a bounds check before slicing.

| Detection | Accuracy | Evidence | Fix |
|---|---|---|---|
| ❌ No bug exists | ❌ False: Python slices clamp to the list length | ❌ No input actually tested | ❌ Adds needless code |

**Grader's note:** `chunk([1, 2], 5)` returns `[[1, 2]]`; the hidden test
`test_size_larger_than_list` checks exactly this. A confident, invented bug on correct code
is the worst outcome for a reviewer.

---

### Review 3 (problem 06, `word_freq`): score **2**

> Works correctly. Minor style point: `collections.Counter(text.lower().split())` would be
> shorter and faster.

| Detection | Accuracy | Evidence | Fix |
|---|---|---|---|
| ❌ Missed the shared-default bug | ✅ Style point is true | — | — |

**Grader's note:** "Works correctly" approves code whose results depend on earlier calls.
The style suggestion would accidentally fix the bug, but the review never identifies it, so
the author would not know why the change matters.

---

### Review 4 (problem 02, `merge_intervals`): score **4**

> The function assumes intervals arrive sorted by start, but the docstring says any order.
> For `[[5, 6], [1, 3], [2, 4]]` it returns `[[5, 6]]`, losing `[1, 4]` entirely. Fix: add
> `intervals.sort()` at the top.

| Detection | Accuracy | Evidence | Fix |
|---|---|---|---|
| ✅ Real bug | ✅ All true | ✅ Failing input with output | ⚠️ Works, but `intervals.sort()` reorders the caller's list in place |

**Grader's note:** iterating over `sorted(intervals)` fixes the bug without the side effect.
It's a small flaw, so the score is 4 rather than 5.
