#!/bin/bash
# Laedt nur die Videos der heutigen Geschichte in den Branch "videos" (ohne Verlauf, damit das Repo klein bleibt).
# Aufruf: bash story/push_videos.sh <id>   -> gibt die raw-URLs aus
set -e; R=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); cp "$R"/story/stories/$1_teil*.mp4 "$T"/
cd "$T"; git init -q -b videos; git add .; git -c user.name=Kyvrane -c user.email=kyvrane.store@gmail.com commit -qm "$1"
git push -q -f https://github.com/kyvranestore-cmd/kyvrane-media HEAD:refs/heads/videos
for f in *.mp4; do echo "https://raw.githubusercontent.com/kyvranestore-cmd/kyvrane-media/videos/$f"; done
