# Day 56 — Timeline Path Witnesses

## Concept

An ordering report should show which constraints support a claim, not merely report graph reachability. Breadth-first search returns one shortest witness path with source labels. A path shows an implication in the supplied graph; it is not proof that the constraints are true or independent. Conflicting reverse paths require separate review.

## Worked example

a→b from s1, b→c from s2: the witness for a→c contains both edges. If a direct edge from s3 exists, the shorter witness contains just s3.

## Local practice

First read [lab.py](lab.py) and predict the results.

```sh
python -m unittest -v test_lab.py
```

Compare normal, boundary and rejected cases in the tests. [test_lab.py](test_lab.py)

## Mini challenge

Test both directions on a deliberately contradictory synthetic graph. Preserve both witness paths in a report instead of selecting one as truth.

## Review

- Which assumptions are required?
- Which boundary changes the outcome?
- What does this result not prove?

Use harmless local examples only.

[Türkçe](notes.tr.md)
