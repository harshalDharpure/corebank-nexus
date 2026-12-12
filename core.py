"""Synthetic transfer engine. Amounts are integer minor currency units."""
import sqlite3


class Bank:
    def __init__(self):
        self.db = sqlite3.connect(':memory:')
        self.db.executescript('''
            CREATE TABLE accounts (id TEXT PRIMARY KEY, opening INTEGER NOT NULL, balance INTEGER NOT NULL CHECK(balance >= 0));
            CREATE TABLE transfers (id TEXT PRIMARY KEY, source TEXT NOT NULL, destination TEXT NOT NULL, amount INTEGER NOT NULL);
            CREATE TABLE entries (transfer_id TEXT NOT NULL, account_id TEXT NOT NULL, delta INTEGER NOT NULL);
            INSERT INTO accounts VALUES ('A', 100000, 100000), ('B', 50000, 50000);
        ''')

    def transfer(self, key, source, destination, amount, simulate_failure=False):
        if not all(isinstance(x, str) and x for x in (key, source, destination)) or source == destination:
            raise ValueError('Invalid identifiers or identical accounts')
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError('Amount must be a positive integer')
        prior = self.db.execute('SELECT source,destination,amount FROM transfers WHERE id=?', (key,)).fetchone()
        if prior:
            if prior != (source, destination, amount):
                raise ValueError('Idempotency key already used with different parameters')
            return 'duplicate'
        with self.db:
            accounts = dict(self.db.execute('SELECT id,balance FROM accounts WHERE id IN (?,?)', (source, destination)))
            if source not in accounts or destination not in accounts:
                raise ValueError('Unknown account')
            if accounts[source] < amount:
                raise ValueError('Insufficient synthetic funds')
            self.db.execute('UPDATE accounts SET balance=balance-? WHERE id=?', (amount, source))
            if simulate_failure:
                raise RuntimeError('Injected failure after debit')
            self.db.execute('UPDATE accounts SET balance=balance+? WHERE id=?', (amount, destination))
            self.db.execute('INSERT INTO transfers VALUES (?,?,?,?)', (key, source, destination, amount))
            self.db.executemany('INSERT INTO entries VALUES (?,?,?)', [(key, source, -amount), (key, destination, amount)])
        return 'committed'

    def report(self):
        accounts = [{'id': row[0], 'balance_minor': row[1]} for row in self.db.execute('SELECT id,balance FROM accounts ORDER BY id')]
        count = self.db.execute('SELECT count(*) FROM transfers').fetchone()[0]
        ledger_sum = self.db.execute('SELECT coalesce(sum(delta),0) FROM entries').fetchone()[0]
        mismatches = self.db.execute('SELECT count(*) FROM accounts a WHERE a.balance != a.opening + coalesce((SELECT sum(e.delta) FROM entries e WHERE e.account_id=a.id),0)').fetchone()[0]
        return {'accounts': accounts, 'committed_transfers': count, 'ledger_sum_minor': ledger_sum, 'accounts_reconciled': mismatches == 0, 'balanced': ledger_sum == 0}

    def close(self):
        self.db.close()


def run_demo():
    bank = Bank()
    try:
        events = []
        try:
            bank.transfer('transfer-1', 'A', 'B', 12000, simulate_failure=True)
        except RuntimeError:
            events.append({'step': 'Injected failure', 'result': 'rolled back', 'state': bank.report()})
        events.append({'step': 'Retry transfer', 'result': bank.transfer('transfer-1', 'A', 'B', 12000), 'state': bank.report()})
        events.append({'step': 'Repeat request', 'result': bank.transfer('transfer-1', 'A', 'B', 12000), 'state': bank.report()})
        return {'events': events, 'currency_note': 'Amounts are fictional integer minor units.', 'limitation': 'In-memory single-database simulation; not a distributed saga or real bank.'}
    finally:
        bank.close()
