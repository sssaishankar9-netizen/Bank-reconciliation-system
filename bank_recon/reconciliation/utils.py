from .models import Transaction

def match_transactions():
    bank = Transaction.objects.filter(source='bank')
    ledger = Transaction.objects.filter(source='ledger')

    matched = []
    unmatched = []

    for b in bank:
        found = False
        for l in ledger:
            if b.amount == l.amount and b.date == l.date:
                matched.append((b, l))
                found = True
                break
        if not found:
            unmatched.append(b)

    return matched, unmatched
