# Who subscribes to a term deposit?

**Homework 4 · Coding 2**

**Deadline:** Tuesday, 8 December 2026

How does the probability of subscribing differ between customers with and without a
housing loan, accounting for age, account balance, and earlier campaign contact?

## What to submit

Complete the four Markdown answer cells in `analysis.ipynb`. Include the code and
saved outputs for any checks or comparisons you add.

| Question | What your answer must contain | Points |
| --- | --- | ---: |
| 1. Check and prepare the sample | Explain the unit of observation and how you handled the original codes and negative balances. Show the prior-contact check and observed subscription rates. | 4 |
| 2. Compare the coefficients | Report and interpret the housing-loan coefficients from the LPM, logit, and probit, fitted on the same observations. | 6 |
| 3. Compare marginal effects | Report the differences in percentage points, explain how each column is calculated, and compare the models. | 6 |
| 4. Review the reference profile | Inspect how the profile is constructed, compare it with an alternative, and use evidence to explain why you would keep or change it. | 4 |
| **Total** | | **20** |

## Setup and submission

1. Fork this repository on GitHub. Clone the URL from your fork's **Code** menu.
   If you use CEU AI, clone your fork inside your local Coding 2 course folder.
2. From the homework folder, run `uv sync` and open `analysis.ipynb` using its
   `.venv` kernel.
3. Restart the kernel, run all cells, and save the notebook with its outputs.
4. From the homework folder, run `git remote -v` and check that `origin` points
   to your fork. Then commit and push.

   ```bash
   git add analysis.ipynb
   git commit -m "Complete homework 4"
   git push origin main
   ```

5. Open your fork on GitHub and verify that the completed notebook is visible.
   Submit by pushing to your fork by **Tuesday, 8 December 2026**.

## Data

`data/bank.csv` is the original 4,521-row sample of telephone marketing records from
a Portuguese bank. Moro, Rita, and Cortez (2014), *Bank Marketing*, UCI Machine
Learning Repository. [Source and codebook](https://archive.ics.uci.edu/dataset/222/bank+marketing) ·
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
