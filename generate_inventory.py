from pathlib import Path
import csv
from datetime import date,timedelta
from risk_engine import tier
ROOT=Path(__file__).parent/'data'
def write(name,rows):
    with (ROOT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)
def main():
    with (ROOT/'vendors.csv').open(encoding='utf-8') as f: vendors=list(csv.DictReader(f))
    engagements=[]; cases=[]; links=[]
    providers=[dict(fourth_party_id=f'FP-{i:03}',name=f'Fictional {name}',service=name) for i,name in enumerate(['Cloud A','Cloud B','Model A','Model B','Support A','Data A'],1)]
    for i,v in enumerate(vendors,1):
        ai=v['vendor_type']=='AI'; score=int(v['inherent_score']); status=v['assessment_status']; category=v['service_category']
        v.update(parent_vendor_id={2:'VND-001',12:'VND-011',62:'VND-061'}.get(i,''), headquarters=['India','United States','Germany','Singapore'][i%4], lifecycle_status='Onboarding' if status=='Not started' else 'Active')
        for j in range(1,2+(i%5==0)):
            eid=f'ENG-{i:03}-{j:02}'; s=score if j==1 else max(0,score-15); t=tier(s); owner={'BFSI':'Finance','Healthcare':'Clinical Operations','Technology':'IT','Manufacturing':'Operations'}[v['industry']]
            completed=status in ('Completed','Overdue'); due=(date(2026,12,1) if status=='Overdue' else date(2027,1,1)+timedelta(days={'Critical':180,'High':365,'Medium':730,'Low':1095}[t])) if completed else None
            engagements.append(dict(engagement_id=eid,vendor_id=v['vendor_id'],service=category if j==1 else f'{category} - secondary service',business_owner=owner,criticality='Critical' if s>75 else 'Important' if s>50 else 'Standard',data_classification='Restricted' if s>75 else 'Confidential' if s>50 else 'Internal' if s>25 else 'Public',pii_access='Yes' if s>50 else 'No',production_access='Yes' if s>75 else 'No',processing_location=v['headquarters'],ai_in_scope='Yes' if ai else 'No',inherent_score=s,inherent_tier=t,assessment_status=status,contract_status='Pending' if status=='Not started' else 'Executed',next_review=due.isoformat() if due else '',reassessment_trigger='Material service, data or model change'))
            if ai:
                external=category not in ('Foundation model','Training data','AI infrastructure','AI consulting'); agent=category=='Agentic AI and MCP'; recruitment=category=='AI recruitment'
                cases.append(dict(use_case_id=f'AI-{len(cases)+1:03}',engagement_id=eid,purpose=category+' service',model_dependency='FP-003' if external else 'Not applicable / verify',autonomy='Action execution' if agent else 'Decision support' if recruitment else 'Assistive',human_oversight='Unverified',customer_data_training='Unknown',regulatory_classification='Pending review'))
            if i%3==0 or ai:
                fp='FP-003' if ai and external else f'FP-{1+i%2:03}'
                links.append(dict(dependency_id=f'DEP-{len(links)+1:03}',engagement_id=eid,fourth_party_id=fp,dependency_type='Model provider' if fp=='FP-003' else 'Hosting',verification_status='Unverified'))
    for name,rows in [('vendors.csv',vendors),('engagements.csv',engagements),('ai_use_cases.csv',cases),('fourth_parties.csv',providers),('fourth_party_links.csv',links)]:write(name,rows)
    from enrich_inventory import enrich
    enrich()
if __name__=='__main__':main()
