<!-- lp:generated:start -->
# Data science (public packs): pack index

Space `data-science-public` · category data-growth · visibility public-approved · owner waleed

## data-growth

### data-science-toolkit 1.0.0

7 small data science tools in one pack, each with its own spec, fixture and check: ab-test-significance, clean-and-dedupe, cohort-retention, csv-profile, linear-regression-report, pivot-summary, time-series-forecast.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `data-science-toolkit/`
- keys: none
- tools: python3
- tested with: claude-fable-5-2
- checks: L2 test-verified · 9/9 via local · reliability 3/3

## data-science

### jupyter-lab 1.0.0

start JupyterLab in the background on any machine (remote, headless, a LogicPacks machine), wait until it answers and print a working link; embeddable in your own page

Goal: JupyterLab running in the background on the machine you are on (a server, a container, a LogicPacks machine), and one line `READY <link>` that opens it. Safe to run again: if it is already up you get the link at once.

- path: `jupyter-lab/`
- keys: none
- tools: sh, curl
- tested with: claude-opus-5-5
- checks: L1 executed · 4/4 via background · reliability 1/1
<!-- lp:generated:end -->
