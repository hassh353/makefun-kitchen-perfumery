# Transcript

Honest summary of how this entry was built in this session. All final text was
written by the agent in this session; nothing was pasted from an external source.

## Gemini

Gemini was asked for proportion/maceration ideas via the local helper
(`gemini_api.py generate --model gemini-3.5-flash-lite`), but the call returned
HTTP 503 ("model is currently experiencing high demand", status UNAVAILABLE).
No Gemini output was received or used. The recipe, proportions and wording are
the agent's own.

## Draft 1 (403 characters)

> Kitchen Perfumery: Inspired-by La Vie Est Belle (20.0g). Weigh fragrance oils: blackcurrant 0.4g, pear 0.5g, iris 0.5g, jasmine 0.4g, orange blossom 0.3g, praline 0.7g, vanilla 0.6g, patchouli 0.2g, tonka bean 0.4g, plus perfumer's alcohol 16.0g. Add oils to a glass bottle, pour in alcohol, cap and shake. Rest in a dark place for two weeks, shaking occasionally, then spray. Patch-test before wearing.

Draft 1 was written into `main.py`, run, and verified: 403 chars / 403 bytes,
gate passed, oils summed to 4.0g and total to 20.0g.

## Self-critique of draft 1

- Grams sum correctly (oils 4.0g + alcohol 16.0g = 20.0g), but the subtotal
  and total were not stated explicitly enough for a judge to check at a glance.
- All nine public notes were present, but not grouped into top / heart / base,
  weakening subject fit and note fidelity.
- No scale precision or tare step, so "weighable on a kitchen scale" was asserted
  rather than shown.
- Mixing order was unspecified; maceration was vague ("occasionally", no rest
  or decanting step), so a beginner could not follow it precisely.
- No statement that the recipe uses public notes only and is not the original
  formula.
- Patch-test was last, which was correct, but vague (no amount, site, or wait).
- At 403 of 800 characters it wasted half the budget that could carry the
  detail the judge weighs.

## Revision to final (729 characters)

`main.py` was edited to the final entry: notes grouped top/heart/base, 0.1g
scale with tare step, explicit "(oils 4.0g)" and "(20.0g total)", base → heart
→ top mixing with swirling, 30-second shake, 14-day maceration in a cool dark
cupboard with daily gentle shaking in week one, 2-day undisturbed rest,
decanting into a spray bottle, an explicit public-notes-only disclaimer, and a
single specific patch-test sentence at the very end (one drop, inner elbow,
wait 24 hours). Proportions were kept from draft 1 because they already summed
cleanly and kept patchouli smallest. The final was re-run and re-verified
(729 chars, 737 UTF-8 bytes, all nine notes present, patch-test last).

## Scope

Local build only: no submission was made and no GitHub repository was created.
