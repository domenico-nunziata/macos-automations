export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

for f in "$@"; do
    DIR=$(dirname "$f")
    BASE=$(basename "$f" .pdf)
    TEMP_PDF="$DIR/${BASE}_ocr_temp.pdf"
    OUT_DOCX="$DIR/${BASE}.docx"

    ocrmypdf --skip-text -l ita+eng "$f" "$TEMP_PDF" >/dev/null 2>&1
    if [ -f "$TEMP_PDF" ]; then
        SOURCE_PDF="$TEMP_PDF"
    else
        SOURCE_PDF="$f"
    fi

    SOURCE_PDF="$SOURCE_PDF" OUT_DOCX="$OUT_DOCX" /opt/homebrew/bin/python3 -c "
import os
from pdf2docx import Converter
cv = Converter(os.environ['SOURCE_PDF'])
cv.convert(os.environ['OUT_DOCX'])
cv.close()
" >/dev/null 2>&1

    rm -f "$TEMP_PDF"
done
exit 0
