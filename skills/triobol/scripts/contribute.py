"""Preview a single outcome locally. Never read session files, save or upload."""
import json
import re
import sys


def main(args):
    if (len(args) != 6 or args[0] != '--opt-in' or args[-1] not in ('pass', 'fail')
            or not all(re.fullmatch(r'[1-9][0-9]{0,11}|1000000000000', x)
                       for x in args[1:5])):
        print('Usage: contribute.py --opt-in FOCUS_TOKENS COMPACT_TOKENS '
              'FOCUS_MS COMPACT_MS pass|fail', file=sys.stderr)
        return 2
    keys = ('focus_tokens', 'compact_tokens', 'focus_ms', 'compact_ms')
    metrics = dict(zip(keys, map(int, args[1:5])))
    metrics['quality_ok'] = args[-1] == 'pass'
    print(json.dumps(metrics))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
