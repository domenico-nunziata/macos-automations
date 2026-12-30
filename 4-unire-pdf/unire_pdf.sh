export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

DIR=$(dirname "$1")
qpdf --empty --pages "$@" -- "$DIR/Unito_$(date +%Y%m%d_%H%M%S).pdf"
