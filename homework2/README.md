# Session 2 · Object-oriented programming and file storage

## Scope

Coffee orders, book catalogs, gym memberships, class inheritance, iteration and CSV files.

## Goal

Make different objects work through the same methods and preserve their data when a program stops.

## Approach

The [class notebook](code/class2_exercises.ipynb) builds orders, books and a library. The [homework notebook](session_02.ipynb) applies the same patterns to gym members and tests file operations in temporary folders.

## Challenges while running

A book with zero stock must stay at zero. A merged library must leave both source libraries intact. I checked the catalog after reloading it because CSV values arrive as strings and need numeric conversion.

## Learning outcome

I learned when a subclass should override a method and when a collection should hold other objects. Comparing the catalog before and after a save made the file format part of the test.

## Run the exercises

Open either notebook in Jupyter and run all cells from the top. The saved examples include the catalog round trip and membership checks. No API key is needed.
