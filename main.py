"""Kitchen Perfumery: a beginner DIY perfume recipe inspired by La Vie Est Belle.

The recipe is built only from the fragrance's public notes (top: blackcurrant
and pear; heart: iris, jasmine and orange blossom; base: praline, vanilla,
patchouli and tonka bean). It is an original kitchen-scale approximation using
beginner-friendly fragrance oils and perfumer's alcohol, not the proprietary
formula. All amounts are in grams and sum to 20.0g (4.0g oils + 16.0g alcohol).
"""

import os

ENTRY = (
    "Kitchen Perfumery — Inspired-by La Vie Est Belle (20.0g, from its public "
    "notes only, not the original formula). On a 0.1g kitchen scale, tare a "
    "clean glass bottle and weigh fragrance oils: top—blackcurrant 0.4g, pear "
    "0.5g; heart—iris 0.5g, jasmine 0.4g, orange blossom 0.3g; base—praline "
    "0.7g, vanilla 0.6g, patchouli 0.2g, tonka bean 0.4g (oils 4.0g). Add "
    "base, then heart, then top oils, swirling after each layer. Pour in "
    "perfumer's alcohol 16.0g (20.0g total), cap tightly, and shake 30 "
    "seconds. Macerate 14 days in a cool, dark cupboard, shaking gently once "
    "daily for the first week, then rest undisturbed 2 days before decanting "
    "into a spray bottle. Patch-test one drop on your inner elbow and wait "
    "24 hours before wearing."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} outside 1-800"
    assert ENTRY.strip(), "entry must not be only whitespace"
    data = ENTRY.encode("utf-8")
    assert data.decode("utf-8") == ENTRY, "entry must round-trip as UTF-8"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "wb") as fh:
            fh.write(data)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "wb") as fh:
            fh.write(data)

    print(f"wrote {out_path}: {len(ENTRY)} chars, {len(data)} bytes")
    print(ENTRY)


if __name__ == "__main__":
    main()
