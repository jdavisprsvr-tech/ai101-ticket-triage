# Training Error Analysis

| Ticket ID | Expected | Predicted | Cause | Explanation |
|---|---|---|---|---|
| T001 | account | other | Missing keyword | The router does not recognize signed-in devices as an account issue. |
| T006 | billing | other | Unexpected wording | The customer describes an incorrect charge without using standard billing keywords. |
| T007 | billing | other | Abbreviation | The customer uses "pymt" and "acct" instead of payment and account. |
| T009 | billing | other | Ambiguous wording | The message does not specify whether the code is for a purchase or authentication. |
| T012 | technical | other | Missing keyword | The router does not recognize PDF export and missing images as technical issues. |
| T017 | technical | other | Missing keyword | The router does not recognize checkboxes unchecking as a software problem. |
| T018 | account | other | Insufficient context | "Still pending" does not provide enough information to reliably determine the category. |
| T019 | billing | other | Unexpected wording | The customer uses "want $ back" instead of refund. |


## Error Cause Summary

- Missing keyword: 3
- Unexpected wording: 2
- Abbreviation: 1
- Ambiguous or insufficient context: 2
- Rule conflict: 0

Total analyzed: 8 training misses.


## Findings

All eight tickets fell through to the default category.
The main weaknesses are missing keywords, abbreviations,
unexpected wording, and insufficient context.

Only training tickets were examined during error analysis.