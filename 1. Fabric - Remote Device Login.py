#This is to test the ssh connectivity between two devices in a virtualized system on the same network
import getpass
from fabric import Connection, Config

username = input("Enter username: ")
password = getpass.getpass(f"Enter password for {username}: ")

config = Config(overrides={"sudo": {"password": password}})

# Sample lab IP (Ubuntu VM / Network Device)
hosts = ["192.168.10.3","192.168.10.4"]

commands = [
    "hostname",
    "ip a",
    "ip route",
]

for host in hosts:
    print(f"\n--- Connecting to {host} ---")
    try:
        conn = Connection(
            host,
            user=username,
            connect_kwargs={"password": password},
            config=config,
        )
        for cmd in commands:
            result = conn.run(cmd, hide=True)
            print(f"\n$ {cmd}\n{result.stdout.strip()}")
        conn.close()
    except Exception as e:
        print(f"Connection failed for {host}: {e}")
