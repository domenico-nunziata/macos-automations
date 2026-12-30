export LC_ALL=en_US.UTF-8
export LANG=en_US.UTF-8

if "$HOME/markitdown-gemini/venv/bin/python3" "$HOME/markitdown-gemini/converti.py" "$@"; then
    afplay /System/Library/Sounds/Glass.aiff
else
    afplay /System/Library/Sounds/Basso.aiff
fi
