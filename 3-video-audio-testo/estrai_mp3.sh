export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

for f in "$@"; do
    BASE="${f%.*}"
    ffmpeg -i "$f" -vn -acodec libmp3lame -q:a 2 "${BASE}.mp3" -y >/dev/null 2>&1
done
