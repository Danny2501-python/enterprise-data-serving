import unittest,tempfile,sqlite3
from pathlib import Path
from local_pipeline import build
class PipelineTests(unittest.TestCase):
    def test_reconciliation(self):
        with tempfile.TemporaryDirectory() as d:
            report=build(d,500)
            p=report['mart_portfolio'][0]
            self.assertEqual(p['loan_count'],500)
            self.assertEqual(sum(s['outstanding_vnd'] for s in report['mart_segment']),p['outstanding_vnd'])
            self.assertLessEqual(p['par90_pct'],p['par30_pct'])
            self.assertEqual(sum(x['loan_count'] for x in report['mart_dpd']),500)
    def test_repeatability(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(build(d,100),build(d,100))
    def test_constraints(self):
        with tempfile.TemporaryDirectory() as d:
            build(d,10)
            with sqlite3.connect(Path(d)/'portfolio.sqlite') as db:
                with self.assertRaises(sqlite3.IntegrityError): db.execute("insert into loans values(1,1,'Retail','2025-01-01',1,0)")
                with self.assertRaises(sqlite3.IntegrityError): db.execute("insert into loans values(11,1,'Retail','2025-01-01',-1,0)")
if __name__=='__main__': unittest.main()
