import streamlit as st
import json
from datetime import datetime, timezone
from traditional_ira import QUESTIONS, WEIGHTS, assess
from ira_guidance import GUIDANCE, pending_questions, evidence_metadata

def render(df,eng):
    st.title('Traditional inherent risk assessment')
    st.info('Illustrative methodology. Assess service exposure before controls. Results are session-only and do not overwrite seeded inventory scores.')
    eligible=eng[eng.ai_in_scope=='No'].merge(df[['vendor_id','vendor_name','vendor_type']],on='vendor_id')
    eligible=eligible[eligible.vendor_type=='Traditional']
    vid=st.selectbox('Vendor',eligible.vendor_id.unique(),format_func=lambda x:x+' | '+eligible.loc[eligible.vendor_id==x,'vendor_name'].iloc[0])
    subset=eligible[eligible.vendor_id==vid]
    eid=st.selectbox('Engagement',subset.engagement_id.tolist(),format_func=lambda x:x+' | '+subset.loc[subset.engagement_id==x,'service'].iloc[0])
    record=subset[subset.engagement_id==eid].iloc[0]
    st.write('Business owner:',record.business_owner)
    st.write('Seeded risk tier (reference only):',record.inherent_tier)
    answers={}; notes={}; evidence={}
    st.caption('Unknown responses block final scoring. Zero means confirmed no exposure. Ratings measure exposure, not control strength.')
    st.warning('Public portfolio demo: upload ONLY fictional or sanitized sample evidence. Do not upload confidential, personal or employer documents. Files are held temporarily in the session; no permanent evidence repository or malware scanning is provided.')
    summary=st.container()
    for d,w in WEIGHTS.items():
        st.subheader(f'{d} ({w}%)')
        for q,domain,label,options in QUESTIONS:
            if domain!=d: continue
            essence, required=GUIDANCE[q]
            help_text=essence+'\n\nSuggested evidence:\n'+'\n'.join('- '+item for item in required)
            with st.container(border=True):
                status=st.empty()
                answers[q]=st.selectbox(f'{q} – {label}',[None,0,1,2,3,4,5],format_func=lambda v,opts=options:'Unknown / not assessed' if v is None else f'{v} – {opts[v]}',key=f'ira-{eid}-{q}',help=help_text)
                if answers[q] is None: status.error(f'{q} — ACTION REQUIRED: unanswered / unknown')
                else: status.success(f'{q} — Answered')
                with st.expander(f'{q} – Assessment guidance and evidence'):
                    st.markdown('**What this question captures**')
                    st.write(essence)
                    st.markdown('**Suggested evidence to upload or reference**')
                    for item in required: st.markdown('- '+item)
                notes[q]=st.text_input('Basis / evidence reference (synthetic only)',key=f'note-{eid}-{q}')
                files=st.file_uploader(f'{q} – Upload sample evidence (optional)',type=['pdf','png','jpg','jpeg','txt','csv','docx','xlsx'],accept_multiple_files=True,key=f'evidence-{eid}-{q}',help='Use fictional or sanitized samples only. Uploads are temporary and are not independently validated.')
                evidence[q]=evidence_metadata(files)
                st.caption(f'{len(files)} attachment(s) • '+('Evidence attached; not validated' if files else 'No attachment'))
    pending=pending_questions(answers)
    with summary:
        st.subheader('Assessment completion')
        st.progress((len(QUESTIONS)-len(pending))/len(QUESTIONS),text=f'{len(QUESTIONS)-len(pending)} of {len(QUESTIONS)} questions answered')
        st.caption(f'{sum(bool(x) for x in evidence.values())} of 20 questions have attachments; evidence is not validated.')
        if pending:
            st.error(f'{len(pending)} unanswered or unknown question(s). Resolve the following before scoring:')
            for q,d,label in pending: st.markdown(f'- **{q} – {label}** ({d})')
        else: st.success('All 20 questions answered. Risk calculation available below.')
    if pending:
        st.warning('Final scoring blocked. Outstanding: '+', '.join(f'{q} – {label}' for q,d,label in pending))
        return
    result=assess(answers)
    c1,c2,c3=st.columns(3)
    c1.metric('Calculated inherent score',f"{result['score']:.2f}/100")
    c2.metric('Calculated tier',result['calculated_tier'])
    c3.metric('Final inherent tier',result['final_tier'])
    if result['triggers']: st.warning('Mandatory escalation: '+'; '.join(result['triggers']))
    st.write('Domain ratings (0–5)',result['domains'])
    st.write('Next step:',{'Low':'Baseline due diligence','Medium':'Targeted due diligence','High':'Enhanced due diligence and risk review','Critical':'Enhanced due diligence and specialist escalation'}[result['final_tier']])
    report={'methodology':'Traditional IRA v1.0','application_version':'v0.3.1','assessment_timestamp':datetime.now(timezone.utc).isoformat(),'vendor_id':vid,'vendor_name':record.vendor_name,'engagement_id':eid,'service':record.service,'answers':[{'id':q,'question':label,'rating':answers[q],'response':opts[answers[q]],'basis':notes[q],'suggested_evidence':GUIDANCE[q][1],'evidence_attachments':evidence[q],'evidence_status':'Attached – unvalidated' if evidence[q] else 'Referenced – unvalidated' if notes[q].strip() else 'Not provided'} for q,d,label,opts in QUESTIONS],**result,'status':'Preliminary inherent assessment; not onboarding approval','evidence_notice':'Attachment metadata only; file contents are not included or permanently stored.'}
    st.download_button('Download assessment report (JSON)',json.dumps(report,indent=2,ensure_ascii=False),'IRA-'+eid+'.json','application/json')
