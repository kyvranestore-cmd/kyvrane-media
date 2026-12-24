#!/bin/sh
# Baut dist/Roentgen.exe (läuft unter Linux, macOS und in Git Bash).
set -e
cd "$(dirname "$0")"
mkdir -p dist
go run github.com/tc-hib/go-winres@v0.3.3 make --arch amd64
GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -ldflags "-s -w -H windowsgui" -o dist/Roentgen.exe .
rm -f ./*.syso
ls -l dist/Roentgen.exe
