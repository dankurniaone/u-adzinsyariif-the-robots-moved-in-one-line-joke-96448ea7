"""One-line joke: robots moved in. Tournament winner C4 (14/15):
washing machine texts 'done' at 2 a.m., then files a noise complaint
against the dryer when ignored for five minutes. Runner-up C6 (14/15):
robot mower charging neighbours for stripes. Maximize pass: no
weaknesses left — the five-minute trigger and the ironic target (the
dryer, the loud one) are both load-bearing.
"""
import os

LINE = (
    "My washing machine finished at 2 a.m., texted me 'done', "
    "and when I ignored it for five minutes it filed a noise "
    "complaint against the dryer."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
