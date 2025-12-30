# Directive: Optimize Campaign

**Goal**: Improve performance of a campaign that is missing its KPIs.

## Inputs
- **Campaign ID**
- **Current Metrics** (from Review phase)
- **Issue Diagnosis** (e.g., "Low Open Rate" or "Low Reply Rate")

## Strategies

### Scenario A: Low Open Rate (< 50%)
- **Problem**: Subject line is not compelling or deliverability issues.
- **Action**:
    1.  Check bounce rate (if high, stop and clean list).
    2.  Generate 3 new subject line checks.
    3.  Update campaign with new A/B test subject lines.

### Scenario B: Low Reply Rate (< 5%)
- **Problem**: Offer or body copy is not resonating.
- **Action**:
    1.  Review email body for clarity and CTA.
    2.  Shorten the email.
    3.  Add a more direct question.

## Execution
- **Pause Campaign** (Optional, if widely failing)
  ```python
  from execution.instantly_api import update_campaign_status
  update_campaign_status(campaign_id, 'pause')
  ```
- **Update Content** (Currently manual or require advanced API usage for sequencing, placeholder for V2)
- **Restart**
