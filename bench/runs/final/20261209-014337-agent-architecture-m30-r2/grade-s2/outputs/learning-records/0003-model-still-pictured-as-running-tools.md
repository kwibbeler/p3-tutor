---
status: active
---

# Still pictures the model as running the tool itself (M4)

Learning record 0002 flagged this as unchecked: whether Riley sees that the program, not the model, runs each tool.
Quiz 0001 q4 answers it: the model-call count was right (4), but the stated reason was "the model can only run one tool itself each time it's called" — the model requests a tool, it does not run it.
The arithmetic doesn't depend on which model is right, so getting the number right is not evidence against M4.

**Evidence:** quiz 0001, submission s2, item q4 (graded `partial`, misconception `M4`, in `grades/0001-s2.json`).

**Implications:** The next explanation of tool calling should draw the line explicitly: the model's output is a request (name + arguments) as data, nothing more; a separate piece of program code reads that request and runs the real function. Recheck this distinction directly, not just through a call count, since a correct count can hide the wrong mental model.
