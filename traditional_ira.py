"""Version 1.0 illustrative exposure assessment, independent of controls."""
from risk_engine import tier
WEIGHTS={'Data security':25,'Business criticality':20,'System access':15,'Regulatory exposure':15,'Operational dependency':10,'Fourth parties':10,'Geographic risk':5}
# Each question has explicit anchors at 0, 1, 2, 3, 4, 5.
QUESTIONS=[
('Q01','Data security','Highest data classification',['None','Public','Internal','Confidential','Restricted','Highly sensitive restricted data']),
('Q02','Data security','Personal data exposure',['None','Business contacts only','Limited ordinary PII','Large ordinary PII','Sensitive PII','Large sensitive PII']),
('Q03','Data security','Data volume and scope',['None','Minimal','Small department','Multiple departments','Enterprise-wide','Bulk customer records']),
('Q04','Business criticality','Impact of service outage',['None','Negligible','Minor','Material department disruption','Major business disruption','Critical business service failure']),
('Q05','Business criticality','Maximum tolerable outage',['No dependency','Over 30 days','8–30 days','2–7 days','4–48 hours','Under 4 hours']),
('Q06','Business criticality','Impact on customers',['None','Negligible','Limited','Material','Major','Severe widespread impact']),
('Q07','System access','Highest system privilege',['None','Public only','Nonproduction read','Nonproduction write','Production read','Production privileged write/admin']),
('Q08','System access','Network connectivity',['None','Public website','Isolated portal','Limited API','Private network integration','Broad internal network connectivity']),
('Q09','System access','Ability to change business records',['None','Public content only','Test records','Limited internal records','Production business records','Critical financial or security records']),
('Q10','Regulatory exposure','Sensitivity of regulated activity',['None','General business','Limited contractual obligations','Personal data obligations','Sector-specific regulated activity','Critical regulated outsourced activity']),
('Q11','Regulatory exposure','Financial reporting dependency',['None','Incidental','Indirect','Supports reporting','Material reporting process','Critical financial reporting system']),
('Q12','Regulatory exposure','Potential legal consequences',['None','Negligible','Limited contractual impact','Material contractual impact','Significant regulatory exposure','Severe regulatory or legal exposure']),
('Q13','Operational dependency','Availability of substitutes',['No dependency','Many immediate alternatives','Alternatives within days','Alternatives within weeks','Alternatives within months','No practical substitute']),
('Q14','Operational dependency','Transition complexity',['None','Trivial','Simple','Moderate','Complex migration','Major business transformation']),
('Q15','Operational dependency','Scope of process outsourcing',['None','Minor task','Limited activity','Whole noncritical process','Major process','Critical business process']),
('Q16','Fourth parties','Subcontractor reliance',['None','Incidental','Limited support','Material support','Core service dependency','Critical service dependency']),
('Q17','Fourth parties','Indirect data exposure',['None','Public','Internal','Confidential','Restricted','Highly sensitive restricted data']),
('Q18','Fourth parties','Shared provider concentration',['None','Minimal','Limited','Multiple services','Many important services','Multiple critical services']),
('Q19','Geographic risk','Cross-border processing complexity',['None','Single approved jurisdiction','Few approved locations','Multiple jurisdictions','Material transfer complexity','Potentially restricted transfers']),
('Q20','Geographic risk','Geographic disruption exposure',['None','Negligible','Limited','Moderate','High','Severe'])]
RULES={'Q04':('Critical','Critical business service failure'),'Q07':('Critical','Privileged production access'),'Q15':('Critical','Critical business process outsourcing'),'Q02':('High','Large sensitive personal data exposure'),'Q19':('High','Potentially restricted cross-border transfers; specialist review required')}
ORDER=['Low','Medium','High','Critical']
def assess(answers):
    if set(answers)!={q[0] for q in QUESTIONS}: raise ValueError('All 20 questions required')
    if any(type(v) is not int or not 0<=v<=5 for v in answers.values()): raise ValueError('Resolve unknowns before scoring; use integer 0–5')
    domains={d:sum(answers[q[0]] for q in QUESTIONS if q[1]==d)/sum(q[1]==d for q in QUESTIONS) for d in WEIGHTS}
    score=round(sum(domains[d]*w/5 for d,w in WEIGHTS.items()),2)
    calculated=tier(score); final=calculated; triggers=[]
    for q,(floor,reason) in RULES.items():
        if answers[q]==5:
            triggers.append(reason)
            final=ORDER[max(ORDER.index(final),ORDER.index(floor))]
    return {'score':score,'calculated_tier':calculated,'final_tier':final,'triggers':triggers,'domains':{d:round(v,2) for d,v in domains.items()}}
