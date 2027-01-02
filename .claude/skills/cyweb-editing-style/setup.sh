#!/bin/bash
# Installs the three tools: HyperFrames (animation), FFmpeg (editing), Whisper (words). Ends with STYLE READY.
set -e; export HYPERFRAMES_NO_TELEMETRY=1
command -v ffmpeg >/dev/null || { apt-get update -qq; apt-get install -y -qq ffmpeg; }
V=/tmp/cyweb-venv; [ -x $V/bin/python ] || python3 -m venv $V
$V/bin/pip install -q --disable-pip-version-check faster-whisper soundfile scipy numpy kokoro-onnx
command -v hyperframes >/dev/null || npm i -g --silent hyperframes@0.10.87
hyperframes --version; ffmpeg -version | head -1; $V/bin/python -c "import faster_whisper;print('whisper',faster_whisper.__version__)"
echo "STYLE READY"
