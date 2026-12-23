"""Checks Bolna custom-function files before you paste them."""
import json, re, sys
for path in sys.argv[1:]:
    t = json.load(open(path)); v = t["value"]; errs = []
    props = set(t["parameters"]["properties"]); blob = json.dumps(v["param"]) + v["url"]
    used = set(re.findall(r"%\((\w+)\)[sif]", blob))
    if t["key"] != "custom_task": errs.append("key must be custom_task")
    if used - props: errs.append(f"in param but not in properties: {sorted(used - props)}")
    if props - used: errs.append(f"collected but never sent: {sorted(props - used)}")
    if set(t["parameters"].get("required", [])) - props: errs.append("required field not in properties")
    if not t.get("pre_call_message"): errs.append("no filler line")
    if v["method"] != "GET" and "Content-Type" not in v.get("headers", {}): errs.append("POST needs Content-Type")
    tok = v.get("api_token") or ""
    if not tok.startswith("Bearer "): errs.append("api_token must start with 'Bearer '")
    if "<" not in tok: errs.append("REAL KEY IN FILE: replace before you commit")
    print("OK  " if not errs else "FIX ", t["name"], "; ".join(errs))
