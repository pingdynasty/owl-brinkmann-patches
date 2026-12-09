#!/usr/bin/env python3
"""Make OWL versions of Martin Brinkmann's patches: the original patch with @owl receives added.

Each OWL parameter is a [r <Name> @owl <A..H> @min <min> @max <max> @default <default>] receive, through [change],
into the inlet of one of the patch's own controls (a slider, number box, toggle or radio), which then does what the
control does in Pd. A bang control ([bng]) is mapped to a button (Push, B1 ..), through [sel 1]: a press bangs it. Nothing of the original is removed, so the patch still runs and looks the same in Pd.

tools/patches.json: {"<OWL name>": {"source": "<group>/<archive>/<main patch>", "description": "...",
  "params": [{"owl": "A", "name": "Size", "canvas": ["<subpatch>", ...], "control": "<label>" or "#<index>",
              "min": 0, "max": 1, "default": 0.5}, ...]}}

"canvas" is the path of sub-patch names ([pd <name>], or <name>#<k> for the k-th of several with that name) from the
main patch to the control's canvas (empty: the main patch); "control" is the control's label, or #<n> for the canvas's n-th object (Pd's numbering). The patch folder gets
the main patch and every file of its archive it uses (abstractions, tables, samples), so it builds on its own.

    python3 tools/owlmap.py [<OWL name> ...]
"""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTROLS = {"hsl", "vsl", "nbx", "tgl", "knob", "hradio", "vradio", "floatatom", "bng"}
# the label argument of each control class (index into the arguments after the class name)
LABEL = {"hsl": 8, "vsl": 8, "nbx": 8, "tgl": 4, "hradio": 6, "vradio": 6, "knob": None, "floatatom": 4, "bng": 6}


def records(text):
    r"""Pd records: split at ';' followed by a newline, keeping escaped '\;'"""
    return [r for r in re.split(r"(?<!\\);\r?\n", text) if r.strip()]


def parse(recs):
    """the canvases: id -> {name, parent, objs: [(record index, class, args)], end: record index of its restore}"""
    canv, stack = {}, []
    for i, r in enumerate(recs):
        t = r.split()
        if t[:2] == ["#N", "canvas"]:
            cid = len(canv)
            canv[cid] = {"name": None, "parent": stack[-1] if stack else None, "objs": [], "start": i, "end": None}
            stack.append(cid)
        elif t[:2] == ["#X", "restore"]:
            cid = stack.pop()
            canv[cid]["end"] = i
            canv[cid]["name"] = t[5] if len(t) > 5 and t[4] == "pd" else " ".join(t[4:])
            canv[stack[-1]]["objs"].append((i, "pd", t[4:]))
        elif t[0] == "#X" and t[1] in ("obj", "msg", "floatatom", "symbolatom", "text", "listbox"):
            cls = t[4] if t[1] == "obj" and len(t) > 4 else t[1]
            args = t[5:] if t[1] == "obj" else t[4:]
            canv[stack[-1]]["objs"].append((i, cls, args))
    return canv


def find_canvas(canv, path):
    """a path of sub-patch names; "<name>#<k>" is the k-th (from 1) of several sub-patches of that name"""
    cid = 0
    for name in path:
        name, _, k = name.partition("#")
        kids = [c for c, v in canv.items() if v["parent"] == cid and v["name"] == name]
        if k:
            kids = kids[int(k) - 1:int(k)]
        if len(kids) != 1:
            raise SystemExit("canvas %r: %d sub-patches named %r" % (path, len(kids), name))
        cid = kids[0]
    return cid


def saved(cls, args):
    """the value a slider or number box was saved with (its init value), or None"""
    try:
        if cls in ("hsl", "vsl"):
            width, lo, hi, log, val = float(args[0 if cls == "hsl" else 1]), float(args[2]), float(args[3]), int(args[4]), float(args[16])
            f = val / (100.0 * (width - 1))
            return lo * (hi / lo) ** f if log and lo > 0 else lo + (hi - lo) * f
        if cls == "nbx":
            return float(args[16])
    except (IndexError, ValueError, ZeroDivisionError):
        pass
    return None


def find_control(canv, cid, control):
    objs = canv[cid]["objs"]
    if control.startswith("#"):
        return int(control[1:])
    hits = [n for n, (_, cls, args) in enumerate(objs)
            if cls in CONTROLS and LABEL.get(cls) is not None and len(args) > LABEL[cls] and args[LABEL[cls]] == control]
    if len(hits) != 1:
        raise SystemExit("control %r: %d matches" % (control, len(hits)))
    return hits[0]


def uses(path, archive, seen):
    """the files of the archive a patch uses: abstractions by class name, and any file named in an argument"""
    text = open(path, errors="replace").read()
    names = set(re.findall(r"#X obj [-\d.]+ [-\d.]+ ([^\s;\\]+)", text)) | set(re.findall(r"[\w.-]+\.(?:wav|aif|aiff|txt)", text))
    for root, _, files in os.walk(archive):
        for f in files:
            base = f[:-3] if f.endswith(".pd") else f
            if base in names or f in names:
                p = os.path.join(root, f)
                if p not in seen and p != path:
                    seen.add(p)
                    if f.endswith(".pd"):
                        uses(p, archive, seen)
    return seen


def generate(name, spec):
    src = os.path.join(ROOT, spec["source"])
    archive = os.path.join(ROOT, *spec["source"].split("/")[:2])
    recs = records(open(src, errors="replace").read())
    canv = parse(recs)
    inserts = {}  # record index -> records to add before it (a canvas's restore) or after the file
    counts = {cid: len(c["objs"]) for cid, c in canv.items()}
    for p in spec["params"]:
        cid = find_canvas(canv, p.get("canvas", []))
        target = find_control(canv, cid, p["control"])
        _, cls, args = canv[cid]["objs"][target]
        default = p.get("default", saved(cls, args))
        if default is None:
            default = (p["min"] + p["max"]) / 2.0
        p = dict(p, default=default)
        n = counts[cid]
        counts[cid] += 2
        x, y = 10, 10 + 25 * len(inserts.get(canv[cid]["end"], []))
        # a button bangs the control when pressed; a parameter sends its value when it changes
        new = ["#X obj %d %d r %s @owl %s @min %g @max %g @default %g" % (x, y, p["name"], p["owl"], p["min"], p["max"], p["default"]),
               "#X obj %d %d %s" % (x, y + 12, "sel 1" if cls == "bng" else "change"),
               "#X connect %d 0 %d 0" % (n, n + 1),
               "#X connect %d 0 %d 0" % (n + 1, target)]
        inserts.setdefault(canv[cid]["end"], []).extend(new)
    # "input": [[<object>, <inlet>], ...]: the left (and right) audio input into objects of the main canvas, for a
    # patch whose input is a sub-patch's [inlet~] (Brinkmann's instruments are made to be copied into a bigger patch)
    if spec.get("input"):
        n = counts[0]
        counts[0] += 1
        new = ["#X obj 10 -40 adc~ 1 2"]
        for ch, (obj, inlet) in enumerate(spec["input"]):
            new.append("#X connect %d %d %d %d" % (n, ch, int(str(obj).lstrip("#")), inlet))
        inserts.setdefault(None, []).extend(new)
    out = []
    for i, r in enumerate(recs):
        out += inserts.get(i, [])
        out.append(r)
    out += inserts.get(None, [])
    d = os.path.join(ROOT, "patches", name)
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    main = os.path.join(d, name + ".pd")
    out.append("#X text 10 %d %s" % (10, "OWL: " + spec["description"].replace(",", " \\,").replace(";", " \\;")))
    # the text goes into the main canvas: keep it before the main canvas's first sub-patch? Pd numbers it last, fine
    open(main, "w").write(";\n".join(out) + ";\n")
    for f in sorted(uses(src, archive, set())):
        rel = os.path.relpath(f, os.path.dirname(src))
        dst = os.path.join(d, rel) if not rel.startswith("..") else os.path.join(d, os.path.basename(f))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f, dst)
    return main


if __name__ == "__main__":
    specs = json.load(open(os.path.join(ROOT, "tools", "patches.json")))
    for name, spec in specs.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        generate(name, spec)
        print(name)
