#!/usr/bin/env python3
"""
Schema Validator for PDF Outline Extractor Output
Validates each JSON output file against Adobe's schema.
"""

import json
import os
from pathlib import Path
from jsonschema import validate, ValidationError

SCHEMA_PATH = "sample_dataset/schema/output_schema_adobe.json"
OUTPUT_DIR = "output"

def main():
    # Load the schema
    with open(SCHEMA_PATH, "r", encoding="utf-8") as schema_file:
        schema = json.load(schema_file)

    output_path = Path(OUTPUT_DIR)
    if not output_path.exists():
        print(f"❌ Output directory {OUTPUT_DIR} does not exist.")
        return 1

    json_files = list(output_path.glob("*.json"))
    if not json_files:
        print("❌ No JSON files found to validate.")
        return 1

    all_passed = True

    for file in json_files:
        with open(file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                validate(instance=data, schema=schema)
                print(f"✅ {file.name} is valid.")
            except ValidationError as e:
                print(f"❌ {file.name} is INVALID: {e.message}")
                all_passed = False
            except Exception as e:
                print(f"❌ {file.name} - Error loading or validating: {e}")
                all_passed = False

    if all_passed:
        print("\n🎉 All JSON output files are valid against the schema.")
        return 0
    else:
        print("\n⚠️ Some files did not pass validation. Please check.")
        return 1

if __name__ == "__main__":
    exit(main())
