import os
from pathlib import Path

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold milk, 12g honey/syrup, 100g ice.
1. Sift matcha into a bowl; add 20g water, whisk to a glossy paste.
2. Add 40g water; whisk fast W/M strokes 15-20 sec until foamy.
3. Glass: ice, milk, sweetener; stir sweetener into milk first.
4. Pour matcha slowly over a spoon's back to layer. Stir to drink.
Tip: 75°C water, never boiling, at 1:15 matcha:water = sweet umami, no bitterness.
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
