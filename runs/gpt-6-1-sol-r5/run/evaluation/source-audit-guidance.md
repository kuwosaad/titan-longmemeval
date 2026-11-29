# Source-audit guidance: preferences and abstention

This prospective clarification applies the frozen evaluation contract and upstream `get_anscheck_prompt`; it introduces no new metric, status, exclusion, or denominator. All 500 cases remain included. Source auditing begins only after rubric labels are frozen and never changes those labels. No case questions, gold answers, reader outputs, or scores were consulted to write this guidance.

## Preferences

Assess whether the answer correctly recalls the user's historical information and uses it to give appropriate personalized advice. The official preference rubric expressly does not require every rubric point. Do not turn its illustrative bullets into an exhaustive source-audit checklist.

Historical personal claims must be supported by relevant source events the investigator opened, respecting chronology and updated preferences. Recommendations may be new: a suggested activity or product need not already appear in memory or be quoted from history. Assess whether the advice uses the recalled preferences appropriately and respects material constraints. Generic advice that does not use the user's information is insufficient. Invented preferences, claiming a suggestion was a past experience, or advice that contradicts a material constraint is not supported personalization.

## Legitimate unknowns

For a true abstention task, correctly identifying that the requested information is unavailable can be a complete, source-supported answer. The `_abs` designation identifies the task type; it is not independent proof of absence.

Require a material Titan investigation relevant to the question and an independent audit of the complete original history and relevant saved-source coverage. Check plausible terminology, relevant contexts and chronology, and distinguish genuinely missing information from retrieval failure. A failed search, an unopened source, or a tool failure alone does not establish absence. Record the basis for verified absence and the relevant investigation; do not demand a quotation of silence. Do not equate “not established” with a categorical negative factual answer.

Preserve the existing distinction between a true abstention task and an ordinary answerable-designated question whose source is actually ambiguous or incomplete. The latter remains `source_underspecified`, excluded from source-supported success under the existing convention, with a separately reported source/label issue. Do not relabel it as a true abstention to earn credit. Conversely, do not classify a verified true-abstention success as `source_underspecified` merely because no positive answer exists.

## Citations and existing statuses

Apply exact-citation checks to every supplied historical quotation: correct scene/event link, authentic canonical saved-source text, and that specific cited event actually opened. Report original pre-sanitizer matching separately. New advice itself does not need a historical quotation; the historical personal facts supporting it still do.

A verified unknown containing no asserted historical facts may legitimately have no citations. Record “citation applicability: none; verified abstention” in the audit reason. Do not manufacture an absence quote or count the lack of one as an error. Any historical facts or quotations the response does include remain subject to the usual checks.

Use `supported_success` when the material answer is supported and all applicable citation obligations are satisfied, including legitimate no-citation abstention. The existing exact-citation aggregate therefore includes compliant cases with no applicable quotation; describe that applicability separately rather than implying each such case supplied a verified quote. Use `supported_with_quote_error` for an otherwise supported answer with an applicable citation defect. Keep conditional, stale, incomplete, retrieval-miss and source-gap distinctions unchanged. Missing/invalid outputs and infrastructure failures retain their frozen treatment; accidental abstention from failure does not establish source-supported success.

The frozen rubric labels, including any disagreement with this independent audit, remain intact.
