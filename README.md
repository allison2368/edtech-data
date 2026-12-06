# Early prediction of at-risk students in the OULAD

## Abstract

Can a student's early behavior in the virtual learning environment, combined with demographic and assessment information, predict failure or withdrawal, and can interpretable models keep up with ensembles? This study tests that question on the Open University Learning Analytics Dataset. Using the Open University Learning Analytics Dataset (32,593 enrollments across seven modules in 2013 and 2014), models are trained only on information that would be known by a cutoff day, and students who have already unregistered by that day are excluded. At day 28, demographics alone reach a test ROC AUC of 0.670. Virtual learning environment activity raises the best AUC to 0.725, and adding early assessments raises it to 0.778. Gradient boosting on the full feature set reaches 0.794. L2-regularized logistic regression reaches 0.785, so the transparent model gives up very little. Discrimination is already useful at module start (AUC about 0.73) and rises to about 0.92 by day 140, although later windows are easier partly because early withdrawals have been removed. Training on 2013 and testing on 2014 drops the best AUC from 0.794 to 0.760. Missed assessments and early scores are the features the models depend on. At a threshold of 0.5 the full model flags about 42% of test enrollments, and recall is higher for men, for students who declared a disability, and for students in more deprived areas. The recommendation is a behavior-and-assessment score, with the threshold set by tutor capacity, used to queue a conversation rather than to decide an outcome.

The full report, the code, and the executed outputs are in [`main_notebook.ipynb`](main_notebook.ipynb). A PDF of that notebook is [`main_notebook.pdf`](main_notebook.pdf).

## How to run

Python 3.13 was used to produce the stored outputs. From this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name edtech-data --display-name "Python (edtech-data)"
```

Open `main_notebook.ipynb` and select the **Python (edtech-data)** kernel.

Two ways to get data:

- **Full analysis (what the report's numbers come from).** Leave `USE_SAMPLE = False` and `USE_KAGGLEHUB = True`. The first run downloads the Kaggle copy of the OULAD (about 465 MB) and caches it. Create an API token at [kaggle.com](https://www.kaggle.com/settings) under Settings → API, save it as `~/.kaggle/kaggle.json`, and run `chmod 600 ~/.kaggle/kaggle.json`.
- **Credential-free demo.** Set `USE_SAMPLE = True`. The notebook then reads `data/sample/`, which is module AAA only (748 enrollments). That run checks that the code works. Its metrics are not the results in the report.

`FAST = True` matches the published tables (3-fold cross-validation and reduced grids). Set it to `False` for a slower, wider search, and treat that run as a different configuration.

## Repository layout

| Path | What it is |
| --- | --- |
| `main_notebook.ipynb` | Report and analysis. Outputs are from the full seven-module dataset. |
| `main_notebook.pdf` | PDF of the notebook, for reading if the code cannot be re-run. |
| `requirements.txt` | Pinned packages. |
| `data/sample/` | Module AAA extract. Runnable stand-in for the full click log. |
| `scripts/make_sample.py` | Rebuilds `data/sample/` from a directory of the seven full CSVs. |
| `figures/` | Charts from the modeling results. |
| `figures/presentation/` | Slide-ready pictures of the dataset: what it contains, enrollment by course, withdrawals, and demographics. |
| `outputs/` | Result tables exported from the notebook. |

There is no helper analysis notebook. Every modeling step is in `main_notebook.ipynb`. `scripts/make_sample.py` only subsets the public release so the click log can be committed. Its input is a folder containing the seven OULAD CSVs. Its output is `data/sample/*.csv`.

## Data

### What the file is

The [Open University Learning Analytics Dataset](https://doi.org/10.1038/sdata.2017.171) (OULAD) contains anonymized records from seven Open University modules presented in 2013 and 2014. February presentations are coded B and October presentations are coded J. The release has 32,593 enrollments, 28,785 students, assessment results, and 10,655,280 daily summaries of clicks in the virtual learning environment.

Tables:

| File | Grain | Columns used |
| --- | --- | --- |
| `courses.csv` | module presentation | `code_module`, `code_presentation`, `module_presentation_length` |
| `studentInfo.csv` | enrollment | demographics, `studied_credits`, `num_of_prev_attempts`, `final_result` |
| `studentRegistration.csv` | enrollment | `date_registration`, `date_unregistration` (days relative to module start; blank unregistration means the student did not leave) |
| `assessments.csv` | assessment | `id_assessment`, `assessment_type`, `date`, `weight` |
| `studentAssessment.csv` | submission | `id_assessment`, `id_student`, `date_submitted`, `is_banked`, `score` |
| `vle.csv` | VLE activity | `id_site`, `activity_type`, module presentation |
| `studentVle.csv` | student × activity × day | `id_site`, `date`, `sum_click` |

`final_result` is the label only. Days are relative to the official module start. A missing assessment score is left missing. It means the mark is absent, not that the student scored zero.

The loaded Kaggle file matches the published size: 32,593 rows in `studentInfo` and 10,655,280 rows in `studentVle`.

### License

The dataset is released under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt it if you give appropriate credit.

Cite the dataset as:

> Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2017). Open University Learning Analytics dataset. *Scientific Data, 4*, 170171. https://doi.org/10.1038/sdata.2017.171

The authors' preferred pointer to that citation is on the [OU Analyse dataset page](https://research.stem.open.ac.uk/ouanalyse/open-dataset-more/). The dataset paper states that students were told at admission about the university's data-protection policy and its policy on the ethical use of student data for learning analytics, that an opt-out from learning-analytics research was not offered at the time, and that this release cannot be linked back to a named student. This project does not attempt re-identification and does not add any other student-level data.

### Where the files live

Canonical releases:

- Dataset paper: https://doi.org/10.1038/sdata.2017.171
- OU Analyse dataset page: https://research.stem.open.ac.uk/ouanalyse/open-dataset-more/
- UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset ([doi:10.24432/C5KK69](https://doi.org/10.24432/C5KK69))
- Figshare: https://figshare.com/articles/dataset/OULAD_Open_University_Learning_Analytics_Dataset/5081998

Copy this notebook downloads:

- Kaggle mirror: https://www.kaggle.com/datasets/thedevastator/open-university-learning-analytics-dataset
- Kaggle Terms of Use: https://www.kaggle.com/terms
- kagglehub, the download library: https://github.com/Kaggle/kagglehub

`studentVle.csv` is about 454 MB, so the full click log is not in the repository. `data/sample/` is every row for module AAA (748 enrollments, 350,298 click rows, about 10 MB), under the same CC BY 4.0 terms.

### Related project pages

- OU Analyse: https://research.stem.open.ac.uk/ouanalyse/
- OU Analyse publications: https://research.stem.open.ac.uk/ouanalyse/publications/
- scikit-learn: https://scikit-learn.org/stable/

## Outputs

Charts in `figures/` are the ones embedded in the notebook: at-risk rate by module, ROC curves, AUC against the observation window, logistic-regression coefficients, and permutation importance.

Tables in `outputs/` are the printed metrics: `feature_set_by_model.csv` (hypotheses 1 and 2, day 28), `window_results.csv` (hypothesis 3), `temporal_results.csv` (2013 train, 2014 test), and `subgroup_report.csv` (day-28 gradient boosting model at a threshold of 0.5).

Those files describe the `FAST = True` run on all seven modules.
