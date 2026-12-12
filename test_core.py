import json
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from core import Bank, run_demo
from api.demo import handler

class TransferTests(unittest.TestCase):
    def setUp(self):
        self.bank = Bank()
    def tearDown(self):
        self.bank.close()
    def test_failure_rolls_back_and_retry_is_idempotent(self):
        with self.assertRaises(RuntimeError):
            self.bank.transfer('k', 'A', 'B', 12000, simulate_failure=True)
        self.assertEqual(self.bank.report()['accounts'][0]['balance_minor'], 100000)
        self.assertEqual(self.bank.transfer('k', 'A', 'B', 12000), 'committed')
        self.assertEqual(self.bank.transfer('k', 'A', 'B', 12000), 'duplicate')
        with self.assertRaises(ValueError):
            self.bank.transfer('k', 'A', 'B', 13000)
        report = self.bank.report()
        self.assertEqual(report['committed_transfers'], 1)
        self.assertTrue(report['balanced'] and report['accounts_reconciled'])
    def test_invalid_transfer_preserves_balance(self):
        for amount in (-1, 0, True, 100001):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                self.bank.transfer('x', 'A', 'B', amount)
        self.assertEqual(self.bank.report()['accounts'][0]['balance_minor'], 100000)
    def test_public_demo_is_isolated(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}/api/demo'
            for _ in range(2):
                with urllib.request.urlopen(urllib.request.Request(url, data=b'')) as response:
                    events = json.load(response)['events']
                    self.assertEqual([e['result'] for e in events], ['rolled back', 'committed', 'duplicate'])
                    self.assertEqual(events[-1]['state']['committed_transfers'], 1)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

if __name__ == '__main__':
    unittest.main()
