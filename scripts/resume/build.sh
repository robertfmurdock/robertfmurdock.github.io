#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
source=${RESUME_SOURCE:-"$root/_career_sections/Resume.md"}
output=${RESUME_OUTPUT_DIR:-"$root"}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

# LibreOffice is used only to validate the Word document's actual pagination.
if [ -n "${SOFFICE:-}" ]; then
  soffice=$SOFFICE
elif command -v soffice >/dev/null 2>&1; then
  soffice=$(command -v soffice)
elif [ -x /Applications/LibreOffice.app/Contents/MacOS/soffice ]; then
  soffice=/Applications/LibreOffice.app/Contents/MacOS/soffice
elif [ -x "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/soffice" ]; then
  soffice="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/soffice"
else
  echo 'LibreOffice (soffice) is required to validate the Word version; set SOFFICE to its path.' >&2
  exit 1
fi

pandoc "$source" --from markdown --lua-filter "$root/scripts/resume/print.lua" \
  --reference-doc "$root/scripts/resume/reference.docx" \
  --output "$tmp/Resume.docx"
pandoc "$source" --from markdown --lua-filter "$root/scripts/resume/print.lua" \
  --pdf-engine=xelatex --include-in-header "$root/scripts/resume/print.tex" \
  -V documentclass=article -V fontsize=11pt -V papersize=letter \
  -V geometry:margin=0.75in --output "$tmp/Resume.pdf"

mkdir "$tmp/word"
"$soffice" "-env:UserInstallation=file://$tmp/profile" --headless --convert-to pdf \
  --outdir "$tmp/word" "$tmp/Resume.docx" > "$tmp/word-render.log" 2>&1 || {
  cat "$tmp/word-render.log" >&2
  exit 1
}
if [ ! -f "$tmp/word/Resume.pdf" ]; then
  cat "$tmp/word-render.log" >&2
  echo 'Word document could not be rendered for validation.' >&2
  exit 1
fi
python3 "$root/scripts/resume/validate.py" "$source" "$tmp/Resume.pdf" \
  "$tmp/Resume.docx" "$tmp/word/Resume.pdf" "$root/scripts/resume/print.lua"
cp "$tmp/Resume.docx" "$output/Resume.docx"
cp "$tmp/Resume.pdf" "$output/Resume.pdf"
echo "Updated Resume.docx and Resume.pdf."
