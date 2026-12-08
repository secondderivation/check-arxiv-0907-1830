"""Shared output helper for arXiv:0907.1830 checks."""
import hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CONV = json.load(open(os.path.join(os.path.dirname(HERE), "conventions.json")))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def write_out(name, obj, script):
    obj["_script_sha256"] = sha(script)
    obj["_common_sha256"] = sha(os.path.join(HERE, "common.py"))
    with open(os.path.join(HERE, "out", name), "w") as f:
        json.dump(obj, f, indent=1, default=str)
