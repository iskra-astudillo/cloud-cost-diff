# cloud-cost-diff

Diff two cloud-cost CSVs and flag the services that grew.

One file, Python 3.8+, standard library only. Nothing to install.

## Usage

```
python3 cost_diff.py OLD.csv NEW.csv [--pct 20]
```

## Example

```
$ python3 cost_diff.py examples/november.csv examples/december.csv
compute                            100.00 ->     150.00     +50.00 (+50.0%)  FLAG
logging                              0.00 ->       5.00      +5.00   FLAG
storage                             10.00 ->      10.00      +0.00 (+0.0%)
```

Both files need a `service` and a `cost` column. New services are always flagged.

## Tests

```
python3 cost_diff.py --selftest
python3 -m pytest
```

## About

Made by the team behind [CloudCostAI](https://cloudcostai.eliteaiempire.com/). MIT license.
