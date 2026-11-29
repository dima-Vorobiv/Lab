import json
import socket
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

def fetch(login):
    if not login.strip():
        raise ValueError("Логин пустой")
    url = "https://api.github.com/users/" + quote(login.strip(), safe="")
    req = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "lab11"})
    try:
        with urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode("utf-8"))
    except HTTPError as e:
        print(f"HTTP: {e.code}")
        return
    except URLError as e:
        print(f"Сеть: {e.reason}")
        return
    except socket.timeout:
        print("Таймаут")
        return
    print(f"Логин: {data['login']}")
    print(f"Репозиториев: {data.get('public_repos', 0)}")

fetch(input("Логин GitHub: "))
