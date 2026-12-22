"""AI Resume Analyzer and Job Matcher command-line demo."""

import argparse
import sys
import json
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def rank_jobs(resume, jobs):
    if not resume.strip() or not jobs:
        raise ValueError("Provide a resume and at least one job.")
    if not isinstance(jobs, list) or any(
        not isinstance(job, dict)
        or not all(isinstance(job.get(k), str) and job[k].strip() for k in ("title", "description"))
        or not isinstance(job.get("skills"), list)
        or not all(isinstance(s, str) and s.strip() for s in job["skills"])
        for job in jobs
    ):
        raise ValueError("Each job needs a title, description and list of skills.")
    features = TfidfVectorizer(ngram_range=(1, 2), token_pattern=r"(?u)\b\w+\b")
    matrix = features.fit_transform([resume, *(job["description"] for job in jobs)])
    scores = cosine_similarity(matrix[:1], matrix[1:])[0]
    results = []
    for job, score in zip(jobs, scores):
        found, missing = [], []
        for skill in job["skills"]:
            pattern = rf"(?<!\w){re.escape(skill)}(?!\w)"
            bucket = found if re.search(pattern, resume, re.IGNORECASE) else missing
            bucket.append(skill)
        results.append(dict(title=job["title"], similarity=float(score),
                            matched_skills=found, missing_skills=missing))
    return sorted(results, key=lambda result: -result["similarity"])


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path, help="UTF-8 plain-text resume")
    parser.add_argument("jobs", type=Path, help="JSON array of jobs")
    if not argv:
        data = Path(__file__).resolve().parent / "data"
        argv = [str(data / "resume.txt"), str(data / "jobs.json")]
    args = parser.parse_args(argv)
    try:
        results = rank_jobs(args.resume.read_text(encoding="utf-8"),
                            json.loads(args.jobs.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
