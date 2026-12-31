import unittest
from data_quality_audit_agent import *
class T(unittest.TestCase):
 def test_duplicate_found(self): self.assertEqual(audit()["duplicates"],1)
 def test_outlier_found(self): self.assertIn(95.0,audit()["columns"]["temp"]["outliers"])
 def test_missing(self): self.assertGreater(audit()["columns"]["temp"]["missing_pct"],0)
 def test_clean_scores_high(self):
  rows=[{"a":i,"b":i*2} for i in range(1,9)]; self.assertGreaterEqual(audit(rows)["score"],90)
 def test_empty(self): self.assertRaises(ValueError,audit,[])
 def test_grade_letter(self): self.assertIn(audit()["grade"],"ABCD")
 def test_score_bounds(self): self.assertTrue(0<=audit()["score"]<=100)
if __name__=="__main__": unittest.main()
