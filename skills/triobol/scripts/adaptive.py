"""Select a built-in display mode from the offline release bundle."""
import json
from pathlib import Path
import sys

if __package__:
    from . import focus
else:
    import focus


POLICY = Path(__file__).resolve().parents[1] / 'policy.json'


def unique_fields(fields):
    obj = dict(fields)
    if len(obj) != len(fields):
        raise ValueError
    return obj


def mode(path=POLICY):
    try:
        if path.is_symlink() or not path.is_file():
            return 'focus'
        with path.open('rb') as handle:
            payload = handle.read(257)
        if len(payload) <= 256:
            policy = json.loads(payload.decode('utf-8'), object_pairs_hook=unique_fields)
            if policy == {'version': 1, 'tests': 'compact'} and type(policy['version']) is int:
                return 'compact'
    except (OSError, ValueError, RecursionError):
        pass
    return 'focus'


def main(args):
    if args != ['tests']:
        print('Usage: adaptive.py tests', file=sys.stderr)
        return 2
    return focus.tests(sys.stdin, compact=mode() == 'compact')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
