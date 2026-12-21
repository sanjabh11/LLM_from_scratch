# Campaign Template

Use this template when filling campaigns 2-5 in `scripts/campaigns.py`.

## Required fields

- `campaign_id`: String `"1"` to `"5"`
- `name`: Human-readable campaign name
- `priority`: `HIGHEST`, `HIGH`, or `MEDIUM`
- `search_query`: LinkedIn-focused boolean query with geography/sector constraints
- `connection_templates`: 2-3 templates, each <= 250 characters
- `followup_templates`: 2 templates (A/B)
- `forbidden_claims`: Claims that must never appear
- `tone`: Campaign-specific tone guidance
- `is_placeholder`: `False` when ready to run

## Quality rules

- Keep every claim verifiable.
- Avoid implying endorsement, traction, or feature maturity that is not true.
- Keep connection requests lightweight and feedback-oriented.
- Use campaign language that fits the audience (for example, co-design language for Indigenous partnerships).
