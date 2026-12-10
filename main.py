"""Write the home-recipe entry text to /output/entry.txt."""

import os

TEXT = (
    "An original inspired-by home blend from the public notes, not the commercial formula. "
    "From a perfumery supplier; 0.01g scale. For 10.0g concentrate: 1.0g DPG, 1.2g ambroxan crystals, "
    "2.4g amberwood accord, 1.0g ambergris accord, 0.8g cedarwood oil, 0.5g fir balsam absolute, "
    "1.2g ethyl maltol 10% in DPG (sugar cane), 0.8g jasmine sambac absolute 10%, "
    "0.6g saffron absolute 10%, 0.5g oakmoss absolute 10%. Warm DPG+ambroxan in a water bath till clear; cool. "
    "Add oakmoss, cedar, fir, amberwood, ambergris and ethyl maltol, then jasmine, saffron last: "
    "dry sparkle over the amberwood-balsam spine. Rest 48 hours. Dilute 2.0g concentrate with 8.0g "
    "perfumer's alcohol: 10.0g at 20%. Macerate 4 weeks cool and dark, shake gently every few days; "
    "strip-test weekly. Settled: no alcohol sting after 10 minutes on the strip, no crystals or cloud, "
    "saffron-jasmine melted into sweet amber, not apart. Patch-test, wear 2 sprays on neck/wrists, "
    "store upright away from heat/light, labelled with date."
)


def main() -> None:
    # Harness contract (competition.yaml): program/v1 writes /output/entry.txt.
    # Honour MAKEFUN_OUTPUT_DIR when set; fall back to ./entry.txt locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
