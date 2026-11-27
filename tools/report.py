"""Reads OnBoard run reports ("OnBoard run v1"), the same format Report.lua writes."""
import re

def checksum(text: str) -> str:
    # Whitespace is skipped, as in Report.lua, so trimmed line ends never break a paste.
    text = re.sub(r"\s", "", text)
    total = 0
    for index, byte in enumerate(text.encode("utf-8")):
        total = (total + byte * (index % 251 + 1)) % 16777216
    return "%06x" % total

def extract(body: str):
    """Finds the report inside an issue body (code fences and notes around it are ignored)."""
    body = (body or "").replace("\r", "")
    match = re.search(r"(OnBoard run v\d+\n.*?\nC [0-9a-fA-F]+)", body, re.S)
    return match.group(1) if match else None

def parse(text: str):
    if not text:
        return None, "no report found"
    body, _, last = text.rpartition("\nC ")
    if not body or not re.fullmatch(r"[0-9a-fA-F]+\s*", last):
        return None, "missing checksum"
    if checksum(body) != last.strip().lower():
        return None, "checksum mismatch, the paste was changed or cut off"
    out = {"levels": {}, "hubs": [], "zones": {}, "quests": [], "visits": [], "deaths": {}}
    for line in body.split("\n"):
        tag, rest = line[:1], line[2:]
        if tag == "A":
            parts = rest.split("|")
            if len(parts) == 7:
                out.update(version=parts[0], faction=parts[1], race=parts[2], cls=parts[3], run_id=parts[4],
                           level=int(parts[5] or 0), name=None if parts[6] == "-" else parts[6])
        elif tag == "T":
            parts = rest.split("|")
            if len(parts) == 3:
                out.update(played=int(parts[0]), active=int(parts[1]), at=int(parts[2]))
        elif tag in ("L", "D"):
            for level, value in re.findall(r"(\d+):(\d+)", rest):
                out["levels" if tag == "L" else "deaths"][int(level)] = int(value)
        elif tag == "H":
            for item in filter(None, rest.split(",")):
                m = re.fullmatch(r"(.*?);(\d+);(\d+)-(\d+);(\d+);(\d+);(\d+)", item)
                if m:
                    out["hubs"].append(dict(label=m[1], map=int(m[2]), start=int(m[3]), end=int(m[4]),
                                            seconds=int(m[5]), xp=int(m[6]), quests=int(m[7])))
        elif tag == "Z":
            for m, s, x in re.findall(r"(\d+);(\d+);(\d+)", rest):
                out["zones"][int(m)] = dict(seconds=int(s), xp=int(x))
        elif tag == "Q":
            for q in re.findall(r"(\d+);(\d+);(\d+);(\d+);(\d+);(\d+)", rest):
                q = list(map(int, q))
                out["quests"].append(dict(id=q[0], level=q[1], estimate=q[2], actual=q[3], xp=q[4], span=q[5]))
        elif tag == "V":
            for item in filter(None, rest.split(",")):
                m = re.fullmatch(r"(.*?);(\d+);(\d+);(\d+)", item)
                if m:
                    out["visits"].append(dict(name=m[1], level=int(m[2]), seconds=int(m[3]), xp=int(m[4])))
    if "run_id" not in out:
        return None, "missing character line"
    return out, None
