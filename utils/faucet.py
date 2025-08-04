
import requests

def claim_faucet(wallet, proxy):
    try:
        r = requests.post("https://testnet.somnia.network/api/faucet", json={
            "address": wallet['address']
        }, proxies={
            "http": f"http://{proxy}",
            "https": f"http://{proxy}"
        }, timeout=15)
        if r.status_code == 200 and "success" in r.text.lower():
            print(f"✅ Faucet berhasil: {wallet['address']}")
            return True
        print(f"❌ Gagal klaim faucet: {r.text}")
    except Exception as e:
        print(f"❌ Gagal klaim faucet: {{'error': "{str(e)}"}}")
    return False
