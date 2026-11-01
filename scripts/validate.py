#!/usr/bin/env python3
"""Validate every OSCAL file in this repository against the official NIST OSCAL 1.1.2 JSON schemas.
Usage: python3 scripts/validate.py   (schemas are downloaded to schemas/ on first run)"""
import json, sys, pathlib, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"; SCHEMAS.mkdir(exist_ok=True)
BASE = "https://github.com/usnistgov/OSCAL/releases/download/v1.1.2/oscal_{m}_schema.json"
MODELS = {"catalogs": "catalog", "profiles": "profile", "component-definitions": "component"}
try:
    from jsonschema import Draft7Validator
    import jsonschema._keywords as _kw
    import regex  # OSCAL schemas use \p{...} Unicode classes, which Python's re does not support
except ImportError:
    sys.exit("pip install jsonschema regex")

def _pattern(validator, patrn, instance, schema):
    if validator.is_type(instance, "string") and not regex.search(patrn, instance):
        yield _kw.ValidationError(f"{instance!r} does not match {patrn!r}")
_kw.pattern = _pattern
from jsonschema.validators import extend
Draft7Validator = extend(Draft7Validator, validators={"pattern": _pattern})
ok = True
for folder, model in MODELS.items():
    sp = SCHEMAS / f"oscal_{model}_schema.json"
    if not sp.exists():
        urllib.request.urlretrieve(BASE.format(m=model), sp)
    schema = json.load(open(sp)); v = Draft7Validator(schema)
    for f in sorted((ROOT / folder).glob("*.json")):
        errs = sorted(v.iter_errors(json.load(open(f))), key=lambda e: e.path)
        print(f"{'OK ' if not errs else 'ERR'} {f.relative_to(ROOT)}")
        for e in errs[:10]:
            ok = False; print("    ", "/".join(str(p) for p in e.path), e.message[:160])
sys.exit(0 if ok else 1)
