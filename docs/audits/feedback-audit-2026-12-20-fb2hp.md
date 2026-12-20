# Feedback audit (2026-12-20)

Made by `scripts/audit-feedback.py` (contract API-AUDITS 1). Pass 1 claude-sonnet-5-5, pass 2 claude-opus-5-5 on pass 1's FAULT and UNCLEAR. **A FAULT is a lead for review, not a verdict.** Raw results: `data/audit/2026-12-20-093930`. Nothing in any bank or page changes.

| Game | Sent | OK | Resolved | Fault | Unclear | Error | Not audited (no feedback or figure) |
|---|---|---|---|---|---|---|---|
| higher-power | 118 | 115 | 2 | 1 | 0 | 0 | 2 |

## Faults and unclear replies

### higher-power: FAULT, level GCSE_CARDS, index 6 (bank array index)

**Question as sent:**

```
The card shows this value; the student says which of two cards is higher.

2^{32}
```

**Marked correct:** 4294967296

**Feedback shown:**

```
[fact]
2 to the power 32 is approximately 4.3 billion. The max 32-bit value.
```

**Sonnet:** FAULT

2^32 = 4,294,967,296, which matches the marked answer and is about 4.3 billion.

The feedback says "The max 32-bit value." This is slightly loose. The maximum unsigned 32-bit integer is 2^32 − 1 = 4,294,967,295, not 2^32. 2^32 is the number of distinct values a 32-bit word can hold, and it is one more than the maximum. As written, the line says that 2^32 itself is the max 32-bit value, which is false.

A careful teacher would flag this as a factual inaccuracy. The signed maximum is 2^31 − 1, so that reading doesn't rescue it either.

The question also asks which of two cards is higher, but only one card is shown. This is a framing matter and doesn't affect the feedback.

FINAL: FAULT

**Opus:** FAULT

**Check:** $2^{32} = 4\,294\,967\,296$, so the marked answer is correct.

**[fact], first sentence:** "approximately 4.3 billion" is correct.

**[fact], second sentence:** "The max 32-bit value" is false. The largest unsigned 32-bit integer is $2^{32} - 1 = 4\,294\,967\,295$. The number $2^{32}$ itself needs 33 bits; it is the *count* of distinct 32-bit values, not the maximum. Shown next to an exact answer of 4294967296, this off-by-one claim could mislead students. It should read something like "the number of different 32-bit values" or "one more than the max 32-bit value".

FINAL: FAULT

## Not audited

- higher-power: 2 (a drawn question, or no feedback field on the item)

## Tokens and cost (from the API's usage figures, batch prices)

| Pass | Model | Input tokens | Output tokens | Cost |
|---|---|---|---|---|
| 1 | claude-sonnet-5-5 | 67262 | 26077 | $0.20 |
| 2 | claude-opus-5-5 | 1707 | 1133 | $0.01 |

Total: $0.21.
