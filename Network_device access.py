import paramiko
import time
import os
from datetime import datetime
from getpass import getpass

# Sample device inventory (Replace with your lab or target IPs)
DEVICES = [
    {"hostname": "CORE-SW-01", "ip": "192.168.1.10", "vendor": "cisco_ios"},
    {"hostname": "EDGE-FW-01", "ip": "192.168.1.20", "vendor": "fortinet"},
]

# Pre/Post upgrade validation commands by vendor
COMMANDS = {
    "cisco_ios": [
        "show version | include uptime|System image",
        "show ip interface brief",
        "show ip bgp summary",
        "show ip ospf neighbor",
        "show processes cpu | include CPU utilization",
    ],
    "fortinet": [
        "get system status",
        "get system performance status",
        "get router info bgp summary",
        "get router info ospf neighbor",
    ],
}


def run_health_check(device, username, password, stage="PRE"):
    """Connects via SSH, executes health-check commands, and saves output."""
    hostname = device["hostname"]
    ip = device["ip"]
    vendor = device["vendor"]
    commands = COMMANDS.get(vendor, [])

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs("logs", exist_ok=True)
    log_filename = f"logs/{hostname}_{stage}_{timestamp}.txt"

    print(f"[*] Connecting to {hostname} ({ip})...")

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(
            hostname=ip,
            username=username,
            password=password,
            look_for_keys=False,
            allow_agent=False,
            timeout=10,
        )

        shell = client.invoke_shell()
        time.sleep(1)
        shell.recv(65535)  # Clear login banner

        # Disable terminal paging
        if vendor == "cisco_ios":
            shell.send("terminal length 0\n")
            time.sleep(0.5)

        with open(log_filename, "w") as log_file:
            log_file.write(f"=== {stage}-UPGRADE HEALTH CHECK: {hostname} ({ip}) ===\n")
            log_file.write(f"Timestamp: {timestamp}\n\n")

            for cmd in commands:
                shell.send(f"{cmd}\n")
                time.sleep(1.5)
                output = shell.recv(65535).decode("utf-8", errors="ignore")
                log_file.write(f"\n--- Command: {cmd} ---\n")
                log_file.write(output)

        print(f"[+] Success: Output saved to {log_filename}")

    except Exception as e:
        print(f"[-] Failed on {hostname} ({ip}): {e}")

    finally:
        client.close()


if __name__ == "__main__":
    stage_input = input("Enter check stage (PRE / POST): ").strip().upper() or "PRE"
    ssh_user = input("Enter SSH Username: ").strip()
    ssh_pass = getpass("Enter SSH Password: ")

    for dev in DEVICES:
        run_health_check(dev, ssh_user, ssh_pass, stage=stage_input)
