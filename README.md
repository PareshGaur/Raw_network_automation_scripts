# Raw Network Automation Scripts

Python scripts built using **Fabric** to test and automate SSH connectivity and command execution—starting from a local VMware lab setup and scaling to remote network devices.

## Scripts Included
1. **`1. Fabric - Remote Device Login.py`**  
   Lab validation script tested on VMware Ubuntu VMs to verify Fabric SSH connections (`Connection` & `Config`), credential handling with `getpass`, and remote command execution.
2. **`Network_device access.py`**  
   Applies the same Fabric SSH logic to connect to remote network devices over SSH and execute verification/operational commands.

## Prerequisites
- Python 3
- Fabric (`pip install fabric`)
