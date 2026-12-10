#!/usr/bin/env bash
set -euo pipefail

PYTHON="python3.12"
RUN_APP="false"

log() {
    printf '[%s] %s\n' "$(date +%H:%M:%S)" "$*"
}

die() {
    log "ERROR: $*" >&2
    exit 1
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --python)
            [[ $# -ge 2 ]] || die "--python requires a path"
            PYTHON="$2"
            shift 2
            ;;
        --run)
            RUN_APP="true"
            shift
            ;;
        -h|--help)
            echo "Usage: $0 [--python PATH] [--run]"
            exit 0
            ;;
        *)
            die "Unknown option: $1"
            ;;
    esac
done

command -v "$PYTHON" >/dev/null 2>&1 || die "$PYTHON not found"

"$PYTHON" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' \
    || die "Python 3.12 or newer is required"

[[ -f requirements.txt ]] || die "requirements.txt not found"

if [[ ! -d .venv ]]; then
    log "Creating virtual environment"
    "$PYTHON" -m venv .venv
fi

source .venv/bin/activate

log "Upgrading pip"
pip install --quiet --upgrade pip

log "Installing dependencies"
pip install --quiet -r requirements.txt

log "Dependencies installed successfully"
log "Python version: $("$PYTHON" --version)"
log "Virtual environment: .venv"

if [[ "$RUN_APP" == "true" ]]; then
    log "Starting application on http://127.0.0.1:5000"
    flask --app app run --debug
fi

log "Setup completed successfully"
