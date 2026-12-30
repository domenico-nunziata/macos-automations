# PDF to Word / Pages (con OCR)

Applica OCR (italiano + inglese) ai PDF scansionati e li converte in file `.docx` modificabili (apribili anche con Apple Pages).

## Dipendenze
- `brew install ocrmypdf tesseract-lang`
- `/opt/homebrew/bin/pip3 install pdf2docx --break-system-packages`

In **Automator -> Azione Rapida** (Flusso riceve: *documenti PDF* in *Finder*, Passa input: *come argomenti*), incolla `pdf_to_docx_ocr.sh`.
