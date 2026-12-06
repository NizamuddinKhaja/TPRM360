import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from traditional_ira import QUESTIONS,WEIGHTS,assess
class IRA(unittest.TestCase):
    def answers(self,n):return {q[0]:n for q in QUESTIONS}
    def test_structure(self):self.assertEqual(len(QUESTIONS),20);self.assertEqual(sum(WEIGHTS.values()),100)
    def test_max(self):self.assertEqual(assess(self.answers(5))['score'],100);self.assertEqual(assess(self.answers(5))['final_tier'],'Critical')
    def test_min(self):self.assertEqual(assess(self.answers(0))['final_tier'],'Low')
    def test_middle(self):self.assertEqual(assess(self.answers(3))['score'],60)
    def test_override(self):
        a=self.answers(0);a['Q07']=5;r=assess(a);self.assertEqual(r['score'],5);self.assertEqual(r['final_tier'],'Critical')
    def test_unknown(self):
        a=self.answers(0);a['Q01']=None
        with self.assertRaises(ValueError):assess(a)
    def test_missing(self):
        a=self.answers(0);del a['Q01']
        with self.assertRaises(ValueError):assess(a)
