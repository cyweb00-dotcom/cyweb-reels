#!/bin/bash
# Prepares /tmp/work. Needs no GitHub login. Usage: bash setup.sh   (run it from the unpacked kit folder)
set -e; mkdir -p /tmp/work && cp -r "$(dirname "$0")"/. /tmp/work/ && cd /tmp/work && chmod +x make.sh sheet.sh
pip install --break-system-packages -q kokoro-onnx soundfile scipy numpy
[ -d /tmp/sfxsrc/Meta-open-sound ] || { mkdir -p /tmp/sfxsrc/Meta-open-sound; curl -sfL -m 500 https://codeload.github.com/facebookincubator/Meta-open-sound/tar.gz/refs/heads/main | tar xz --strip-components=1 -C /tmp/sfxsrc/Meta-open-sound; }
export NODE_PATH=$(npm root -g); node -e "require('playwright')" && ls /tmp/sfxsrc/Meta-open-sound/systems/instruments && echo READY
