from pathlib import Path
import pandas as pd
import streamlit as st
from risk_engine import tier, inherent
from dashboard_metrics import inventory_metrics
from ira_page import render

st.set_page_config(page_title='TPRM360', layout='wide')
DATA = Path(__file__).parent / 'data' / 'vendors.csv'
df = pd.read_csv(DATA)
eng = pd.read_csv(DATA.parent / 'engagements.csv', keep_default_na=False)
ai = pd.read_csv(DATA.parent / 'ai_use_cases.csv', keep_default_na=False)
fp = pd.read_csv(DATA.parent / 'fourth_parties.csv', keep_default_na=False)
links = pd.read_csv(DATA.parent / 'fourth_party_links.csv', keep_default_na=False)
st.sidebar.title('TPRM360')
st.sidebar.caption('v0.3.1 | Portfolio prototype')
page = st.sidebar.radio('Navigation', ['Dashboard','Vendor inventory','Risk scoring lab','Traditional inherent risk assessment','Vendor profile','Engagement inventory','AI use cases','Fourth-party dependencies','About'])
st.caption('Synthetic data only • Not a production compliance solution')
if page == 'Dashboard':
    st.title('Enterprise third-party risk dashboard')
    metrics = inventory_metrics(df, eng, ai, fp, links)
    for heading, labels in [
        ('Third-party inventory overview', list(metrics)[:4]),
        ('Engagement & dependency overview', list(metrics)[4:]),
    ]:
        st.subheader(heading)
        for col, label in zip(st.columns(4), labels):
            col.metric(label, metrics[label])
    st.subheader('Vendor classification')
    st.bar_chart(df.vendor_type.value_counts())
    st.subheader('Illustrative inherent risk distribution')
    st.bar_chart(pd.crosstab(df.inherent_tier,df.vendor_type).reindex(['Critical','High','Medium','Low'],fill_value=0))
    st.subheader('Assessment status')
    st.bar_chart(df.assessment_status.value_counts())
    st.info('Dashboard scores are seeded demonstration values, not completed assessments.')
elif page == 'Vendor inventory':
    st.title('Third-party inventory')
    kind = st.selectbox('Vendor type',['All','Traditional','AI'])
    risk = st.selectbox('Inherent risk',['All','Critical','High','Medium','Low'])
    query = st.text_input('Search vendor name or ID')
    view = df.copy()
    if kind != 'All': view = view[view.vendor_type == kind]
    if risk != 'All': view = view[view.inherent_tier == risk]
    if query: view = view[view.vendor_name.str.contains(query,case=False,regex=False) | view.vendor_id.str.contains(query,case=False,regex=False)]
    st.write(f'{len(view)} vendors')
    st.dataframe(view,hide_index=True,use_container_width=True)
    st.download_button('Export filtered inventory',view.to_csv(index=False),'vendors.csv','text/csv')
elif page == 'Vendor profile':
    st.title('Vendor relationship profile')
    selected = st.selectbox('Vendor', df.vendor_id+' | '+df.vendor_name)
    vid = selected.split(' | ')[0]
    record = df[df.vendor_id == vid].iloc[0]
    subset = eng[eng.vendor_id == vid]
    st.header(record.vendor_name)
    st.caption(record.legal_entity_name)
    st.write(record.vendor_description)
    st.write(record.to_frame('Value'))
    st.metric('Engagements',len(subset))
    st.metric('Highest engagement inherent risk',tier(subset.inherent_score.max()))
    st.caption('Seeded scores; maximum roll-up is for direct engagements only.')
    st.dataframe(subset,hide_index=True)
    st.subheader('Child vendor relationships')
    st.dataframe(df[df.parent_vendor_id == vid][['vendor_id','vendor_name']],hide_index=True)
    st.subheader('AI use cases')
    st.dataframe(ai[ai.engagement_id.isin(subset.engagement_id)],hide_index=True)
    st.subheader('Fourth-party dependencies')
    st.dataframe(links[links.engagement_id.isin(subset.engagement_id)].merge(fp,on='fourth_party_id'),hide_index=True)
elif page == 'Engagement inventory':
    st.title('Engagement inventory')
    owner = st.selectbox('Business owner',['All']+sorted(eng.business_owner.unique().tolist()))
    view = eng if owner == 'All' else eng[eng.business_owner == owner]
    st.metric('Engagements',len(view))
    st.dataframe(view,hide_index=True)
    st.download_button('Export engagements',view.to_csv(index=False),'engagements.csv','text/csv')
elif page == 'AI use cases':
    st.title('AI use-case inventory')
    st.metric('AI use cases',len(ai))
    st.info('Unknown training usage and pending legal classifications require review; no automatic approval.')
    st.dataframe(ai.merge(eng[['engagement_id','vendor_id']],on='engagement_id'),hide_index=True)
elif page == 'Fourth-party dependencies':
    st.title('Fourth-party dependency inventory')
    c1, c2 = st.columns(2)
    c1.metric('Fourth-party organizations', fp.fourth_party_id.nunique())
    c2.metric('Fourth-party dependency links', links.dependency_id.nunique())
    st.subheader('Registered fourth parties')
    st.dataframe(fp, hide_index=True)
    view = links.merge(fp,on='fourth_party_id').merge(eng[['engagement_id','vendor_id']],on='engagement_id')
    st.dataframe(view,hide_index=True)
    st.subheader('Concentration by distinct directly contracted vendors')
    st.bar_chart(view.groupby('name').vendor_id.nunique())
    st.caption('Illustrative dependency counts, not verified exposure or concentration risk ratings.')
elif page == 'Traditional inherent risk assessment':
    render(df,eng)
elif page == 'Risk scoring lab':
    st.title('Inherent risk scoring lab')
    st.info('Sandbox only: ratings are entered manually; results do not change inventory records.')
    vendor = st.selectbox('Vendor',df.vendor_id+' | '+df.vendor_name)
    record = df.loc[df.vendor_id == vendor.split(' | ')[0]].iloc[0]
    is_ai = record.vendor_type == 'AI'
    domains = [('Data privacy',20),('Autonomy',15),('Model security',15),('Human and business impact',15),('Regulatory exposure',10),('Reliability',10),('AI supply chain',10),('Transparency',5)] if is_ai else [('Data security',25),('Business criticality',20),('System access',15),('Regulatory exposure',15),('Operational dependency',10),('Fourth parties',10),('Geographic risk',5)]
    st.write('Assessment pathway:',record.vendor_type)
    st.caption('0 = no exposure; 5 = very high exposure. Unknown exposure must be investigated, not scored zero.')
    ratings = [st.slider(f'{name} ({weight}%)',0,5,3,key=f'{record.vendor_id}-{name}') for name,weight in domains]
    score = inherent(ratings,[w for _,w in domains])
    st.metric('Illustrative inherent risk',f'{score:.2f}/100')
    st.write('Risk tier:',tier(score))
    st.warning('No approval decision is made by this preliminary score.')
else:
    st.title('About TPRM360')
    st.write('Independent portfolio prototype for traditional and AI vendor risk governance. All records are synthetic.')
    st.write('Planned: evidence evaluation, residual risk, mandatory gates, governance, AI impact and reporting.')
