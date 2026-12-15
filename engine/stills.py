import sys, cv2, time
sys.path.insert(0, "/home/claude/shorts")
t0=time.time()
from content import VIDEOS
from render import render
print("built content", time.time()-t0)
want = sys.argv[1:]
for v in VIDEOS:
    if want and v["id"][:2] not in want: continue
    import render as R
    R.prepare(v["theme"], v["slides"])
    times = [s["start"] + s["dur"]*0.8 for s in v["slides"]]
    stills, total = render(v["id"], v["theme"], v["slides"], "out", only_times=times)
    print(v["id"], round(total,1), "s", len(v["slides"]), "slides")
    for i,(t,img) in enumerate(stills):
        small = cv2.resize(img, (360,640), interpolation=cv2.INTER_AREA)
        cv2.imwrite(f"test/{v['id'][:2]}_{i:02d}.jpg", cv2.cvtColor(small, cv2.COLOR_RGB2BGR))
