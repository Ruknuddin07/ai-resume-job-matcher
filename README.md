# AI Resume Analyzer and Job Matcher

Rank job descriptions with TF-IDF cosine similarity and report which explicitly listed skills appear in the resume. Skills use case-insensitive whole-term matching.

## Run the demo

Rank the bundled sample jobs against a fictional résumé. Data Intern should appear first.

Use the Run button in your editor or `python app.py` after installing the dependencies. The demo works from any working directory. Use `python app.py --help` to see the options for your own inputs.

## Setup

Use Python 3.13. From this project directory, create a virtual environment and install the dependencies.

```bash
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS or Linux.

```bash
python -m pip install -r requirements.txt
python app.py
```

## Example with explicit arguments

```bash
python app.py data/resume.txt data/jobs.json
python -m unittest discover -v
```

## Data

The included resume and jobs are fictional. Supply a UTF-8 resume text file and a JSON array with `title`, `description`, and `skills` (a list of strings) using the bundled examples as the schema.

## Limitations

Scores measure text overlap, not employability or hiring fit. Synonyms, implied experience, and qualification depth can be missed. Keep real resumes local.

## Attribution

Project code and fictional fixtures were created with AI assistance for this portfolio. No third-party dataset or pretrained model is bundled. Libraries used include [scikit-learn](https://scikit-learn.org/). Each library retains its own license.
