# The model only requests a tool; it does not run one

Quiz 0001 shows Riley still believes the model executes tools itself rather than just asking the program to: picked "the model read the calendar itself" over the model outputting a structured request (q2), and answered 1 model call instead of 4 by saying the model "runs the 3 tools itself" (q4). This is M4, and it held across two different items on the same quiz, so it is not a one-off slip.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Before building on the agent loop further, re-draw the laser-cutter trace and have Riley label each step as "model call" or "program runs a tool" out loud. Don't treat q1/q3 (the loop shape, stopping conditions) as fully solid proof the mechanics are internalized - they test the loop's structure, not who executes each step.
