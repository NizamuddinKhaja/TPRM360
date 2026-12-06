import unittest,csv,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from risk_engine import tier,inherent
def load(name):
    with (ROOT/'data'/name).open() as f:return list(csv.DictReader(f))
class Inventory(unittest.TestCase):
    def test_population(self):
        v=load('vendors.csv');self.assertEqual(len(v),100);self.assertEqual(sum(x['vendor_type']=='AI' for x in v),40);self.assertEqual(len({x['vendor_id'] for x in v}),100)
    def test_engagements(self):
        v=load('vendors.csv');e=load('engagements.csv');self.assertEqual(len(e),120);self.assertEqual(len({x['engagement_id'] for x in e}),120);self.assertEqual({x['vendor_id'] for x in e},{x['vendor_id'] for x in v})
        for x in v:self.assertEqual(float(x['inherent_score']),max(float(y['inherent_score']) for y in e if y['vendor_id']==x['vendor_id']))
    def test_links(self):
        e=load('engagements.csv'); a=load('ai_use_cases.csv');f=load('fourth_parties.csv');l=load('fourth_party_links.csv');self.assertEqual(len(a),48);self.assertEqual({x['engagement_id'] for x in a},{x['engagement_id'] for x in e if x['ai_in_scope']=='Yes'});self.assertTrue(all(x['engagement_id'] in {y['engagement_id'] for y in e} and x['fourth_party_id'] in {y['fourth_party_id'] for y in f} for x in l))
    def test_risk(self):
        for x in load('engagements.csv'):self.assertEqual(tier(float(x['inherent_score'])),x['inherent_tier'])
        for weights in [[25,20,15,15,10,10,5],[20,15,15,15,10,10,10,5]]:self.assertEqual(inherent([5]*len(weights),weights),100)
    def test_parents(self):
        v=load('vendors.csv');ids={x['vendor_id'] for x in v};self.assertTrue(all(not x['parent_vendor_id'] or (x['parent_vendor_id'] in ids and x['parent_vendor_id']!=x['vendor_id']) for x in v))
if __name__=='__main__':unittest.main()
