
from web3 import Web3
from eth_account import Account

def send_stt(wallet, to_address, amount, rpc_url):
    try:
        web3 = Web3(Web3.HTTPProvider(rpc_url))
        acct = Account.from_key(wallet['private_key'])
        nonce = web3.eth.get_transaction_count(acct.address)
        tx = {
            "to": to_address,
            "value": web3.to_wei(amount, 'ether'),
            "gas": 21000,
            "gasPrice": web3.eth.gas_price,
            "nonce": nonce,
            "chainId": web3.eth.chain_id
        }
        signed_tx = acct.sign_transaction(tx)
        tx_hash = web3.eth.send_raw_transaction(signed_tx.rawTransaction)
        print(f"✅ Kirim 0.4 STT: https://explorer.testnet.somnia.network/tx/{web3.to_hex(tx_hash)}")
    except Exception as e:
        print(f"❌ Gagal kirim STT: {str(e)}")
