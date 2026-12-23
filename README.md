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

## The data

NASA's C-MAPSS data (named after the engine simulator it came from), published with A. Saxena, K.
Goebel, D. Simon and N. Eklund, Damage Propagation Modeling for Aircraft Engine Run-to-Failure
Simulation (PHM08, 2008). `src/data_loading.py` downloads it from data.nasa.gov into `data/raw/`,
which isn't committed. Each row is one flight (a cycle) of one engine: the engine number, the cycle
number, three operating settings and 21 sensor readings. Training engines run until they fail. Test
engines stop some time before, and a separate file gives how many cycles each one really had left.

| Set | Training engines | Training rows | Test engines | Test rows |
|---|---|---|---|---|
| FD001 | 100 | 20,631 | 100 | 13,096 |
| FD002 | 260 | 53,759 | 259 | 33,991 |
| FD003 | 100 | 24,720 | 100 | 16,596 |
| FD004 | 249 | 61,249 | 248 | 41,214 |

FD001 is the simplest set (one flight condition, one kind of fault), so most of this starts there.
Downloading and loading all four took 78.378 seconds.

## How to run this yourself

```bash
pip3 install -r requirements.txt
```

## Testing and git

Tests go in `tests/` and run with `python3 -m pytest tests/`. The data, models and results folders
are in `.gitignore`, so only code and write-ups get committed.

## Tools used

Python, pandas, NumPy and scikit-learn.
