# Transfer exercise: triaging maintenance requests

A fictional property-maintenance operator receives 6,000 requests per month. Its reporting tags 30% as standard. A team estimates that a standard request takes six minutes to triage manually, while reviewing an AI draft would take three minutes. The tags have not been independently audited. No real-data processing or automated action is approved.

Examples include public opening hours, a routine service request, a possible gas leak, a request to change payment details, and an unclear fault where the customer has not provided enough information. There are no measured quality or rework data.

In your own words, without coach hints:

- Calculate the conditional maximum monthly time avoided if all standard-tagged requests were suitable, then recalculate if only half qualify. Explain why neither result proves savings.
- Identify which examples might be suitable for a read-only drafting exercise and which require human escalation or clarification.
- Design a bounded synthetic test: what to measure, who reviews it, and when to stop.
- Recommend what can proceed, what is premature, the uncertainty that could change the answer and who would need to approve a real-data pilot.
