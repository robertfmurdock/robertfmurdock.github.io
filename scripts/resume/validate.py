#!/usr/bin/env python3
"""Check the rendered downloads before replacing the published files."""
import difflib
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path


def run(*args):
    return subprocess.check_output(args, text=True)


def normalize(text):
    # Disregard line wrapping, typography, and discretionary hyphens.
    return ''.join(c for c in unicodedata.normalize('NFKC', text).casefold() if c.isalnum())


def fail(message):
    raise SystemExit(f'Resume validation failed: {message}')


source, pdf, docx, word_pdf, lua = sys.argv[1:]
expected = normalize(run('pandoc', source, '--lua-filter', lua, '-t', 'plain'))
if not expected:
    fail('source has no text')

for label, text in [
    ('PDF', run('pdftotext', '-raw', pdf, '-')),
    ('Word', run('pandoc', docx, '-t', 'plain')),
    ('rendered Word', run('pdftotext', '-raw', word_pdf, '-')),
]:
    actual = normalize(text)
    if actual != expected:
        match = difflib.SequenceMatcher(None, expected, actual, autojunk=False)
        change = next(op for op in match.get_opcodes() if op[0] != 'equal')
        _, start, end, other_start, other_end = change
        fail(f'{label} text differs from the source near '
             f'{expected[max(0, start - 25):end + 25]!r}; '
             f'output has {actual[max(0, other_start - 25):other_end + 25]!r}')

for label, path in [('PDF', pdf), ('rendered Word', word_pdf)]:
    xml = run('pdftotext', '-bbox', path, '-')
    tree = ET.fromstring(xml)
    ns = {'x': 'http://www.w3.org/1999/xhtml'}
    pages = tree.findall('.//x:page', ns)
    if len(pages) != 2:
        fail(f'{label} has {len(pages)} pages; expected two')
    for number, page in enumerate(pages, 1):
        width, height = float(page.get('width')), float(page.get('height'))
        words = []
        for word in page.findall('.//x:word', ns):
            box = tuple(float(word.get(key)) for key in ('xMin', 'yMin', 'xMax', 'yMax'))
            x1, y1, x2, y2 = box
            if x1 < 20 or y1 < 20 or x2 > width - 20 or y2 > height - 20:
                fail(f'{label} page {number} has text outside its safe margins: {word.text!r}')
            for previous, (a, b, c, d) in words:
                if min(x2, c) - max(x1, a) > 1 and min(y2, d) - max(y1, b) > 1:
                    fail(f'{label} page {number} has overlapping text: {previous!r}, {word.text!r}')
            words.append((word.text, box))
        page_text = ' '.join(word.text or '' for word in page.findall('.//x:word', ns))
        if number == 1 and 'Career History' in page_text:
            fail(f'{label} starts career history on page one')
        if number == 2 and 'Career History' not in page_text:
            fail(f'{label} does not start career history on page two')

print('Validated two pages, text coverage, margins, and text overlap in both downloads.')
