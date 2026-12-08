#!/bin/sh
set -e
cd "$(dirname "$0")"

AUTO_AVSR_COMMIT=182b62837773ab01052d4ac21ef1d2203ea7d267
MODEL_ID=1r1kx7l9sWnDOCnaFHIGvOtzuhFyFA88_

command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/"; exit 1; }
command -v ffmpeg >/dev/null || { echo "Install ffmpeg first (brew install ffmpeg)"; exit 1; }

if [ ! -d auto_avsr ]; then
  git clone -q https://github.com/mpc001/auto_avsr.git
  git -C auto_avsr checkout -q "$AUTO_AVSR_COMMIT"
fi

[ -d .venv ] || uv venv -q -p 3.11 .venv
uv pip install -q -p .venv -r requirements.txt

[ -f vsr_big.pth ] || .venv/bin/gdown "$MODEL_ID" -O vsr_big.pth

echo "Done. Run: .venv/bin/python demo.py"
