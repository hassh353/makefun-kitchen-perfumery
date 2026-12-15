# Test Results

All results below are from real runs in this session (Python 3, standard library only).

## Final run

Command: `python3 main.py` (in the project directory)

Output:

```
wrote /output/entry.txt: 729 chars, 737 bytes
Kitchen Perfumery — Inspired-by La Vie Est Belle (20.0g, from its public notes only, not the original formula). On a 0.1g kitchen scale, tare a clean glass bottle and weigh fragrance oils: top—blackcurrant 0.4g, pear 0.5g; heart—iris 0.5g, jasmine 0.4g, orange blossom 0.3g; base—praline 0.7g, vanilla 0.6g, patchouli 0.2g, tonka bean 0.4g (oils 4.0g). Add base, then heart, then top oils, swirling after each layer. Pour in perfumer's alcohol 16.0g (20.0g total), cap tightly, and shake 30 seconds. Macerate 14 days in a cool, dark cupboard, shaking gently once daily for the first week, then rest undisturbed 2 days before decanting into a spray bottle. Patch-test one drop on your inner elbow and wait 24 hours before wearing.
```

## Gate verification of /output/entry.txt

Read back as bytes and decoded as UTF-8:

- chars: 729 (gate 1–800: pass; target 700–790: pass)
- bytes: 737 (em dashes are multi-byte UTF-8)
- non-blank: True
- UTF-8 round-trip: pass (asserted in `main.py`)
- All nine public notes present: blackcurrant, pear, iris, jasmine, orange
  blossom, praline, vanilla, patchouli, tonka bean — each True
- Last sentence is the single patch-test note: "Patch-test one drop on your
  inner elbow and wait 24 hours before wearing."

## Gram arithmetic

- Oils: 0.4 + 0.5 + 0.5 + 0.4 + 0.3 + 0.7 + 0.6 + 0.2 + 0.4 = 4.0g
- Perfumer's alcohol: 16.0g
- Total: 20.0g (verified by script: oils_g 4.0, total_g 20.0)

## Negative gate tests

Each bad entry was set on the module and `main()` called; each raised
`AssertionError` as required:

- empty: `AssertionError: entry length 0 outside 1-800`
- whitespace-only (`"   \n\t "`): `AssertionError: entry must not be only whitespace`
- over-800 (801 chars): `AssertionError: entry length 801 outside 1-800`
- Boundary checks: 1 char OK, 800 chars OK

## Fallback test

Opening `/output/entry.txt` was forced to raise `OSError` (simulated unwritable
`/output`); `main()` fell back and wrote `./output/entry.txt` (729 chars,
content identical to `ENTRY`). The fallback `output/` directory and
`__pycache__` were removed afterwards, and `python3 main.py` was re-run so
`/output/entry.txt` holds the canonical final entry.

## Draft run (for the revision record)

Draft 1 also passed the gate before revision: 403 chars, 403 bytes,
oils 4.0g, total 20.0g. See TRANSCRIPT.md for the critique and revision.
