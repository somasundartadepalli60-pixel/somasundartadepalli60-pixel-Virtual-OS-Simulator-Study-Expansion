# Virtual OS Simulator

> **Standalone refactored edition:** Shared files required by this project are bundled locally. Original tests have been consolidated into reusable assertions and scenario manifests. This is an expansion checkpoint, not a 5,000 application LOC release.
Local educational simulator. Python 3.10+ standard library, HTML, CSS, JS and SQLite. No external packages or APIs.

Run `python app.py` and open http://127.0.0.1:8000. Edit the example JSON or reset it, run simulations, compare algorithms, inspect results and export JSON. History is isolated by browser session cookie. This is a local-only tool, not an authenticated multi-user production service.

Algorithms: FCFS, SJF, priority (lower number first), RR, SRTF; FIFO/LRU/optimal paging; Banker safety check; wait-for graph cycle membership. Unsafe Banker states do not necessarily mean an existing deadlock. Simulated time is discrete and excludes context-switch costs.

Run `python -m unittest discover -s tests`. Generated benchmark tests are explicitly separated from application code; physical LOC includes those tests. Browser rendering is not independently verified.


## Standalone run
Run `python app.py` from this folder, then open http://127.0.0.1:8000. Run `python -m unittest discover -s tests` to verify the original regression suite.


## Experiment study workbench

Use the new **Study workbench** link on the existing dashboard, or visit
http://127.0.0.1:8000/study after running `python app.py`. The original
simulators, public endpoints and regression scenarios remain in place.

- Select a domain-specific simulation mode and load its working example.
- Edit baseline JSON or add factor levels via JSON Pointer paths.
- Use full-factorial or one-factor-at-a-time studies, with at most 48 runs.
- Evaluate objective thresholds for each run; inspect means, standard
  deviations and approximate intervals by variant and factor.
- Save versioned plans and reports in a separate SQLite file
  (`studies.sqlite3`), run saved plans, write notes and compare reports.
- Replay a run and inspect its original engine output, numeric trace metrics,
  event counts and checksum; export the plan or report as JSON or run data as CSV.
- Assess selected regression objectives against recorded metrics without rerunning.

This study layer is shared intentionally by the eight simulator projects.
Each standalone archive has exactly one copy and its own domain adapter.
The new module uses the standard library. The local session-cookie model
is not user authentication; keep the server bound to loopback. Approximate
intervals and matched-run comparisons are descriptive, not statistical proof.
Tests check the APIs and script syntax, not visual browser rendering or
production security.

The actual physical application LOC, file counts, normalized LOC and exact
six-line duplication measurement are in LOC_REPORT.json. The 5,000-line
target is not yet achieved; no filler or generated scenario data are counted
as application source.
