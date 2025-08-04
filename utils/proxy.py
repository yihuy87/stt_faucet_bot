
import requests
import random

def get_free_proxy_list():
    try:
        response = requests.get("https://api.proxyscrape.com/?request=getproxies&proxytype=http&timeout=3000&country=all&ssl=yes")
        return list(set(response.text.strip().split("\n")))
    except Exception:
        return []

def get_working_proxy():
    proxies = get_free_proxy_list()
    random.shuffle(proxies)
    for proxy in proxies:
        if test_proxy(proxy):
            return proxy
    return None

def test_proxy(proxy):
    try:
        r = requests.get("https://api.ipify.org?format=json", proxies={
            "http": f"http://{proxy}",
            "https": f"http://{proxy}"
        }, timeout=10)
        return r.status_code == 200
    except:
        return False
