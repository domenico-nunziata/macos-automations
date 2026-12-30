# Video to Audio & Trascrizione Audio Locale (Apple Silicon)

- **`estrai_mp3.sh`**: estrae la traccia audio MP3 ad alta qualità da file video tramite `ffmpeg`.
- **`trascrivi_audio.sh`**: trascrive file audio in italiano (`.txt`) localmente usando `mlx-whisper` (ottimizzato per chip Apple Silicon).

## Dipendenze
- `brew install ffmpeg mlx-whisper`

In **Automator -> Azione Rapida** (Passa input: *come argomenti*), crea due azioni separate incollando rispettivamente `estrai_mp3.sh` (riceve *file filmato*) e `trascrivi_audio.sh` (riceve *file audio*).
