# adobe-1a
# 📚 PDF Outline Extractor

This repository contains a solution for extracting structured outlines (table of contents) from PDF documents as part of the **Adobe PDF Outline Extraction Challenge**.

---

## 🚀 Project Overview

The goal is to extract a structured, hierarchical outline (TOC) from a PDF file and save it in a specific JSON format defined by Adobe.

Each output file must include:

- `"title"`: Title of the document (string)
- `"outline"`: An array of outline entries, each with:
  - `"level"`: "H1", "H2", or "H3"
  - `"text"`: Section heading text
  - `"page"`: Page number (starting from 0)

---

## 🧪 Validation

Use the `validate_output.py` script to verify your output JSON files conform to the schema.

### ✅ Schemas Available

| Schema                      | Description                           |
|----------------------------|---------------------------------------|
| `output_schema.json`       | Custom, flexible version  |
| `output_schema_adobe.json` | Original version from Adobe  |

### ▶️ How to Run
```bash
python validate_output.py
###  Example Validation Output

Here’s the output of running the validator on the current `.json` files:

$ python validate_output.py
✅ E0CCG5S239.json is valid.
✅ E0H1CM114.json is valid.
✅ newlang.json is valid.
✅ TOPJUMP-PARTY-INVITATION-20161003-V01.json is valid.
✅ alllang.json is valid.
✅ non-text-searchable.json is valid.
✅ babel-japanese-sample.json is valid.
✅ STEMPathwaysFlyer.json is valid.
✅ file02.json is valid.
✅ 1822-b.e-eee-batchno-32.json is valid.
✅ htmlCode.json is valid.
✅ mix.json is valid.
✅ sample.json is valid.

🎉 All JSON output files are valid against the schema.

Tech Stack

    jsonschema for validation
(isko add kardiya hai mene in requirements.tx)
running instructions:(NEW)
1.sudo docker build -t mysolutionname:lasthope .
2.sudo docker run --rm -v $(pwd)/sample_dataset/pdfs:/app/input:ro -v $(pwd)/sample_dataset/outputs:/app/output --network none mysolutionname:lasthope
(the outputs folder you are seeing is because docker ne wahan dala hai)
1a locally:
python pdf_outline_extractor.py --input sample_dataset/pdfs --output sample_dataset/output
> Note: The `sudo` prefix may be required on personal systems, but is not necessary in Adobe's evaluation environment.

