"""Original exposure guidance; evidence examples are not control certifications."""
from traditional_ira import QUESTIONS
GUIDANCE = dict(zip([q[0] for q in QUESTIONS], [
('Identify the most sensitive information the service can access, including logs, backups and support access. Rate the highest classification, not encryption strength.', ['Data classification register','Data flow diagram','Statement of work / data inventory']),
('Identify categories and scale of personal data, including employee, customer and sensitive personal information. Consider access as well as storage.', ['Personal data inventory or RoPA extract','DPIA or privacy intake','Data processing agreement / scope']),
('Measure the breadth and quantity of data exposed: records, users, departments and bulk exports. Use estimated volumes with rationale.', ['Data inventory with record counts','Data flow diagram','Service scope / volume estimate']),
('Determine the business consequences if the service becomes unavailable, before considering recovery controls. Identify affected critical services.', ['Business impact analysis (BIA)','Critical service dependency map','Business owner impact statement']),
('Determine how long the business can tolerate loss of the service before unacceptable impact. This is a business requirement, not the vendor recovery capability.', ['BIA with maximum tolerable downtime','Business continuity requirements','Service owner approved outage tolerance']),
('Identify the number and types of customers affected and the severity of service disruption or harm.', ['Customer impact analysis','Service dependency map','Customer service commitments']),
('Identify the highest permission the vendor needs, including service accounts, remote support and production administration. Rate exposure before MFA or PAM.', ['Proposed access matrix','IAM role / service account permission list','Support access scope']),
('Identify how the vendor connects to internal systems and the breadth of network or API access, before segmentation controls.', ['Network architecture','Integration / API diagram','Proposed connectivity and firewall scope']),
('Determine whether the vendor can create, alter or delete records, especially financial, customer or security records.', ['CRUD / permission matrix','Application integration design','Transaction or business process flow']),
('Identify whether the service performs or supports a regulated activity and the materiality of that activity. Do not assume certification resolves exposure.', ['Regulatory applicability assessment','Outsourcing classification','Statement of work']),
('Determine whether the engagement supports financial reporting or material ICFR processes, including data feeds and calculations.', ['SOX / ICFR scoping document','Financial reporting process map','In-scope application inventory']),
('Identify potential legal, regulatory and contractual consequences of service failure or misuse before safeguards.', ['Legal applicability review','Contractual obligations register','Business impact / liability analysis']),
('Assess availability of viable alternatives and realistic replacement times, including unique technology or market constraints.', ['Alternative supplier analysis','Market research / sourcing assessment','Business owner substitutability analysis']),
('Identify effort, dependencies, data portability and migration complexity involved in moving the service to another provider.', ['Exit or migration requirements','Integration inventory','Data portability assessment']),
('Determine how much of a business process is outsourced and whether the provider performs a critical business function.', ['Statement of work','Business process inventory','Outsourcing criticality assessment']),
('Identify the extent to which subcontractors deliver the contracted service and whether the service can function without them.', ['Subcontractor register','Service delivery architecture','Subcontracted service scope']),
('Identify the highest data classification accessible to indirect providers, including hosting, support and subprocessors.', ['Subprocessor register','End-to-end data flow diagram','Indirect processing scope / DPA']),
('Identify common providers shared by important or critical engagements and potential correlated disruption. Count dependencies and consider criticality.', ['Fourth-party dependency inventory','Concentration analysis','Critical service dependency map']),
('Identify jurisdictions where data is stored, accessed or transferred and the complexity of applicable transfer requirements. Escalate potentially restricted transfers.', ['Processing location register','Cross-border data flow diagram','Transfer applicability assessment']),
('Identify exposure to geographic disruptions such as natural hazards, regional outages or geopolitical events before resilience controls.', ['Service and facility location inventory','Geographic hazard assessment','Regional dependency map'])
]))

def pending_questions(answers):
    return [(q,d,label) for q,d,label,_ in QUESTIONS if answers.get(q) is None]

def evidence_metadata(files):
    import hashlib
    return [{'filename': f.name, 'size_bytes': f.size, 'media_type': f.type, 'sha256': hashlib.sha256(f.getvalue()).hexdigest()} for f in files]
