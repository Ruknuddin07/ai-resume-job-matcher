"""AI Resume Analyzer and Job Matcher command-line demo."""

import argparse
import json
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def rank_jobs(resume, jobs):
    if not resume.strip() or not jobs:
        raise ValueError("Provide a resume and at least one job.")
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path, help="UTF-8 plain-text resume")
    parser.add_argument("jobs", type=Path, help="JSON array of jobs")
    args = parser.parse_args()
    try:
        results = rank_jobs(args.resume.read_text(encoding="utf-8"),
                            json.loads(args.jobs.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
