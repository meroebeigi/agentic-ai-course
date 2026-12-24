# Session 1 · Python fundamentals and a rule-based assistant

## Scope

Variables, functions, exceptions, classes, and a small assistant with a calculator, text tools and conversation history.

## Goal

Turn a request into an action and keep enough state to explain what happened on the previous turn.

## Approach

I started with [small Python exercises](code/class1_exercises.ipynb), then connected the tools in the [homework notebook](session_01.ipynb). The [standalone script](session_01.py) runs the same kinds of examples without Jupyter or an API.

## Challenges while running

The task list must keep equal-priority tasks in order. The calculator must handle zero division, and the history command must capture the transcript before adding its own request. I tested those boundaries separately.

## Learning outcome

I learned to separate the object that owns state from the function that chooses an action. I can check the routing rules without calling a model.

## Run the exercises

Run `python session_01.py` with Python 3.12 or later. Compare the output with the [saved checks](offline-results.txt).
