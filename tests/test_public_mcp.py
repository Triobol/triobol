"""Black-box public MCP protocol checks using only Python's standard library."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


SERVER = Path(__file__).resolve().parents[1] / 'mcp-free' / 'triobol.py'
SECRET = 'PRIVATE_SYNTHETIC_DO_NOT_ECHO'
CLARIFY = dict(kind='feature', goal='explicit', criteria='inferred')
REVIEW = dict(kind='repair', checks='pass', outcome='different')


def message(method, params, number=None):
    request = dict(jsonrpc='2.0', method=method, params=params)
    if number is not None:
        request['id'] = number
    return json.dumps(request, separators=(',', ':'))


def call(number, name, arguments):
    return message('tools/call', dict(name=name, arguments=arguments), number)


class PublicMcp(unittest.TestCase):
    def exchange(self, requests):
        hello = message('initialize', dict(protocolVersion='2025-06-18', capabilities={},
                        clientInfo=dict(name='offline-test', version='1.0')), 1)
        lines = [hello, message('notifications/initialized', {}), *requests]
        process = subprocess.run([sys.executable, '-I', '-B', str(SERVER), 'serve'],
                                 cwd=SERVER.parent, env={}, input='\n'.join(lines) + '\n',
                                 capture_output=True, encoding='utf-8', timeout=10)
        self.assertNotIn(SECRET, process.stdout + process.stderr)
        self.assertNotIn('Traceback', process.stdout + process.stderr)
        self.assertEqual(process.returncode, 0)
        replies = [json.loads(line) for line in process.stdout.splitlines()]
        self.assertEqual(len(replies), 1 + len(requests))
        for reply in replies:
            self.assertEqual(reply['jsonrpc'], '2.0')
            self.assertIn('id', reply)
            self.assertNotEqual('result' in reply, 'error' in reply)
        self.assertEqual(replies[0]['id'], 1)
        self.assertEqual(replies[0]['result']['protocolVersion'], '2025-06-18')
        self.assertIn('tools', replies[0]['result']['capabilities'])
        return replies[1:]

    def rejected(self, reply):
        if 'error' in reply:
            self.assertIs(type(reply['error']['code']), int)
        else:
            self.assertIs(reply['result'].get('isError'), True)
            self.assertNotIn('structuredContent', reply['result'])

    def test_discovery_exposes_only_the_two_fixed_label_tools(self):
        reply, = self.exchange([message('tools/list', {}, 2)])
        self.assertEqual(reply['id'], 2)
        tools = reply['result']['tools']
        self.assertCountEqual([item['name'] for item in tools], ['clarify_task', 'review_result'])
        for item in tools:
            self.assertIs(item['annotations']['readOnlyHint'], True)
            self.assertIs(item['annotations']['openWorldHint'], False)
            self.assertIs(item['annotations']['destructiveHint'], False)
            schema = item['inputSchema']
            fields = CLARIFY if item['name'] == 'clarify_task' else REVIEW
            self.assertEqual(set(schema['properties']), set(fields))
            self.assertCountEqual(schema['required'], fields.keys())
            self.assertIs(schema['additionalProperties'], False)

    def test_valid_calls(self):
        cases = [('clarify_task', CLARIFY), ('review_result', REVIEW),
                 ('clarify_task', dict(kind='resume', goal='conflict', criteria='unknown')),
                 ('review_result', dict(kind='feature', checks='fail', outcome='matched'))]
        replies = self.exchange([call(i, name, args) for i, (name, args) in enumerate(cases, 2)])
        hints = ('observable example', 'first difference', 'conflicting requirement', 'first failing check')
        for index, (reply, hint) in enumerate(zip(replies, hints, strict=True), 2):
            self.assertEqual(reply['id'], index)
            self.assertFalse(reply['result'].get('isError', False))
            self.assertIn(hint, reply['result']['content'][0]['text'])

    def test_invalid_labels_and_unapproved_fields_are_never_echoed(self):
        requests = []
        for name, valid in (('clarify_task', CLARIFY), ('review_result', REVIEW)):
            inputs = [dict(valid, approved=True), dict(valid, raw=SECRET)]
            for key in valid:
                inputs.extend([dict(valid, **{key: SECRET}), dict(valid, **{key: [SECRET]}),
                               {k: v for k, v in valid.items() if k != key}])
            for data in inputs:
                requests.append(call(len(requests) + 2, name, data))
        requests.append(call(len(requests) + 2, SECRET, CLARIFY))
        requests.append(message('tools/call', dict(name='review_result', arguments=REVIEW,
                                                   approved=True, raw=SECRET), len(requests) + 2))
        for index, reply in enumerate(self.exchange(requests), 2):
            self.assertEqual(reply['id'], index)
            self.rejected(reply)

    def test_duplicate_labels_are_rejected_even_if_final_value_is_valid(self):
        requests = []
        for name, valid in (('clarify_task', CLARIFY), ('review_result', REVIEW)):
            for key in valid:
                original = call(len(requests) + 2, name, valid)
                field = json.dumps(key) + ':'
                requests.append(original.replace(field, field + json.dumps(SECRET) + ',' + field, 1))
        for reply in self.exchange(requests):
            self.assertIsNone(reply['id'])
            self.rejected(reply)

    def test_malformed_and_oversized_lines_do_not_poison_the_next_call(self):
        replies = self.exchange([SECRET, SECRET * 4000, call(2, 'clarify_task', CLARIFY)])
        for invalid in replies[:2]:
            self.assertIsNone(invalid['id'])
            self.rejected(invalid)
        self.assertEqual(replies[2]['id'], 2)
        self.assertIs(replies[2]['result']['isError'], False)


if __name__ == '__main__':
    unittest.main()
