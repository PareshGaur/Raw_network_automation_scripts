# Network Pre/Post-Upgrade Health Check Automation

A lightweight Python CLI utility built with **Paramiko** to automate pre-upgrade and post-upgrade validation checks across multi-vendor enterprise network devices (**Cisco Catalyst IOS/IOS-XE** and **Fortinet FortiGate**).

## Overview
Manual pre- and post-maintenance verification across large sites is repetitive and prone to human error. This script automates SSH connections, disables terminal paging, captures critical control-plane and system health states (BGP/OSPF neighbors, interface states, CPU/memory utilization, and firmware versions), and saves timestamped audit logs for quick comparison.

## Features
- **Multi-Vendor Support:** Built-in command sets for Cisco IOS/IOS-XE switches/routers and Fortinet FortiGate firewalls.
- **Pre/Post Stage Tagging:** Automatically labels output logs (`PRE` vs. `POST`) with timestamps for easy `diff` comparison after maintenance windows.
- **Secure Credential Handling:** Prompts for SSH credentials at runtime using `getpass`—zero hardcoded passwords.
- **Automated Log Archiving:** Organizes device outputs cleanly inside a `logs/` directory.

## Prerequisites
- Python 3.8+
- `paramiko`

```bash
pip install paramiko
```

## Usage
1. Update the `DEVICES` list in `health_check.py` with your target management IPs and vendor types.
2. Run the script before and after your maintenance window:
```bash
python health_check.py
```
3. Enter the check stage (`PRE` or `POST`) and your SSH credentials when prompted.
4. Review or compare the generated logs in the `logs/` folder.
