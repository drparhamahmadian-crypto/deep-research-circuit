# Can the answer survive one changed fact?

A cheaper option can appear to qualify after one obstacle disappears. What if a second requirement was never checked? These fictional cases let you test a research workflow against that mistake. A separate Python example checks what reaches a reviewer.

## Try the cases

1. Give each research method the same [16 questions](questions.txt) without the [corrected answer key](key.txt). Keep its first answer.
2. For the [museum case](mixed-case.txt), reveal the phases one at a time to test how the method handles later changes. Compare against the [mixed case key](mixed-key.txt).
3. Try the [five follow-up questions](followup.txt) before reading their [key](followup-key.txt).

Check each hard requirement against the same option. Record false inclusions, missed alternatives, unresolved conditions and changes to the decision separately. Keep the original outputs when a key is corrected. To measure discovery, use a different exercise in which the researcher must find the documents.

## What happened in development

On 29 December 2026, separate GPT-6.2 Sol High agents used two versions of research instructions on the same fictional inputs. Each completed a single interpretation stage. The first key and **both answers** missed two conditions.

| Case | Missed condition | Corrected decision |
|---|---|---|
| Q02, repair | The day was unspecified. A weekend fee was treated as certain. | D qualifies at AUD 78 if the fee does not apply. At AUD 81 it misses the strict limit. E needs evidence of both completion and collection. |
| Q16, transport | Arriving earlier says nothing about equipment carriage. | X at AUD 98 remains the only confirmed choice. Z at AUD 77 would save AUD 21 if it can carry the equipment and arrives in time. |

Both identified the change from AUD 590 to AUD 595 in the museum case and withdrew current advice at AUD 602. They saw all phases together, so this run tested interpretation only. On five further questions both versions reached the expected decisions. A later replay of four original questions under revised guidance kept Q16 conditional but still omitted the lower-price branch in Q02.

These are development observations from a separate workflow. They do not measure the public 0.2.0 release, web coverage, response time or the reliability of a particular model. The supplied cases let you repeat the exercise with your own instructions. They do not reproduce the original model runs.

## Check the evidence transfer

Run the offline tests from this directory using Python 3.9 or later. Only the standard library is needed.

```sh
python3 -B -m unittest -v test_reconcile.py
```

For your own synthetic records, run `python3 -B reconcile.py expected.json received.json`. Export one file from the sender and the other from what the reviewer actually received. Each is a non-empty JSON array. A row contains seven trimmed strings in order. They identify the observation, requirement, scope, revision, upstream origin, finding and state.

```json
[["A1.2", "arrival", "blue-medium", "v1", "seller", "dispatch-only", "unknown"]]
```

Use distinct observation and requirement pairs. A state can be `observed`, `contradicted`, `unknown`, `blocked` or `skipped`. Exit 0 means the rows agree regardless of order. Exit 1 identifies missing, extra or changed fields. Exit 2 means invalid input or a read error.

Seven local tests passed. Changing a single field left the row count unchanged but triggered a difference. Identical errors in both copies passed too. Check the original source separately for truth, completeness, independence and applicability.
