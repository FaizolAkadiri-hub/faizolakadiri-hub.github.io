# Faizol Olarin Akadiri | Global health and analytics portfolio

Professional portfolio for public health, analytics and education opportunities. Open `index.html` to preview locally; the dashboard requires no external libraries. The website includes four public CVs and a two-page research report, a separate 2024 co-authored oral health article entry (publication details author-reported), plus 14 research material summaries with contribution status clearly identified.

## Research scope
The original thesis is the author's 2024 University of Ilorin dissertation on maternal perceptions of childhood malnutrition in Cotonou, Benin. The original SPSS file was reanalysed using AI-assisted code. Survey data measure perceptions, not measured nutritional outcomes. The 28 questionnaire frequencies and 21 demographic category counts match the thesis. Age labels differ; repeated response profiles are not confirmed duplicates. Seven stored composite score cells differ from the corresponding item sums. Raw alpha is a diagnostic only. The original MLP had target leakage. The exploratory education cross-tab has small expected counts and does not account for the sampling design. No causal or clinical claim is made.

## Reproduce privately
Install Python 3 and dependencies with `python -m pip install -r requirements.txt`, then use `python code/analyze.py --sav /path/to/private/Untitled3.sav`. The original SAV is not included and must not be uploaded. The script generates aggregate tables only. `code/queries.sql` has SQL examples using CSV imports. Review and reproduce AI-assisted code before claiming independent technical proficiency.

## Publication checklist
This package is organised for GitHub Pages, but institutional permission for sharing thesis aggregates and summaries of additional research materials still needs confirmation. The diabetes project is intentionally omitted pending provenance and licence confirmation. No raw respondent or patient files, other researchers' full manuscripts, private CVs or certificate scans are included. The professional contact email is public by design. Verify that you want it visible. Third-party contribution and authorship are not claimed. Certification titles are listed from the existing CVs; scans have not been supplied or verified.

## Upload
After review and permission checks, extract the ZIP and upload its **contents**, not the ZIP itself or the containing folder, to the root of `faizolakadiri-hub.github.io` on the publishing branch (usually `main`). Replace `index.html` and `case_study.pdf`; preserve the `cv/`, `code/`, and `data/` folders. GitHub Pages settings should publish the main branch, root directory. Verify the website and five document links after deployment. If old confidential files were ever committed, deleting them from the current branch does not remove prior copies in Git history.
