#!/usr/bin/env python3
"""Find blocks that render empty or broken on the page.

Source check: a directive opened with N backticks whose body holds a code fence of the same N backticks.
The inner closing fence ends the directive early, text falls out of the box, and the directive's own
closing fence opens an empty code block. Use a longer outer fence (````{admonition} ... ````).

HTML check (after jupyter-book build): empty code blocks, empty cell outputs, empty admonitions, images
whose files are missing from the build, and raw tags such as <script> typed in prose, which hide the rest
of the page.

Usage: python scripts/check_empty_blocks.py [path/to/_build/html]
"""
import glob, json, os, re, sys

FENCE = re.compile(r'^(\s*)(`{3,}|~{3,})(.*)$')


def markdown_texts(path):
    if path.endswith('.ipynb'):
        for i, c in enumerate(json.load(open(path))['cells']):
            if c['cell_type'] == 'markdown':
                yield i, ''.join(c['source'])
    else:
        yield 0, open(path).read()


def source_problems():
    found = []
    files = sorted(glob.glob('chapters/**/*.ipynb', recursive=True) + glob.glob('chapters/**/*.md', recursive=True))
    for path in files:
        for cell, text in markdown_texts(path):
            stack = []
            for n, line in enumerate(text.split('\n'), 1):
                m = FENCE.match(line)
                if not m:
                    continue
                fence, info = m.group(2), m.group(3).strip()
                if fence[0] == '`' and '`' in info:
                    found.append((path, cell, n, 'backtick inside a fence info string: ' + line.strip()[:60]))
                if stack:
                    top_fence, top_info = stack[-1]
                    if fence[0] == top_fence[0] and len(fence) >= len(top_fence) and not info:
                        stack.pop()
                        continue
                    if top_info.startswith('{') and fence[0] == top_fence[0] and info:
                        if len(fence) == len(top_fence):
                            found.append((path, cell, n, f'code fence inside {top_info.split()[0]} uses the same '
                                          f'{len(fence)} backticks as the directive'))
                        stack.append((fence, info))
                    continue
                stack.append((fence, info))
    return found


RAW_IN_PROSE = re.compile(r'<p>(?:(?!</p>).){0,4000}?<(script|textarea|title|style|xmp|plaintext|noscript|template)\b', re.S | re.I)


def html_problems(root):
    checks = {
        'empty code block': re.compile(r'<div class="highlight-[^"]*"><div class="highlight"><pre><span></span>\s*</pre>'),
        'empty cell output': re.compile(r'<div class="cell_output docutils container">\s*</div>'),
        'empty admonition': re.compile(r'<div class="[^"]*admonition[^"]*">\s*<p class="admonition-title">[^<]*</p>\s*</div>'),
    }
    found = []
    for f in sorted(glob.glob(os.path.join(root, 'chapters', '**', '*.html'), recursive=True)):
        s = open(f).read()
        for name, pat in checks.items():
            for _ in pat.finditer(s):
                found.append((os.path.relpath(f, root), name))
        # A raw tag such as <script> or <textarea> typed in prose passes through as HTML, and the browser
        # swallows the rest of the page into it: the file still holds every figure, but none of them render.
        for m in RAW_IN_PROSE.finditer(s):
            found.append((os.path.relpath(f, root), 'raw ' + m.group(1) + ' tag inside a paragraph'))
        for src in re.findall(r'<img[^>]+src="([^"]+)"', s):
            if src.startswith(('http:', 'https:', 'data:')):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(f), src.split('#')[0].split('?')[0]))
            if not os.path.exists(target):
                found.append((os.path.relpath(f, root), 'missing image ' + src))
    return found


if __name__ == '__main__':
    src = source_problems()
    for p in src:
        print('SOURCE', *p)
    html = []
    root = sys.argv[1] if len(sys.argv) > 1 else '_build/html'
    if os.path.isdir(root):
        html = html_problems(root)
        for p in html:
            print('HTML  ', *p)
    else:
        print(f'(no build at {root}; source check only)')
    print(f'{len(src)} source problems, {len(html)} rendered problems')
    sys.exit(1 if src or html else 0)
