import json
import os
import sys

MOODS = {
    "happy": "yay", "sad": "hug", "tired": "nap", "anxious": "calm",
    "angry": "vent", "excited": "hype", "lonely": "alone", "bored": "game",
}


def words(s):
    return "".join(c if c.isalnum() else " " for c in s).split()


def names(s):
    return [w for w in words(s) if w != "I" and w[0].isupper()]


def solve(d):
    n = d["name"]
    w = MOODS[d["mood"]]
    g = d["message"]
    mw = {x.lower() for x in words(g) if len(x) >= 3}
    user_lines = [h[6:] for h in d["history"] if h.startswith("user: ")]
    comp_lines = [h[11:] for h in d["history"] if h.startswith("companion: ")]
    recall = []
    for line in user_lines:
        if any(x.lower() in mw for x in words(line) if len(x) >= 3):
            for nm in names(line):
                if nm not in recall:
                    recall.append(nm)
    msg_names = []
    for nm in names(g):
        if nm not in msg_names:
            msg_names.append(nm)
    last = ""
    if comp_lines:
        last = " ".join(x.lower() for x in words(comp_lines[-1]))
    if recall:
        if len(recall) > 1:
            joined = ", ".join(recall[:-1]) + " and " + recall[-1]
        else:
            joined = recall[0]
        suffixes = [
            " I remember " + joined + ".",
            " I remember " + joined + " too.",
            " " + joined + "!",
        ]
    else:
        suffixes = [""]
    templates = [
        n + ", " + w + "!",
        w + ", " + n + "!",
        n + ", " + w + " again!",
        n + ", so " + w + "!",
    ]
    for t in templates:
        for s in suffixes:
            r = t + s
            if len(r) <= 400 and " ".join(x.lower() for x in words(r)) != last:
                return r, msg_names
    return n + ", " + w + " " + " ".join(recall), msg_names


def run(inp, outp):
    with open(inp, encoding="utf-8") as f:
        d = json.load(f)
    r, m = solve(d)
    parent = os.path.dirname(outp)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(outp, "w", encoding="utf-8") as f:
        f.write(json.dumps({"reply": r, "remember": m}, ensure_ascii=False) + "\n")


def main():
    a = sys.argv[1:]
    if a:
        base = a[0].rsplit("/", 1)[-1]
        ident = base[:-3] if base.endswith(".in") else base
        outp = a[1] if len(a) > 1 else "/output/" + ident + ".out"
        run(a[0], outp)
    else:
        os.makedirs("/output", exist_ok=True)
        for p in sorted(os.listdir("/input")):
            if p.endswith(".in"):
                run("/input/" + p, "/output/" + p[:-3] + ".out")


main()
