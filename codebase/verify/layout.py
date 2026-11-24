"""Check the built paper: clean log, body within 4 pages, no banned terms, no British spellings,
no template text, and no sentence over 40 words."""
import re
import subprocess
import sys
from pathlib import Path

PAPER = Path(__file__).resolve().parents[2] / 'paper'
BANNED = ['retention', 'difficulty', 'robustness', 'damage', 'gap', 'setting', 'context', 'conditions?', 'band',
          'ultra-fine-grained', 'UFGIR', 'UFG', 'lose', 'loses', 'sits?', 'flips?', 'tracks?',
          'follows?', 'CKA']
BRITISH = r'\b\w+(isation|ise[sd]?|ising|our|ours)\b|\b(whilst|amongst|centre|behaviour|colour)\b'
ALLOWED_OUR = {'our', 'ours', 'four', 'hour', 'hours', 'your', 'yours', 'noise', 'otherwise', 'precise',
               'concise', 'exercise', 'rise', 'raise', 'raised', 'raises', 'promise', 'premise', 'expertise'}
errors = []


def pdf_text(page=None):
    args = ['pdftotext'] + (['-f', str(page), '-l', str(page)] if page else []) + [str(PAPER / 'main.pdf'), '-']
    return subprocess.run(args, capture_output=True, text=True, check=True).stdout


def short_endings(last_page):
    """Paragraph-ending lines of one or two words on the body pages; captions are exempt."""
    html = subprocess.run(['pdftotext', '-bbox-layout', '-f', '1', '-l', str(last_page), str(PAPER / 'main.pdf'), '-'],
                          capture_output=True, text=True, check=True).stdout
    found = []
    for page, body in enumerate(html.split('<page ')[1:], 1):
        for block in re.findall(r'<block[^>]*>(.*?)</block>', body, re.S):
            lines = [re.findall(r'>([^<]+)</word>', line) for line in re.findall(r'<line[^>]*>(.*?)</line>', block, re.S)]
            lines = [line for line in lines if line]
            if len(lines) < 2 or lines[0][0] in ('Figure', 'Table') or len(lines[-2]) < 6:
                continue
            if len(lines[-1]) <= 2 and lines[-1][-1].endswith('.'):
                found.append((page, ' '.join(lines[-1])))
    return found


def main():
    log = (PAPER / 'main.log').read_text(errors='ignore')
    for pattern in [r'^!', r'undefined', r'Overfull \\hbox']:
        for line in re.findall(f'.*{pattern}.*', log, re.M):
            errors.append(f'log: {line.strip()}')
    pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(PAPER / 'main.pdf')],
                                                             capture_output=True, text=True).stdout).group(1))
    ref_page = next(p for p in range(1, pages + 1) if re.search(r'^References$', pdf_text(p), re.M))
    if ref_page > 5:
        errors.append(f'body runs past page 4: References start on page {ref_page}')
    text = pdf_text()
    appendix = re.search(r'^A\. \w', text[text.index('\nReferences\n'):], re.M)
    body = text[:text.index('\nReferences\n')] + (text[text.index('\nReferences\n') + appendix.start():] if appendix else '')
    if '[?]' in text or '??' in text:
        errors.append('unresolved reference marker in the PDF')
    for term in BANNED:
        for match in re.findall(rf'\b{term}\b', body.replace('Track', '').replace('as follows', '')):
            errors.append(f'banned term in body: {match}')
    for match in re.finditer(BRITISH, body, re.I):
        if match.group(0).lower() not in ALLOWED_OUR and not match.group(0).lower().endswith(('precise', 'wise')):
            errors.append(f'possible British spelling: {match.group(0)}')
    for pattern, reason in [(r', not \w+( \w+)?\.', 'an "X, not Y." ending'), (r'\bIt does\.', 'a two-word dramatic sentence'),
                            (r'several-fold|several times', 'a vague multiplier')]:
        for match in re.findall(pattern, body):
            errors.append(f'{reason} in body')
    therefore = len(re.findall(r'\btherefore\b', body))
    if therefore > 2:
        errors.append(f'"therefore" used {therefore} times in the body')
    for page, last in short_endings(ref_page):
        errors.append(f'page {page}: paragraph ends on a short line: {last!r}')
    if 'Author Guidelines' in text:
        errors.append('template text left in the PDF')
    longest = 0
    for name in sorted((PAPER / 'sec').glob('*.tex')):
        source = re.sub(r'(?<!\\)%.*', '', name.read_text())
        source = re.sub(r'\\begin\{(figure|table)\*?\}.*?\\end\{\1\*?\}', ' ', source, flags=re.S)
        source = re.sub(r'\\(input|label|section|subsection|paragraph|cite|cref|Cref|V)\{[^}]*\}', ' x ', source)
        for sentence in re.split(r'(?<=[.?!])\}?\s+', source.replace('\n', ' ')):
            words = len(sentence.split())
            longest = max(longest, words)
            if words > 40:
                errors.append(f'{name.name}: sentence of {words} words: {sentence[:80]}')
    print(f'References start on page {ref_page} of {pages}; longest sentence {longest} words')
    if errors:
        print('\n'.join(errors))
        sys.exit(f'{len(errors)} layout problems')


if __name__ == '__main__':
    main()
