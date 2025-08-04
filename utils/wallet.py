
from eth_account import Account

def generate_wallets(count):
    wallets = []
    for _ in range(count):
        acct = Account.create()
        wallets.append({
            "private_key": acct.key.hex(),
            "address": acct.address
        })
    return wallets
