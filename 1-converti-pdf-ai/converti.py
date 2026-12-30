import sys
import re
import os
import traceback
import unicodedata

try:
    import pymupdf4llm
except ImportError:
    pymupdf4llm = None

try:
    import fitz
except ImportError:
    fitz = None

from markitdown import MarkItDown

md = MarkItDown()
errori = 0

def estrai_testo_sicuro(percorso):
    estensione = os.path.splitext(percorso)[1].lower()
    if estensione == ".pdf":
        # Tentativo 1: pymupdf4llm (veloce e mantiene layout)
        if pymupdf4llm:
            try:
                return pymupdf4llm.to_markdown(percorso)
            except Exception:
                pass
        # Tentativo 2: MarkItDown standard
        try:
            return md.convert(percorso).text_content
        except Exception:
            pass
        # Tentativo 3: Estrazione diretta pagina per pagina con PyMuPDF (non crasha su tabelle/grafici)
        if fitz:
            doc = fitz.open(percorso)
            pagine = []
            for i, page in enumerate(doc):
                t = page.get_text("text")
                if t.strip():
                    pagine.append(f"## Pagina {i+1}\n\n{t}")
            return "\n\n---\n\n".join(pagine)
    return md.convert(percorso).text_content

for percorso in sys.argv[1:]:
    if os.path.isfile(percorso):
        try:
            testo_grezzo = estrai_testo_sicuro(percorso)
            testo = re.sub(r'\n{3,}', '\n\n', testo_grezzo)
            testo = re.sub(r'[ \t]{2,}', ' ', testo).strip()

            if not testo:
                raise ValueError("Il file non contiene testo estraibile (probabile PDF solo immagini).")

            cartella = os.path.dirname(percorso)
            nome_base = os.path.splitext(os.path.basename(percorso))[0]
            # Normalizza eventuali apici Unicode (es. ²⁴¹¹²⁰²⁶ -> 24112026) nel file di uscita
            nome_pulito = unicodedata.normalize('NFKD', nome_base).encode('ascii', 'ignore').decode('ascii').strip()
            if not nome_pulito:
                nome_pulito = nome_base

            uscita = os.path.join(cartella, nome_pulito + "_gemini.md")
            with open(uscita, "w", encoding="utf-8") as f:
                f.write(testo)
        except Exception as e:
            errori += 1
            log_err = os.path.splitext(percorso)[0] + "_ERRORE.txt"
            with open(log_err, "w", encoding="utf-8") as f:
                f.write(f"Errore su {os.path.basename(percorso)}:\n{str(e)}\n\n{traceback.format_exc()}")

if errori > 0:
    sys.exit(1)
