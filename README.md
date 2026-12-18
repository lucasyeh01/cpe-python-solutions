# CPE Python Practice

## Project Overview

A collection of 34 numbered programming problems recovered from a Word document. Each script runs independently.

## Features

- Number theory, sorting, graph-free simulation and string processing.
- Two independent approaches each for problems 10038 and 11332.
- Small regression cases with bounded execution time.

## Tech Stack

Python 3 standard library.

## Project Structure

solutions/ contains one file per implementation. The _alt suffix distinguishes second approaches. Run test_cases.py from this directory.

## Installation and Usage

    python solutions/p100.py
    python test_cases.py

For problem 100 enter 1 10 followed by a newline and EOF. Expected output is 1 10 20. Other scripts use their own input terminators.

## Methodology and Architecture

Word paragraph offsets were converted to Python indentation. The review copy repairs carry counting, the hotel binary search, hartal iteration, EOF handling, zero differences in the alternate Jolly Jumper, division by invalid inputs, B2 ordering and the lower median. No problem statements are included.

## Results

Local examples check basic behaviour. They do not establish online judge acceptance or performance on hidden cases.

All 36 scripts passed the included smoke tests across 34 problem IDs.

## My Contributions

I wrote the Python solutions in the original practice document. The recovery process restored indentation, separated the alternate versions and added local regression tests.

Both alternative implementations are kept separately.
