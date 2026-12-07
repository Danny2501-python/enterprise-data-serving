import sqlite3, unittest
from warehouse import apply_events
class WarehouseTest(unittest.TestCase):
    def setUp(self): self.db=sqlite3.connect(':memory:')
    def tearDown(self): self.db.close()
    def test_late_event(self):
        apply_events(self.db,[('a',1,'2026-01-01','A'),('c',1,'2026-03-01','C')])
        apply_events(self.db,[('b',1,'2026-02-01','B')])
        self.assertEqual(self.db.execute('SELECT segment,valid_to FROM dim_customer ORDER BY valid_from').fetchall(),[('A','2026-02-01'),('B','2026-03-01'),('C',None)])
    def test_replay(self):
        row=('a',1,'2026-01-01','A')
        apply_events(self.db,[row]); self.assertEqual(apply_events(self.db,[row]),0)
        self.assertEqual(self.db.execute('SELECT count(*) FROM dim_customer').fetchone()[0],1)
    def test_conflict_rollback(self):
        apply_events(self.db,[('a',1,'2026-01-01','A')])
        with self.assertRaises(ValueError): apply_events(self.db,[('b',1,'2026-02-01','B'),('a',1,'2026-01-01','C')])
        self.assertEqual(self.db.execute('SELECT count(*) FROM events').fetchone()[0],1)
