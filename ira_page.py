import streamlit as st
import json
from datetime import datetime, timezone
from traditional_ira import QUESTIONS, WEIGHTS, assess

def render(df,eng):
    st.title('Traditional inherent risk assessment')
    st.info('Illustrative methodology. Assess the service exposure before controls. Results are session-only and do not overwrite seeded inventory scores.')
    eligible=eng[eng.ai_in_scope=='No'].merge(df[['vendor_id','vendor_name','vendor_type']],on='vendor_id')
    eligible=eligible[eligible.vendor_type=='Traditional']
    vid=st.selectbox('Vendor',eligible.vendor_id.unique(),format_func=lambda x:x+' | '+eligible.loc[eligible.vendor_id==x,'vendor_name'].iloc[0])
    subset=eligible[eligible.vendor_id==vid]
    eid=st.selectbox('Engagement',subset.engagement_id.tolist(),format_func=lambda x:x+' | '+subset.loc[subset.engagement_id==x,'service'].iloc[0])
    record=subset[subset.engagement_id==eid].iloc[0]
    st.write('Business owner:',record.business_owner)
    st.write('Seeded risk tier (reference only):',record.inherent_tier)
    answers={}; notes={}
    st.caption('Select Unknown if evidence is missing. Unknown responses prevent a final score. Ratings measure exposure, not control strength.')
    for d,w in WEIGHTS.items():
        st.subheader(f'{d} ({w}%)')
        for q,domain,label,options in QUESTIONS:
            if domain!=d: continue
            answers[q]=st.selectbox(f'{q} – {label}',[None,0,1,2,3,4,5],format_func=lambda v,opts=options:'Unknown / not assessed' if v is None else f'{v} – {opts[v]}',key=f'ira-{eid}-{q}')
            notes[q]=st.text_input('Basis / evidence reference (synthetic only)',key=f'note-{eid}-{q}')
    if any(v is None for v in answers.values()):
        st.warning(f'{sum(v is None for v in answers.values())} unanswered or unknown questions. Resolve before scoring.')
        return
    result=assess(answers)
    c1,c2,c3=st.columns(3)
    c1.metric('Calculated inherent score',f"{result['score']:.2f}/100")
    c2.metric('Calculated tier',result['calculated_tier'])
    c3.metric('Final inherent tier',result['final_tier'])
    if result['triggers']: st.warning('Mandatory escalation: '+'; '.join(result['triggers']))
    st.write('Domain ratings (0–5)',result['domains'])
    st.write('Next step:',{'Low':'Baseline due diligence','Medium':'Targeted due diligence','High':'Enhanced due diligence and risk review','Critical':'Enhanced due diligence and specialist escalation'}[result['final_tier']])
    report={'methodology':'Traditional IRA v1.0','assessment_timestamp':datetime.now(timezone.utc).isoformat(),'vendor_id':vid,'vendor_name':record.vendor_name,'engagement_id':eid,'service':record.service,'answers':[{'id':q,'question':label,'rating':answers[q],'response':opts[answers[q]],'basis':notes[q]} for q,d,label,opts in QUESTIONS],**result,'status':'Preliminary inherent assessment; not onboarding approval'}
    st.download_button('Download assessment report (JSON)',json.dumps(report,indent=2,ensure_ascii=False),'IRA-'+eid+'.json','application/json')
