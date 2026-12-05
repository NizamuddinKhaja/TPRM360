# Synthetic names and services; not representations of actual companies.
CATALOG = '''NimbusCore Technologies|Enterprise cloud hosting
StratosGrid Cloud|Infrastructure as a Service
TerraVault Infrastructure|Data center services
HorizonStack Systems|Hybrid cloud management
AtlasCompute Solutions|Enterprise compute infrastructure
SkyBridge Networks|Cloud networking
VertexCloud Services|Platform as a Service
IronPeak Infrastructure|Dedicated server hosting
CoreSphere Technologies|Container orchestration
NovaScale Computing|Disaster recovery infrastructure
NexusFlow Software|Customer relationship management
AcumenWorks Technologies|Enterprise resource planning
ElevateDesk Solutions|IT service management
SyncBridge Software|Enterprise collaboration
Meridian Analytics|Business intelligence
ContractSphere Systems|Contract lifecycle management
ProjectVista Technologies|Project management
DocuFort Solutions|Document management
ControlAxis Software|GRC platform
ProcureEdge Systems|Procurement management
SentinelForge Security|Managed SOC
CyberHarbor Technologies|Managed detection and response
IronShield Cyber Defense|Endpoint security
RedVector Security|Penetration testing
SecureAxis Consulting|Vulnerability management
TrustLayer Identity|Identity and access management
DefendCore Technologies|Network security management
Resiliant Systems|Managed IT infrastructure
FinovaPay Technologies|Payment processing
CrestLedger Financial|Financial reconciliation
ClearBridge Payments|Payment gateway
VerityCredit Solutions|Credit verification
CapitalAxis Services|Treasury management
MedixSphere Technologies|Electronic health records
VitalBridge Health|Healthcare data processing
CareNexus Systems|Patient management
ClinicalAxis Solutions|Clinical information systems
HealthVault Services|Healthcare records storage
CrestPoint Advisory|Management consulting
Veridian Assurance|Independent audit services
SterlingBridge Consulting|Regulatory consulting
SummitLex Advisory|Legal services
IntegraPoint Partners|Technology consulting
TalentCore Solutions|Recruitment services
PayrollVista Technologies|Payroll processing
PeopleAxis Systems|Human resource management
VerifyBridge Services|Background verification
WorkforceSphere|Workforce management
SignalBridge Communications|Enterprise telecommunications
FiberAxis Networks|Internet connectivity
ConnectPeak Technologies|Unified communications
GlobalWave Networks|WAN connectivity
ProcessVista Services|Business process outsourcing
ServiceNexus Global|Customer support outsourcing
OperationsBridge Solutions|Back-office operations
ResolveAxis Services|Technical support
FortisGate Security|Physical security
FacilitySphere Services|Facility management
SafeGrid Technologies|CCTV and surveillance management
InfraGuard Solutions|Building access management
Cognivia AI Labs|Large language models
NeuralForge Intelligence|Foundation model APIs
QuantumMind AI|Multimodal AI models
SynapseCore Research|Enterprise language models
VectorMind Technologies|Embedding and reasoning models
NeuroAssist AI|Enterprise AI assistant
PromptSphere Technologies|Generative content creation
Synthora Intelligence|AI document generation
LinguaForge AI|Language translation
CreativeNeuron Labs|Generative image and media
CodeVista AI|AI coding assistant
InsightPilot AI|AI-powered analytics
KnowledgeNova AI|Enterprise knowledge assistant
SalesNeuron Technologies|AI-enabled CRM
RiskPilot Intelligence|AI-driven risk analytics
SecureMind Analytics|AI cybersecurity detection
SupportIQ Technologies|AI customer support
Predictiva Systems|Predictive analytics
FinanceNeuron AI|Financial intelligence
ClinicalMind Technologies|AI clinical decision support
ContractIQ Intelligence|AI contract analysis
AgentSphere AI|Autonomous enterprise agents
NexusAgent Technologies|MCP connector orchestration
AutonomousBridge AI|Workflow automation agents
ToolMind Intelligence|AI tool execution platform
Orchestrix AI|Multi-agent orchestration
TensorGrid Computing|GPU infrastructure
NeuralStack Cloud|AI model hosting
InferenceCore Technologies|Model inference services
ModelVault Infrastructure|AI model storage and deployment
DataNeuron Solutions|AI training datasets
LabelSphere Intelligence|Data annotation
SynthData Labs|Synthetic data generation
TalentMind AI|AI candidate screening
HireNeuron Technologies|Automated recruitment
CreditMind Intelligence|AI credit decision-making
DecisionSphere AI|Automated decision support
ResponsibleAI Partners|AI governance consulting
ModelAssure Technologies|AI model validation
AlgorithmBridge Consulting|Custom AI development'''
VENDORS={f'VND-{i:03}':tuple(line.split('|')) for i,line in enumerate(CATALOG.splitlines(),1)}
FOURTH_PARTIES={f'FP-{i:03}':tuple(line.split('|')) for i,line in enumerate('''HyperGrid Infrastructure|Global cloud infrastructure
OmniCompute Cloud|Cloud computing services
ApexNeuron Research|Foundation model services
DeepVector Intelligence|LLM inference services
DataHarvest Technologies|Data processing and annotation
TrustBridge Operations|Subcontracted support services'''.splitlines(),1)}
