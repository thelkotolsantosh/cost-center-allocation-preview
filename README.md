# Cost center allocation preview

Preview a facilities expense reclassification before entering it into a general ledger. A controller supplies one source cost center, an amount in minor currency units, and integer weights for the receiving centers. The offline tool prints journal lines for review.

## Run

Use Python 3.10+ from the repository root. No package installation is required.

```sh
python allocation.py examples/pool.json
python -m unittest discover -s tests -v
```

The example credits Facilities 10001 and debits Assembly 5000, Dispatch 3334 and Sales 1667. Weights represent relative usage, such as occupied floor area. Each destination receives its whole-unit share first. Remaining units go to the largest fractional remainders, with ties settled by center name in Unicode order. Zero-share lines remain visible for review.

## Operations

Use one pool and one currency per file. Redirect stdout to save a preview. Retain the input, output and software commit together for audit and rerun from those files for recovery. The optional SQLite 3.37+ migration models one pool with many destinations for teams archiving inputs. The CLI reads JSON directly. It does not post journals or enforce approval roles. Keep internal figures in access-controlled storage and have an authorized accountant verify account mappings before posting.
