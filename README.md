# AI Resume Analyzer and Job Matcher

An AI/ML portfolio project for Ruknuddin07, BE CSE (AI & ML), class of 2027.

Rank job descriptions with TF-IDF cosine similarity and report which explicitly listed skills appear in the resume. Skills use case-insensitive whole-term matching.

## Setup

Use Python 3.13. From this project directory, create a virtual environment and install the dependencies.

```bash
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS or Linux.

```bash
python -m pip install -r requirements.txt
python app.py data/resume.txt data/jobs.json
python -m unittest discover -v
```

## Data

The included resume and jobs are fictional. Supply a UTF-8 resume text file and a JSON array with `title`, `description`, and `skills` (a list of strings) using the bundled examples as the schema.

## Limitations

Scores measure text overlap, not employability or hiring fit. Synonyms, implied experience, and qualification depth can be missed. Keep real resumes local.

## Attribution

Project code and fictional fixtures were created with AI assistance for this portfolio. No third-party dataset or pretrained model is bundled. Libraries used include [scikit-learn](https://scikit-learn.org/). Each library retains its own license.
