import unittest,sys,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from traditional_ira import QUESTIONS
from ira_guidance import GUIDANCE,pending_questions,evidence_metadata
class GuidanceTests(unittest.TestCase):
    def test_coverage(self):
        self.assertEqual(set(GUIDANCE),{q[0] for q in QUESTIONS})
        self.assertTrue(all(text and len(items)>=3 for text,items in GUIDANCE.values()))
    def test_unknown_and_zero(self):
        a={q[0]:0 for q in QUESTIONS};a['Q07']=None
        self.assertEqual(pending_questions(a),[('Q07','System access','Highest system privilege')])
        a['Q07']=0;self.assertEqual(pending_questions(a),[])
    def test_missing(self):
        self.assertEqual(len(pending_questions({})),20)
    def test_metadata(self):
        class Sample:
            name='sample.txt';size=4;type='text/plain'
            def getvalue(self):return b'demo'
        self.assertEqual(evidence_metadata([]),[])
        self.assertEqual(evidence_metadata([Sample()]),[{'filename':'sample.txt','size_bytes':4,'media_type':'text/plain','sha256':hashlib.sha256(b'demo').hexdigest()}])
