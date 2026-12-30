# Converti PDF e Documenti in Markdown per AI

Converte PDF (anche multicolonna come quotidiani) e file Office in Markdown pulito (`_gemini.md`) usando `pymupdf4llm` e `MarkItDown`.

## Installazione
1. Crea l'ambiente:
   `mkdir -p ~/markitdown-gemini && uv venv ~/markitdown-gemini/venv --python 3.12`
2. Installa le dipendenze:
   `uv pip install --python ~/markitdown-gemini/venv/bin/python3 -r requirements.txt`
3. Copia lo script:
   `cp converti.py ~/markitdown-gemini/`
4. In **Automator -> Azione Rapida** (Flusso riceve: *File o cartelle* in *Finder*), aggiungi *Esegui script shell* (`/bin/zsh`, Passa input: *come argomenti*) e incolla `automator_action.sh`.
