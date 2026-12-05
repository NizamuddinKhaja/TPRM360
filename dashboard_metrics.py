"""Live inventory counts from the loaded synthetic data tables."""
def inventory_metrics(vendors, engagements, ai, fourth_parties, links):
    return {
        'Total vendors': int(vendors.vendor_id.nunique()),
        'Traditional vendors': int(vendors.loc[vendors.vendor_type == 'Traditional', 'vendor_id'].nunique()),
        'AI vendors': int(vendors.loc[vendors.vendor_type == 'AI', 'vendor_id'].nunique()),
        'Critical inherent risk': int(vendors.loc[vendors.inherent_tier == 'Critical', 'vendor_id'].nunique()),
        'Total engagements': int(engagements.engagement_id.nunique()),
        'AI use cases': int(ai.use_case_id.nunique()),
        'Fourth-party organizations': int(fourth_parties.fourth_party_id.nunique()),
        'Fourth-party dependency links': int(links.dependency_id.nunique()),
    }
