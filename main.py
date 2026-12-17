import httpx
import dotenv
from pathlib import Path
import dotenv
import sys
from urllib.parse import urljoin


def load_dotenv():
    configdir = Path.home() / "todocli" / ".config"
    configdir.mkdir(parents=True, exist_ok=True)
    configpath = configdir / ".env"
    configpath.touch(exist_ok=True)

    return dotenv.dotenv_values(configpath), configpath

def save_dotenv(vals: dict, path: Path, silent: bool=False):
    path.touch(exist_ok=True)
    print("Saving config... " if not silent else "", end="")
    for key, value in vals.items():
        if value is not None:
            dotenv.set_key(path, key, str(value))
    print("Done!\n" if not silent else "", end="")

def conn_test(config):
    server = config.get("server")
    if not server:
        return False
    try:
        r = httpx.get(server)
        r.raise_for_status()
        j = r.json()
        return j.get("server_online") is True
    except (httpx.HTTPStatusError, httpx.RequestError, ValueError):
        return False

def get_todos(config):
    url = urljoin(config["server"], "todos") # we have to assume
    r = httpx.get(url)
    j = r.json()
    return [(n, t) for n, t in enumerate(j) if t['completed']]

def complete_task(config):
    url = urljoin()

def print_todos(config):
        print("Todos")
        print("-----")
        print("\n".join(f"{n + 1}. {t['task']}" for n, t in get_todos(config)))

def main():
    config, path = load_dotenv()
    print("Todo API Cli")
    print("-" * 30)
    print("Made by Archie Aird")
    if not "server" in config:
        print("Server not defined in config!")
        server = input("What server would you like to use? ")
        config["server"] = server
    print("Connection test... ", end="")
    r = conn_test(config)
    if r:
        print("Success. Saving config.")
        save_dotenv(config, path)
    else:
        print("Faliure.\nGoodbye...")
        sys.exit()
    print_todos(config)
    

if __name__ == "__main__":
    main()