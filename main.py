import os

TEXT = ("Braise pork belly in soy, sake and sugar for an hour, use that rich liquid as your "
        "tare, cook noodles 2 minutes, top with egg, scallion, nori and a spoon of the braising fat.")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
