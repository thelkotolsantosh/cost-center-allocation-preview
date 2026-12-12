# Allocation FAQ

## 1. What is a cost pool preview?

It is a proposed credit to a source center and a set of debits to receiving centers.

## 2. Which reconciliation problem does it solve?

Independent rounding can leave a journal one minor unit out of balance. Residual allocation distributes that difference.

## 3. Who uses the preview?

A GL analyst can review expense transfers before entering them into a posting system.

## 4. Which features aid review?

Named destinations, explicit zero shares and deterministic sorting make consecutive previews comparable.

## 5. Which language implements the calculation?

Python handles products and divisions using arbitrary-precision integers.

## 6. Which framework does it require?

JSON parsing, argument handling and file access all use Python's standard library.

## 7. What runtime is needed?

Use Python 3.10 or newer with read access to your input file.

## 8. How do I install it?

Clone the repository and run the script directly from its root.

## 9. How do I configure a split?

Edit the source, amount_minor and weights fields in a copy of examples/pool.json.

## 10. How do I run the sample?

Run python allocation.py examples/pool.json from the checkout.

## 11. Where is each component?

allocation.py contains calculation and CLI logic, tests exercises allocation rules, and migrations contains the optional archive schema.

## 12. How are leftover units assigned?

Destinations are ranked by fractional remainder descending and then name ascending.

## 13. Can I supply percentage weights?

Yes. Integer percentages work directly. For decimals scale all weights by the same factor to obtain integers.

## 14. What does stdout contain?

Successful runs emit a JSON array with center, debit and credit for every line.

## 15. Can I use headcount instead of area?

Yes. Supply each receiving center’s positive headcount as its weight.

## 16. What happens to invalid input?

The CLI exits unsuccessfully with a diagnostic on stderr.

## 17. Why was my amount rejected?

Enter positive whole minor units. For example use 1234 for 12.34 in a two-decimal currency.

## 18. How do I investigate an unexpected cent?

Compare the integer remainders of amount times weight divided by total weight. Equal remainders favor the alphabetically earlier name under Unicode ordering.

## 19. How are the rules tested?

Run python -m unittest discover -s tests -v to exercise ties, conservation, duplicate fields and invalid values.

## 20. How can I propose a rule change?

Provide a minimal pool and expected journal alongside a regression test as described in CONTRIBUTING.md.

## 21. What are the input limits?

Each run handles one positive expense pool. Currency conversion and multi-period distributions require separate processing.

## 22. Can I post the output directly?

Use it as a review worksheet. Posting needs your ledger’s accounts, period, approvals and import format.

## 23. What could a future release add?

A ledger-specific exporter could map approved center codes and account IDs to journal import columns.

## 24. How should internal figures be protected?

Run locally and store real pool files and results in a directory restricted to the finance team.

## 25. Where is the data model documented?

README.md describes the workflow and migrations/001_pool.sql defines the optional archive tables.
