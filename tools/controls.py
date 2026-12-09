#!/usr/bin/env python3
"""List a patch's controls (sliders, number boxes, toggles, radios) by canvas, with their label, range and saved value,
and what each one's outlet goes to: the information a patches.json mapping needs.

    python3 tools/controls.py <patch.pd>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from owlmap import records, parse, CONTROLS, LABEL, saved


def main(path):
    recs = records(open(path, errors="replace").read())
    canv = parse(recs)
    conns = {}
    stack = []
    for r in recs:
        t = r.split()
        if t[:2] == ["#N", "canvas"]:
            stack.append(len(stack) and None)
        if t[:2] == ["#X", "connect"]:
            pass
    # connections per canvas: walk again keeping the canvas id
    cid_stack, n = [], -1
    for r in recs:
        t = r.split()
        if t[:2] == ["#N", "canvas"]:
            n += 1
            cid_stack.append(n)
        elif t[:2] == ["#X", "restore"]:
            cid_stack.pop()
        elif t[:2] == ["#X", "connect"]:
            conns.setdefault(cid_stack[-1], []).append(tuple(int(x) for x in t[2:6]))
    def cpath(cid):
        p = []
        while canv[cid]["parent"] is not None:
            p.insert(0, canv[cid]["name"])
            cid = canv[cid]["parent"]
        return p
    for cid, c in canv.items():
        rows = []
        for i, (_, cls, args) in enumerate(c["objs"]):
            if cls not in CONTROLS:
                continue
            lab = args[LABEL[cls]] if LABEL.get(cls) is not None and len(args) > LABEL[cls] else "?"
            rng = "%s..%s" % (args[2], args[3]) if cls in ("hsl", "vsl", "nbx") and len(args) > 3 else ""
            if cls in ("hradio", "vradio") and len(args) > 3:
                rng = "0..%d" % (int(float(args[3])) - 1)
            v = saved(cls, args)
            to = [c["objs"][b][1] + ("" if not c["objs"][b][2] else " " + " ".join(c["objs"][b][2])[:30]) for a, _, b, _ in conns.get(cid, []) if a == i]
            ins = len([1 for a, _, b, _ in conns.get(cid, []) if b == i])
            rows.append("  #%d %s %r %s saved=%s in=%d -> %s" % (i, cls, lab, rng, "%.4g" % v if v is not None else "-", ins, " | ".join(to)[:110]))
        if rows:
            print("canvas %s" % (cpath(cid) or "(main)"))
            print("\n".join(rows))


if __name__ == "__main__":
    main(sys.argv[1])
