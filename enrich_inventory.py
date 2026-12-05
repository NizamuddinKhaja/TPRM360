import csv
from pathlib import Path
from vendor_catalog import VENDORS, FOURTH_PARTIES
ROOT=Path(__file__).parent/'data'
def read(name):
    with (ROOT/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(name,rows):
    with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def enrich():
    vendors=read('vendors.csv'); engagements=read('engagements.csv'); cases=read('ai_use_cases.csv'); providers=read('fourth_parties.csv')
    for v in vendors:
        name,service=VENDORS[v['vendor_id']]; i=int(v['vendor_id'][-3:]); owner=next(e['business_owner'] for e in engagements if e['vendor_id']==v['vendor_id']); suffix={'India':'Private Limited','United States':'Inc.','Germany':'GmbH','Singapore':'Pte. Ltd.'}[v['headquarters']]
        v.update(vendor_name=name,legal_entity_name=f'{name} {suffix}',vendor_description=f'Fictional provider of {service.lower()} for enterprise customers.',primary_service=service,business_owner=owner,relationship_manager=f'{owner} Vendor Management',annual_contract_value_usd=25000+i*3250,employee_count=50+i*17,annual_revenue_usd=1000000+i*420000,security_certification_status='Unverified')
    for e in engagements:
        service=VENDORS[e['vendor_id']][1]; secondary=e['engagement_id'].endswith('-02'); e['service']=service+(' - secondary support service' if secondary else '')
        e.update(contract_start='2026-01-01' if e['contract_status']=='Executed' else '',contract_expiry='2027-12-31' if e['contract_status']=='Executed' else '',critical_business_service=e['service'] if e['criticality']=='Critical' else 'Not confirmed',regulatory_applicability='Pending review',exit_strategy='Pending validation',substitutability='Unverified')
    em={e['engagement_id']:e for e in engagements}
    for a in cases:
        a['purpose']=em[a['engagement_id']]['service']; a['model_provider_name']=FOURTH_PARTIES.get(a['model_dependency'],('Not applicable / verify',''))[0]
    for p in providers:p['name'],p['service']=FOURTH_PARTIES[p['fourth_party_id']]
    for name,rows in [('vendors.csv',vendors),('engagements.csv',engagements),('ai_use_cases.csv',cases),('fourth_parties.csv',providers)]:write(name,rows)
if __name__=='__main__':enrich()
