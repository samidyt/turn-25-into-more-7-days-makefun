"""Turn $25 into more in 7 days, in one line.

make.fun bounty: u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e
"Turn $25 Into More in 7 Days: One Line"

The program writes a single one-line money plan to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line, judged against the published judge brief (most important first):
1. Real route touching the $25: $18 of wash gear + $7 of flyers, sold as
   $25 driveway car washes door-to-door -- lawful, step-by-step, no
   capital beyond the $25.
2. Concreteness: what is bought (bucket, sponge, soap, flyers), at what
   price ($18 + $7 = the full $25), what is sold ($25 car wash), how
   often (two a day).
3. Plausible numbers: 2 washes/day x 7 days x $25 = $350, a target a
   reader can check; two door-to-door washes a day is a modest, real
   workload, and the gear is reusable so later washes are near-pure
   margin.
4. Speed: first step starts today ("from today"), and the line says
   what happens if the first attempt does not pay -- wash one car free
   and ask for referrals, turning a no into the next lead.
5. Compression: 198 characters, the whole plan, no filler.
"""

import os
import sys

LINE = (
    "Spend $18 on a bucket, sponge and soap, $7 on flyers: offer $25 "
    "driveway car washes door-to-door from today, two a day makes $350 "
    "in 7 days; if no one bites, wash one car free and ask for referrals."
)


def main() -> int:
    # Gate self-check (mirrors the sealed scorer): UTF-8 text of 1 to
    # 240 characters, not only white space, exactly one line.
    text = LINE.strip()
    if not text or len(text) > 240 or "\n" in text:
        print("entry fails the 1-240 character one-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
