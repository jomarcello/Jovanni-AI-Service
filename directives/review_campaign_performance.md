# Directive: Review Campaign Performance

**Goal**: Analyze performance metrics of running campaigns to identify issues or success.

## Inputs
- **Campaign ID** (optional, defaults to all active).
- **Timeframe** (optional, e.g., "last 7 days").

## KPIs
- **Open Rate**: Target > 50%
- **Reply Rate**: Target > 5%
- **Bounce Rate**: Alert if > 2%

## Steps

1.  **Fetch Data**
    - Use `execution.instantly_api.list_campaigns` to get IDs if not provided.
    - Use `execution.instantly_api.get_analytics(campaign_id)` for each campaign.

2.  **Analyze**
    - Compare current metrics against KPIs.
    - **Green**: Metrics above target.
    - **Yellow**: Metrics slightly below target (within 10%).
    - **Red**: Metrics significantly below target.

3.  **Report**
    - Generate a summary report.
    - If **Red**, trigger "Optimize Campaign" directive.

## Example Script Usage
```python
from execution.instantly_api import list_campaigns, get_analytics

campaigns = list_campaigns()
for c in campaigns:
    stats = get_analytics(c['id'])
    print(f"Campaign: {c['name']} | Opens: {stats.get('open_rate')}%")
```
