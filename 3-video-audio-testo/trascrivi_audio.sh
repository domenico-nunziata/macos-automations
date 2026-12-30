export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

for f in "$@"; do
    DIR=$(dirname "$f")
    mlx_whisper "$f" --model mlx-community/whisper-small-mlx --language it --output-dir "$DIR" --output-format txt >/dev/null 2>&1
done
