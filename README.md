# macOS Automations & CLI Tools

Raccolta personale di script Python, shell e Azioni Rapide del Finder (Automator) per elaborare documenti, audio e video localmente su macOS.

## Strumenti inclusi

1. **`1-converti-pdf-ai/`**: converte PDF (anche giornali multicolonna) e documenti Office in Markdown pulito (`_gemini.md`) tramite `pymupdf4llm` e `MarkItDown`.
2. **`2-pdf-to-word-pages/`**: esegue OCR (`ocrmypdf` ita+eng) e converte PDF in `.docx` modificabili (`pdf2docx`).
3. **`3-video-audio-testo/`**: estrae audio MP3 da video (`ffmpeg`) e trascrive registrazioni in italiano localmente su Apple Silicon (`mlx-whisper`).
4. **`4-unire-pdf/`**: unisce più PDF selezionati nel Finder tramite `qpdf`.
5. **`pacchetti-mac/`**: lista completa dei pacchetti Homebrew installati (`brew-list.txt`).

## Ripristino rapido su un nuovo Mac

1. Reinstalla i pacchetti Homebrew: `xargs brew install < pacchetti-mac/brew-list.txt`
2. Ricrea l'ambiente Python:
   `mkdir -p ~/markitdown-gemini && uv venv ~/markitdown-gemini/venv --python 3.12 && uv pip install --python ~/markitdown-gemini/venv/bin/python3 -r 1-converti-pdf-ai/requirements.txt && cp 1-converti-pdf-ai/converti.py ~/markitdown-gemini/`
