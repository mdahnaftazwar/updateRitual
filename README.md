# updateRitual

A Python script designed to automate system maintenance on Fedora KDE Plasma by sequentially updating Flatpak packages and system software via DNF5. The script manages user inputs, securely captures administrative credentials, maintains the sudo validation session in the background, and dynamically handles offline upgrade reboot confirmation steps.

---

## Features

* **Sequential Execution**: Chains package updates cleanly, pausing sequentially until each process returns a successful exit code.
* **Sudo Session Maintenance**: Launches a background daemon thread to continuously refresh the sudo timeout validation, preventing the script from stalling or prompting again during prolonged package downloads.
* **Secure Credential Handling**: Employs masked inputs to capture administrative credentials without displaying the password in plaintext on the screen.
* **Dynamic Staging Control**: Prompts the user to specify whether the machine should perform a normal reboot or a complete shutdown after applying offline system upgrades.
* **In-Place Terminal Countdown**: Utilizes carriage returns and output flushing to show a clean, in-place countdown timer before executing final power actions.

---

## Prerequisites

* **Operating System**: Fedora 43 (or any version utilizing DNF5 as the default package manager).
* **Environment**: Python 3.x with standard libraries (`threading`, `subprocess`, `getpass`, `time`).
* **Privileges**: A user account belonging to the `wheel` group with active sudo access.

---

## Installation and Configuration

1. Clone the repository to your local system:
   ```bash
   git clone [https://github.com/yourusername/updateRitual.git](https://github.com/yourusername/updateRitual.git)
   cd updateRitual

2. Make sure the script matches your environment variables. The default system commands configured within the application lists are:
* `flatpak update -y`
* `sudo -S dnf5 upgrade --offline -y`
* `sudo -S dnf5 offline reboot`

---

## Usage

Run the script from your terminal:

```bash
python updateAndShutDown.py