#!/usr/bin/env python3
"""Check that a Person schema and an llms.txt agree on the name.

Usage: python3 templates/validate_entity_record.py schemas/person.json llms.txt
Offline. No dependencies. Exit 0 when both files agree, 1 otherwise.
"""
import json
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    schema_path, llms_path = sys.argv[1], sys.argv[2]
    with open(schema_path, encoding="utf-8") as fh:
        person = json.load(fh)
    name = (person.get("name") or "").strip()
    if person.get("@type") != "Person" or not name:
        print("FAIL schema needs @type Person and a non-empty name")
        return 1
    with open(llms_path, encoding="utf-8") as fh:
        first = fh.readline().strip().lstrip("#").strip()
    if first != name:
        print(f"FAIL name mismatch: schema={name!r} llms.txt heading={first!r}")
        return 1
    print(f"OK schema and llms.txt agree on name: {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
