# Engine Life Prediction

Predicting how many more flights a jet engine has left before it fails, from its sensor readings.

## Why this problem

Engines get serviced on a schedule, which means some get pulled apart while they're still healthy
and some wear faster than the schedule expects. If the engine's own sensors can say how much life it
has left, it can be fixed just before it needs it. The name for this is remaining useful life
prediction.

This uses NASA's simulated jet engine data, where every engine starts healthy, wears down flight by
flight and eventually fails. The job is to look at an engine partway through and guess how many
flights it has left. The plan is to build it up one small step at a time and write down what each
step actually shows, including the things that don't work.

## How to run this yourself

```bash
pip3 install -r requirements.txt
```

## Testing and git

Tests go in `tests/` and run with `python3 -m pytest tests/`. The data, models and results folders
are in `.gitignore`, so only code and write-ups get committed.

## Tools used

Python, pandas, NumPy and scikit-learn.
