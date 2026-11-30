# Day 54 — Timeline Constraint Removal and Audit

## Concept

Retain original evidence when excluding a disputed edge. Compare reachability before and after the exclusion. Bidirectional reachability is inconsistency, not simultaneity.

## Worked example

A→B (e1), B→C (e2), C→A (e3): conflict; e3 excluded: A precedes C.

## Run locally

```sh
python timeline.py
python -m unittest -v test_lab.py
```

Inspect [implementation](timeline.py) and [regression tests](test_lab.py). Predict the negative and boundary outcomes before running.

## Mini challenge

Add another edge C→A and show that removing just e3 does not remove the conflict.

## Evidence limits

Use only the supplied synthetic data. Document assumptions and unknown outcomes; this is not a production control.
