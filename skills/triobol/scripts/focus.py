"""Read-only selectors for Python development. Never import target modules."""
import ast
from collections import deque
from pathlib import Path
import re
import sys


def find(needle, names):
    count = 0
    root = Path.cwd().resolve()
    for name in names:
        path = Path(name).resolve()
        if (not path.is_relative_to(root) or path.suffix != '.py'
                or not path.is_file() or path.stat().st_size > 2_000_000):
            raise ValueError
        tree = ast.parse(path.read_bytes())
        for node in ast.walk(tree):
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                if needle.casefold() in node.name.casefold():
                    count += 1
                    if count <= 24:
                        print(f'{path.relative_to(root)}:{node.lineno}-{node.end_lineno} {node.name}')
    if count > 24:
        print(f'... {count-24} more matches. Narrow the query.')
    if not count:
        print('No definition matched. Check callers or broaden the search.')
    return 0 if count else 1


def tests(lines, *, compact=False):
    """Suppress routine success lines and preserve unusual output and final status."""
    head, tail = [], deque(maxlen=12)
    hidden = failures = headers = 0
    names = []
    ran = status = None
    for raw in lines:
        line = raw.rstrip()
        if line.lstrip().startswith(('FAIL:', 'ERROR:', 'FAILED', 'Traceback (most recent call last):')):
            line = line.lstrip()
            failures += 1
        elif ran is None and re.fullmatch(r'\S+ \([^)]+\) \.\.\. ok', line):
            hidden += 1
            continue
        if not line or re.fullmatch('[-=]{5,}', line):
            continue
        summary = re.fullmatch(r'Ran (\d+) tests? in \d+(?:\.\d+)?s', line)
        if summary:
            if ran is not None:
                failures += 1
            ran = summary[1]
            status = None
        elif ran is not None:
            ok = re.fullmatch(
                r'OK(?: \((?:skipped=\d{1,12}|expected failures=\d{1,12}|skipped=\d{1,12}, expected failures=\d{1,12})\))?',
                line)
            status = line if status is None and ok else None
            if status is None:
                failures += 1
        if line.startswith(('FAIL:', 'ERROR:')):
            headers += 1
            if len(names) < 8:
                method = re.match(r'(?:FAIL|ERROR): (test\w{0,75})(?:\s|$)', line, re.ASCII)
                names.append(line.split(':', 1)[0] + ': ' + (method[1] if method else '[unnamed]'))
            continue
        if line.endswith((' ... FAIL', ' ... ERROR', ' ... unexpected success')):
            failures += 1
        if len(line) > 260:
            line = line[:120] + ' ... [clipped] ... ' + line[-100:]
        if len(head) < 12:
            head.append(line)
        else:
            tail.append(line)
    # Only shorten a complete, clean run. Keep every diagnostic path unchanged.
    if (compact and not failures and not headers and status == 'OK' and ran
            and len(ran) <= 12 and int(ran) == hidden > 0 and len(head) == 2):
        print(*head)
        return 0
    print(f'Routine passes omitted: {hidden}. Diagnostic preview (first/last 12 lines).')
    if headers:
        print(f'Failure headers: {headers} ({headers - len(names)} omitted)', *names)
    for line in head + list(tail):
        print(line)
    other = sum(int(value) for value in re.findall(r'=(\d+)', status or ''))
    if (not ran or len(ran) > 12 or int(ran) < max(1, hidden + other)
            or not status or failures or headers):
        print('Failure or incomplete summary. Inspect original diagnostics.')
        return 1
    return 0


def main(args):
    if args == ['tests']:
        return tests(sys.stdin)
    if len(args) >= 3 and args[0] == 'find' and args[1].strip():
        try:
            return find(args[1], args[2:])
        except (ValueError, SyntaxError, OSError, RuntimeError, UnicodeError):
            print('Cannot index source. Use a local Python file and inspect errors directly.')
            return 2
    print('Usage: focus.py tests | find NAME FILE.py ...')
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
