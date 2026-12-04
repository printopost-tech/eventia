#!/bin/bash
# Video editing workspace setup for Claude Code on the web.
# Paste this into: cloud environment menu (session title bar) -> Edit -> Setup script.
# Runs as root on Ubuntu 24.04, once per environment; the result is cached for later sessions.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

# 1. FFmpeg (libx264/x265, libass, libvidstab) and fonts for Bengali, Hindi and other non-Latin captions
apt-get update -qq
apt-get install -y -qq --no-install-recommends ffmpeg fonts-noto-core fonts-noto-cjk fonts-dejavu-core >/dev/null

# 2. Python: video-use helpers, plus yt-dlp for /watch
python3 -m pip install -q --break-system-packages --root-user-action=ignore \
  requests librosa matplotlib pillow numpy "yt-dlp[default,curl-cffi]"

# 3. Node CLIs: HyperFrames (same version as the vendored skills) and Deno (yt-dlp's YouTube runtime)
npm install -g --silent --no-fund --no-audit hyperframes@0.10.15 deno
HYPERFRAMES_NO_TELEMETRY=1 hyperframes telemetry disable >/dev/null 2>&1 || true

# 4. /watch: local engine and no cloud transcription fallback, so footage is never uploaded unless asked
mkdir -p /root/.config/watch
touch /root/.config/watch/.env && chmod 600 /root/.config/watch/.env
grep -q '^WATCH_ENGINE=' /root/.config/watch/.env || echo 'WATCH_ENGINE=local' >> /root/.config/watch/.env
grep -q '^WATCH_WHISPER_BACKEND=' /root/.config/watch/.env || echo 'WATCH_WHISPER_BACKEND=none' >> /root/.config/watch/.env

# 5. Summary in the setup log
ffmpeg -version | head -1
python3 -c "import librosa, yt_dlp; print('python deps ok')"
hyperframes --version
deno --version | head -1
