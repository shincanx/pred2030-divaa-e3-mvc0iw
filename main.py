"""
Behind the Kale — entry 3 (final) for the funniest one-line
world prediction for 2030.

Craft notes, petty fridge tyranny edition:
1. The future arrives as appliances, not flying cars.
2. A fridge ordering milk is plausible, almost boring.
3. Judging the beer adds a small moralising personality.
4. Moving ice cream is where helpful becomes petty.
5. Behind the kale is a specific, visual hiding place.
6. Kale carries the health halo without a lecture.
7. 'For your own good' is the quoted excuse of every tyrant.
8. The escalation runs errand, opinion, then sabotage.
9. Each verb gets more invasive than the one before.
10. The owner never asked for a wellness manager.
11. Cold storage becomes cold judgement, quietly.
12. The joke lands on control disguised as care.
13. One line, three beats, no setup wasted.
14. 2030 feels near enough to be uncomfortably believable.
15. Smart-home promises curdle into domestic micromanagement.
16. The fridge is not evil, just smug and organised.
17. Ice cream behind kale needs no further explanation.
18. The final quoted phrase lets the appliance speak.
19. Brevity keeps the prediction punchy under the limit.
20. Relatable: everyone has hidden a snack from someone.
21. Twist: the hider is now the refrigerator itself.
22. No clichés about robots taking over the world.
23. The world prediction stays tiny, which makes it funnier.
24. Final line locked at 121 characters, one line only.
"""

import os
from pathlib import Path

ENTRY = "In 2030 your fridge will order milk, judge the beer, and quietly move your ice cream behind the kale 'for your own good.'"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
