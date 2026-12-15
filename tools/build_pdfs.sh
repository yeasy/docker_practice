#!/usr/bin/env bash
# Build both editions with mdPress, then map localized titles to stable filenames.
set -euo pipefail

base=${1:?Usage: bash tools/build_pdfs.sh OUTPUT_BASE}
mkdir -p "$(dirname "$base")"
work=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/docker-practice.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
python3 tools/prepare_pdf_sources.py --book-dir . --out "$work/book"

# Chromium can fail to start. Isolate attempts so partial builds cannot pass.
for attempt in 1 2 3; do
  out="$work/$attempt"
  if mdpress build "$work/book" --format pdf --output "$out/"; then
    zh=("$out"/*.pdf)
    en=("$out"/en/*.pdf)
    if [[ ${#zh[@]} != 1 || ${#en[@]} != 1 || ! -s ${zh[0]} || ! -s ${en[0]} ]]; then
      echo "Expected one Chinese PDF and one English PDF. Check LANGS.md and the mdPress output layout." >&2
      exit 1
    fi
    mv "${zh[0]}" "$base.pdf"
    mv "${en[0]}" "$base-en.pdf"
    exit 0
  fi
  if [[ $attempt -eq 3 ]]; then exit 1; fi
  echo "::warning::mdPress attempt $attempt failed. Retrying in 10 seconds."
  sleep 10
done
