# The model only ever requests a tool; the program is what runs it

Quiz 0001 (submission s1) showed the same misconception twice: in q2, Riley answered that the model itself opened the booking system and read the calendar entries, and in q4, that the model ran all three tools itself inside one call rather than being invoked once per action. Both are the same gap - picturing the model as a single continuous worker that does the whole task, rather than a function called separately at each step that only ever outputs a request.
This sits right next to what Riley already has right: q1 and q3 show the loop's shape (model proposes, something runs it, result comes back, repeat until stopped) is solid. What's missing is who does the running.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Before more quiz practice on this objective, have Riley trace a multi-tool request call-by-call (model call -> action requested -> program runs it -> result returned -> next call), making the model/program boundary explicit rather than assumed. The same submission also showed a smaller, one-off slip in q6: an assumption that the model remembers which tool it picked in earlier sessions on its own (the same misconception as q1's wrong option, automatic memory across sessions) - worth a light touch next time memory comes up, but not yet a pattern the way the model-does-it-itself belief is.
