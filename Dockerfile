FROM --platform=linux/amd64 python:3.11-slim

WORKDIR /app
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-jpn \
    tesseract-ocr-ara \
    tesseract-ocr-chi-sim \
    tesseract-ocr-ron \
    tesseract-ocr-ukr \
    tesseract-ocr-kor \
    poppler-utils \
    libgl1 \
 && apt-get clean
COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

ENTRYPOINT  ["python", "pdf_outline_extractor.py"]