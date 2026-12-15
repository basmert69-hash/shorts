import sys, time
sys.path.insert(0, "/home/claude/shorts")
from content import VIDEOS
from render import render
ids = sys.argv[1:]
for v in VIDEOS:
    if ids and v["id"][:2] not in ids: continue
    t=time.time(); out,total = render(v["id"], v["theme"], v["slides"], "out")
    print(v["id"], round(total,1), "s in", round(time.time()-t,1), "s", flush=True)
