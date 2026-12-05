from test_inventory import load
import unittest
from vendor_catalog import VENDORS, FOURTH_PARTIES
class Catalog(unittest.TestCase):
    def test_names(self):
        v=load('vendors.csv');self.assertEqual(len(VENDORS),100);self.assertEqual(len({x['vendor_name'] for x in v}),100)
        for x in v:self.assertEqual((x['vendor_name'],x['primary_service']),VENDORS[x['vendor_id']]);self.assertTrue(x['legal_entity_name'] and x['vendor_description'])
        for x in load('fourth_parties.csv'):self.assertEqual((x['name'],x['service']),FOURTH_PARTIES[x['fourth_party_id']])
    def test_services(self):
        for e in load('engagements.csv'):self.assertTrue(e['service'].startswith(VENDORS[e['vendor_id']][1]))
        for a in load('ai_use_cases.csv'):
            if a['model_dependency'] in FOURTH_PARTIES:self.assertEqual(a['model_provider_name'],FOURTH_PARTIES[a['model_dependency']][0])
