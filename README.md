# Occupational expertise, worker automation preferences, and AI tool coverage
Independent, exploratory secondary analysis of WORKBank and Cohere ATE with O*NET context.

Read the [paper](report/Project6_Manuscript.pdf) or [editable manuscript](report/Project6_Manuscript.md). Worker and expert ratings describe different perspectives. Their coefficients were estimated jointly but the contrast was not tested directly.

## Reproduction
Use Python 3.12 in a virtual environment. From the repository root run these commands after restoring the eight authorized inputs to data/local/ as described in [data notes](data/README.md).

    python -m pip install -r requirements.txt
    python analysis/prepare_ate.py
    python analysis/run.py

Compare results/rerun/stepN.txt with results/stepN_results.txt. Step 3 reports the main models, 9 checks agreement and joins, 13 estimates specialization slopes and 14 compares coverage groups. The optional figure script plots rounded manuscript estimates.

All eleven analysis steps ran with Python 3.12.16. The listed direct dependencies reflect installed versions. A clean installation was not tested. The input hashes matched and PyArrow reproduced the archived decoded tables within the tolerances reported in the paper. Historical step numbers are retained. Keep all local inputs and row-level data outside version control.
