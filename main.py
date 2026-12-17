#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte, in Grams.

A deterministic, stdlib-only recipe card. Every quantity is weighed,
not eyeballed: the same input-free run prints the same bytes, every time.
"""

MATCHA_G = 4.0          # ceremonial-grade matcha, sifted
WATER_G = 40.0          # for whisking the matcha into a smooth paste
WATER_C = 75            # hot, never boiling: boiling water turns matcha bitter
MILK_G = 150.0          # whole milk, straight from the fridge (~4 C)
ICE_G = 80.0            # large cubes, so they melt slowly and barely dilute
SWEETENER_G = 10.0      # granulated sugar (or 12 g honey / 10 g simple syrup 1:1 = 20 g)
SALT_G = 0.2            # a pinch: lifts sweetness, rounds the grassy edge
GLASS_ML = 350          # tall glass, chilled

TOTAL_G = MATCHA_G + WATER_G + MILK_G + ICE_G + SWEETENER_G + SALT_G
LIQUID_G = WATER_G + MILK_G


def fmt(value):
    """One decimal, always: 4.0 g, 40.0 g, 150.0 g."""
    return f"{value:.1f}"


def main():
    lines = [
        "THE PERFECT ICED MATCHA LATTE — IN GRAMS",
        "=" * 44,
        "",
        "Yield: 1 tall glass (350 ml), about 284 g before the ice melts.",
        "Time: 4 minutes. Tools: kitchen scale (0.1 g), fine sieve,",
        "bamboo whisk (chasen) or small milk frother, tall glass.",
        "",
        "INGREDIENTS (weigh everything)",
        "-" * 44,
        f"  Matcha, ceremonial grade, sifted ... {fmt(MATCHA_G)} g",
        f"  Hot water, {WATER_C} C .................... {fmt(WATER_G)} g",
        f"  Whole milk, fridge-cold (~4 C) ..... {fmt(MILK_G)} g",
        f"  Ice, large cubes ................... {fmt(ICE_G)} g",
        f"  Granulated sugar ................... {fmt(SWEETENER_G)} g",
        f"  Fine salt .......................... {fmt(SALT_G)} g  (one small pinch)",
        "",
        "RATIOS THAT MAKE IT WORK",
        "-" * 44,
        "  Matcha : whisking water = 1 : 10  (4 g in 40 g — thick, glossy, no lumps)",
        "  Matcha : milk           = 1 : 37.5 (vivid green, not washed out)",
        "  Sugar : total liquid    = 10 g : 190 g  (gently sweet, matcha still leads)",
        "  Ice : milk              = 80 g : 150 g  (cold to the last sip, slow dilution)",
        f"  Total weighed mass      = {fmt(TOTAL_G)} g  (liquid {fmt(LIQUID_G)} g + ice {fmt(ICE_G)} g + solids)",
        "",
        "METHOD",
        "-" * 44,
        "1. CHILL THE GLASS. Fill the 350 ml glass with the 80.0 g ice and",
        "   set it aside. A cold glass keeps the layers sharp and the first",
        "   sip properly iced instead of lukewarm at the edges.",
        "",
        "2. SIFT. Push the 4.0 g matcha through a fine sieve into a small",
        "   bowl. Matcha clumps from static; sifting is the difference",
        "   between silk and grit. Never skip it, never press lumps flat.",
        "",
        "3. SWEETEN THE PASTE. Add the 10.0 g sugar and 0.2 g salt to the",
        "   sifted matcha. Dry-mixing now means the sugar dissolves in the",
        "   hot whisking water instead of sinking gritty to the bottom.",
        "",
        "4. WHISK. Pour in 40.0 g water at 75 C — hot enough to bloom the",
        "   matcha, cool enough not to scorch it bitter (boiling water is",
        "   the number-one matcha mistake). Whisk in a fast M/W zigzag,",
        "   wrist loose, 25-30 seconds, until glossy with a fine foam and",
        "   zero dry pockets. It should pour like thin paint.",
        "",
        "5. MILK OVER ICE. Pour the 150.0 g fridge-cold milk over the ice",
        "   in the chilled glass. Cold milk holds the matcha layer on top;",
        "   room-temperature milk mixes instantly and looks muddy.",
        "",
        "6. FLOAT THE MATCHA. Pour the whisked matcha slowly over the back",
        "   of a spoon held just above the milk, in a thin stream. You get",
        "   three bands: white milk, pale jade middle, deep green top.",
        "",
        "7. SERVE, THEN STIR. Show the layers, then stir 5 slow turns with",
        "   a long spoon until uniformly jade. Drink within 10 minutes:",
        "   after that the ice has melted past 80 g of dilution and the",
        "   foam — and the point — is gone.",
        "",
        "TUNING (change one number at a time, keep weighing)",
        "-" * 44,
        "  Stronger / more bitter edge ... matcha 5.0 g, water 50.0 g (keep 1:10)",
        "  Milder, milkier ............... matcha 3.0 g, water 30.0 g, milk 160.0 g",
        "  Sweeter ....................... sugar 14.0 g (or honey 16.0 g)",
        "  Unsweetened ................... sugar 0.0 g, keep the 0.2 g salt",
        "  Oat milk swap ................. 150.0 g barista oat milk, sugar 6.0 g",
        "                                  (oat milk is already sweet)",
        "  Extra cold, no dilution ....... freeze 80.0 g milk into cubes,",
        "                                  use as the ice, milk stays 150.0 g",
        "",
        "WHY GRAMS, NOT SPOONS",
        "-" * 44,
        "A teaspoon of matcha weighs 1.5-2.5 g depending on how it is",
        "scooped — a 60% swing. At 4.0 g weighed, every glass is the same",
        "glass: same green, same sweetness, same finish. That repeatability",
        "is the whole recipe.",
    ]
    print("\n".join(lines))


if __name__ == "__main__":
    main()
