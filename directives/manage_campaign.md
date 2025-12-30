# Directive: Manage Cold Email Campaign

**Goal**: Create, configure, and launch a cold email outreach campaign using Instantly.

## Inputs
- **Campaign Name**: Name for the campaign.
- **Target Audience**: Description of who we are contacting.
- **Leads List**: CSV file or list of leads (email, first name, company).
- **Email Copy**: Subject lines and body text (optional, can be generated).

## Steps

1.  **Preparation**
    - Ensure `INSTANTLY_API_KEY` is set in `.env`.
    - Validate leads list format (must have 'email' column).

2.  **Create Campaign**
    - Run python script:
    ```python
    from execution.instantly_api import create_campaign
    campaign = create_campaign(name="[Campaign Name]")
    print(f"Created campaign ID: {campaign['id']}")
    ```

3.  **Upload Leads**
    - If leads are provided, add them to the campaign:
    ```python
    from execution.instantly_api import add_leads
    # Load leads from source
    leads = [...] 
    add_leads(campaign_id=campaign['id'], leads=leads)
    ```

4.  **Launch**
    - Once configured (accounts connected, schedule set - usually done in UI for now, but can be automated later), activate:
    ```python
    from execution.instantly_api import update_campaign_status
    update_campaign_status(campaign['id'], 'activate')
    ```

## Output
- Active campaign in Instantly dashboard.
- Confirmation message with Campaign ID.
