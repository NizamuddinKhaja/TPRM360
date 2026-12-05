import unittest, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dashboard_metrics import inventory_metrics

class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.tables = [pd.read_csv(ROOT/'data'/f'{name}.csv') for name in ('vendors','engagements','ai_use_cases','fourth_parties','fourth_party_links')]
    def test_baseline(self):
        self.assertEqual(list(inventory_metrics(*self.tables).values()), [100,60,40,15,120,48,6,72])
    def test_dynamic_counts(self):
        tables = [t.iloc[:0] for t in self.tables]
        self.assertEqual(list(inventory_metrics(*tables).values()), [0]*8)
