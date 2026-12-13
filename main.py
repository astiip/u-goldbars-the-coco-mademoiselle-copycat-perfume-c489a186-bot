# Citrus-rose perfume from public notes, mixed at home in minutes.
# Base first, heart second, top last: that keeps the opening bright.
import os

TEXT = """Citrus Rose, After Rain — bright like the designer scent, mixed in your kitchen.

For a 30 ml spray bottle: add 25 ml perfumer's alcohol (or plain high-proof vodka), then oils in this order, swirling after each layer.
Base: patchouli 6 drops, vetiver 4, vanilla 6, white musk 8 — the warm, powdery dry-down.
Heart: rose 10, jasmine 8, lychee fragrance oil 6 — rosy and juicy, never syrupy.
Top: bergamot 12, Sicilian orange 8 — the sparkling first spray.
Cap, shake 20 seconds, rest 48 hours in a dark cupboard, shake again. My twist: chill the bottle 10 minutes before wearing; the citrus pops and the rose feels freshly rained on. Patch-test first; keep off broken skin.
"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
    fh.write(TEXT)
print(len(TEXT))
