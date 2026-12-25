#!/bin/bash
# Prepares /tmp/work. Needs no GitHub login. Usage: bash setup.sh   (from the unpacked kit folder)
set -e; mkdir -p /tmp/work && cp -r "$(dirname "$0")"/. /tmp/work/ && cd /tmp/work && mkdir -p sc && chmod +x *.sh
pip install --break-system-packages -q kokoro-onnx soundfile scipy numpy pillow opencv-python-headless rembg onnxruntime "sherpa-onnx==1.13.8"
mkdir -p ~/.u2net; [ -s ~/.u2net/isnet-general-use.onnx ] || curl -sfL -m 300 -o ~/.u2net/isnet-general-use.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx
[ -d /tmp/sfxsrc/Meta-open-sound ] || { mkdir -p /tmp/sfxsrc/Meta-open-sound; curl -sfL -m 500 https://codeload.github.com/facebookincubator/Meta-open-sound/tar.gz/refs/heads/main | tar xz --strip-components=1 -C /tmp/sfxsrc/Meta-open-sound; }
export NODE_PATH=$(npm root -g); node -e "require('playwright')" && ls /tmp/sfxsrc/Meta-open-sound/systems/instruments >/dev/null
curl -s -o /dev/null http://127.0.0.1:8123/ || (nohup python3 -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1 &)
echo READY
