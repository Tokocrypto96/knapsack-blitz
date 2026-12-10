# Exact 0/1 Knapsack Solver

Python 3.13, standard library only. The program reads the single batch file in `/input` and writes the corresponding answers to `/output`.

For each case it filters unusable and zero-value items, then selects an exact method:

- sum when every usable item fits;
- dynamic programming over capacity when `n × W` is smallest and bounded;
- dynamic programming over total value when `n × total value` is bounded;
- meet-in-the-middle for the remaining small-item cases.

`MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` are honored for the kit's process-driver checks; production defaults remain `/input` and `/output`.
