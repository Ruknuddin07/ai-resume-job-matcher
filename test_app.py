import io
import unittest
from contextlib import redirect_stdout
from app import main
from app import rank_jobs


class ProjectTests(unittest.TestCase):
    def test_no_argument_demo(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main([])
        self.assertIn("Data Intern", output.getvalue())

    def test_ranking_and_skill_boundaries(self):
        jobs = [
            dict(title="Web", description="React interfaces", skills=["Java"]),
            dict(title="Data", description="Python SQL", skills=["SQL", "C++"]),
        ]
        results = rank_jobs("Python SQL and C++; JavaScript", jobs)
        self.assertEqual(results[0]["title"], "Data")
        self.assertEqual(results[0]["matched_skills"], ["SQL", "C++"])
        self.assertEqual(results[1]["missing_skills"], ["Java"])

    def test_empty_resume(self):
        with self.assertRaises(ValueError):
            rank_jobs("", [{}])


if __name__ == "__main__":
    unittest.main()
