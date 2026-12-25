import os

ENTRY = """Santal-Style Kitchen Perfume (100 g batch)
Weigh into a clean glass bottle (0.01 g scale):
78.0 g perfumer's alcohol, 5.0 g sandalwood oil, 3.0 g cedarwood oil, 4.0 g ambroxan 10% in DPG, 2.5 g leather accord, 1.5 g orris (iris) butter 10% in DPG, 1.5 g papyrus oil, 1.0 g cardamom oil, 1.0 g clean musk accord (galaxolide type), 0.5 g violet leaf 10% in DPG, 2.0 g dipropylene glycol. Total 100.0 g.
Method: Add DPG, orris, violet, ambroxan, musk and leather; swirl clear. Add sandalwood, cedar, papyrus, cardamom, then alcohol. Cap and shake 30 seconds.
Macerate 4 weeks in a cool dark cupboard, shaking daily the first week, then weekly. Rest 2 days, decant to a spray bottle, leaving sediment behind.
Creamy sandalwood-iris first, cardamom sparkle, then dry papyrus, cedar, leather, warm ambrox over soft clean musk.
Safety: patch-test first - one spray on the inner forearm, wait 24 hours. Stop if redness/itching; keep from eyes, flames, children."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
