#!/usr/bin/env python3
"""Check links in current contributor and learner documentation.

We check explicit Markdown links outside code examples. Prose and historical
records can name past files or illustrate paths to create; those mentions are
not navigable links and should not turn into spurious release requirements.
"""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
CURRENT = [
    'README.md', 'CONTRIBUTING.md', 'ARCHITECTURE.md',
    'docs/FOR_STUDENTS.md', 'docs/FAQ.md', 'docs/WRITING_TUTORIALS.md',
    'docs/PUBLISHING.md', 'docs/REPORTING_A_PROBLEM.md',
    'docs/dev-scripts-explained.md',
    'planning/README.md', 'planning/IMPLEMENTATION.md',
]
LINK = re.compile(r'!?\[[^\]]*\]\((<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\)')


def problems_in(path: Path) -> list[str]:
    problems = []
    fence = None
    for number, line in enumerate(path.read_text().splitlines(), 1):
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            run = marker.group(1)
            if fence is None:
                fence = run
            elif run[0] == fence[0] and len(run) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        for raw in LINK.findall(line):
            target = urlsplit(raw.strip('<>'))
            if target.scheme or target.netloc or not target.path:
                continue
            destination = (path.parent / unquote(target.path)).resolve()
            if not destination.exists():
                problems.append(f'{path}:{number}: missing link target {raw}')
    return problems


def main() -> int:
    problems = []
    for name in CURRENT:
        path = ROOT / name
        if not path.is_file():
            problems.append(f'Missing current document: {name}')
        else:
            problems.extend(problems_in(path))
    for problem in problems:
        print(problem)
    if not problems:
        print('Current documentation links resolve.')
    return bool(problems)


if __name__ == '__main__':
    raise SystemExit(main())
