
import os
import time
import random
from utils.wallet import generate_wallets
from utils.proxy import get_working_proxy
from utils.faucet import claim_faucet
from utils.transfer import send_stt
from dotenv import load_dotenv

load_dotenv()

MAIN_WALLET = os.getenv("MAIN_WALLET")
RPC_URL = os.getenv("RPC_URL")

def auto_claim_and_send_stt(count=1000):
    wallets = generate_wallets(count)
    for i, wallet in enumerate(wallets, 1):
        proxy = get_working_proxy()
        print(f"[{i}] Proses: {wallet['address']} (proxy: {proxy})")
        success = claim_faucet(wallet, proxy)
        if not success:
            continue
        print(f"[{i}] Menunggu saldo masuk...")
        time.sleep(random.uniform(15, 30))
        send_stt(wallet, MAIN_WALLET, 0.4, RPC_URL)
        time.sleep(random.uniform(3, 7))

if __name__ == "__main__":
    auto_claim_and_send_stt()
