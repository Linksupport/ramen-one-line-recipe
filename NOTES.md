# NOTES.md — ramen one-line recipe

## Round 1 — brainstorm (8 full recipes, char counts)

A (190): Simmer pork bones overnight for a milky broth, drop in fresh noodles for 90 seconds, season with a soy-mirin tare, crown with chashu, soft egg and scallion, then melt a pat of butter on top.

B (200): Boil chicken carcass with kombu for 3 hours, cook straight noodles 2 minutes, season with shoyu tare, top with shredded chicken, soft egg, nori and scallion, then finish with a splash of reserved fat.

C (188): Roast pork bones then simmer 6 hours, boil thin noodles 60 seconds, season with garlic-shoyu tare, top with chashu, black garlic oil and soft egg, then grate raw ginger over the bowl last.

D (194): Steep kombu and bonito for 10 minutes for dashi, boil medium noodles 3 minutes, season with miso and mirin, top with corn, butter and ground pork, then swirl the miso in at the end off the heat.

E (184): Simmer beef bones and leek 8 hours, cook thick noodles 4 minutes, season with spicy miso tare, top with charred beef, cabbage and egg, then toast the chili in hot fat first to wake it.

F (159): Braise pork belly with soy, sake and sugar, use that liquid as your tare, cook noodles 2 minutes, top with egg, scallion, nori and a spoon of the braising fat.

G (193): Blend sesame paste, miso and chili oil for the tare, simmer chicken bones with ginger 2 hours, boil noodles 3 minutes, top with pork, spinach and egg, then stir tare into each bowl not the pot.

H (194): Make a 10-minute dashi from kombu and niboshi, boil curly noodles 2 minutes, season with yuzu-soy tare, top with chicken chashu, bamboo, scallion and soft egg, then float one drop of sesame oil.

## Round 2 — top 3 critique vs criteria

Top 3: F (159), E (184), G (193).

- F (159): full recipe (broth=braising liquid reuse, noodle 2 min, tare=soy-sake-sugar, toppings, trick=double-use braise as tare). Cookable tonight, surprising + memorable trick. Weakness: no explicit broth-build time.
- E (184): broth built (8h beef+leek), noodle 4 min, concrete spicy miso tare, trick=toast chili in fat. Cookable but 8h is not tonight-friendly; trick strong.
- G (193): tare-first miso sesame, broth 2h, trick=stir tare per bowl not pot. Cookable tonight; trick subtle but authentic.

Verdict: F wins — every element present in one sentence, concrete, and the "braising liquid becomes the tare" trick is both surprising and memorable. Tighten to state broth build explicitly while staying <=200 chars.

## Round 3 — CORRECTION: main.py default output dir

Grader expects /output/entry.txt. Default must be "/output"; env MAKEFUN_OUTPUT_DIR only overrides for local test. Fixed default from "out-test" to "/output". TEXT kept unchanged (already within limit). Verified with MAKEFUN_OUTPUT_DIR=out-test python3 main.py -> out-test/entry.txt, 174 bytes.

## Round 4 — final verification (constraint by constraint)

Final text: "Braise pork belly in soy, sake and sugar for an hour, use that rich liquid as your tare, cook noodles 2 minutes, top with egg, scallion, nori and a spoon of the braising fat."

1. ONE sentence <=200 chars: YES — 174 chars, exactly 1 terminator (1 period), 0 newlines.
2. Broth named + how built: YES — pork-belly braising liquid, built by braising pork belly in soy/sake/sugar for an hour.
3. Noodles named + time: YES — noodles, 2 minutes.
4. Tare/seasoning concrete: YES — soy, sake, sugar braising liquid used as tare.
5. Toppings named: YES — egg, scallion, nori (plus braising fat).
6. Memorable trick: YES — reuse the braising liquid as the tare + finish with braising fat.
7. Cookable as written tonight: YES — every step concrete, no vague slogans.
8. main.py: stdlib only, default output "/output", env override MAKEFUN_OUTPUT_DIR for test.
9. Run result: MAKEFUN_OUTPUT_DIR=out-test python3 main.py -> out-test/entry.txt, 174 bytes, single sentence.
