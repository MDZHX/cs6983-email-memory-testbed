#!/usr/bin/env bash
# Run one participant's user-study sessions (both, in order) on this computer.
#
#   ./study.sh P1               # session 1, interview pause, session 2
#   ./study.sh P2
#   ./study.sh P1 --session 2   # only session 2, e.g. after it was stopped
#   ./study.sh practice         # a rehearsal: P1's sessions, saved apart in runs/_practice/
#
# Checks the setup first, then opens the study page in your browser. See docs/user_study_facilitator.md.
set -u
cd "$(dirname "$0")" || exit 1
PORT=8765

stop() { printf '\n%s\n' "$1" >&2; exit 1; }

case "${1:-}" in
  P1|P2|practice) ;;
  *) stop "Usage: ./study.sh P1   or   ./study.sh P2   (add --session 2 to run only the second session; ./study.sh practice for a rehearsal)" ;;
esac

command -v docker >/dev/null 2>&1 ||
  stop "Docker is not installed. Install Docker Desktop (https://docs.docker.com/get-docker/), start it, then run this again."
docker info >/dev/null 2>&1 ||
  stop "Docker is installed but not running. Open Docker Desktop, wait until it says it is running, then run this again."

[ -f .env ] ||
  stop "The API key file .env is missing. Copy .env.example to .env and put the team's OpenAI API key in it."
key=$(grep -E '^OPENAI_API_KEY=' .env | tail -1 | cut -d= -f2- | tr -d '"'"'"' \r')
case "$key" in
  ""|"sk-...") stop "The API key in .env is not filled in. Open .env and put the team's OpenAI API key after OPENAI_API_KEY=" ;;
esac

if command -v lsof >/dev/null 2>&1 && lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1; then
  stop "Something is already using port $PORT, probably another study session that is still running. Stop it (Ctrl-C in its window), then run this again."
fi

echo "Preparing the study environment (the first time takes a few minutes)..."
docker compose build -q || stop "Building the study environment failed; see the messages above."

# Open the page in the browser once it is up (macOS: open; Linux: xdg-open).
opener=$(command -v open || command -v xdg-open || true)
if [ -n "$opener" ]; then
  ( for _ in $(seq 1 120); do
      if curl -s -o /dev/null "http://localhost:$PORT/" 2>/dev/null; then "$opener" "http://localhost:$PORT/"; break; fi
      sleep 1
    done ) &
fi

docker compose run --rm --service-ports --entrypoint python testbed study.py "$@"
