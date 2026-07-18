import threading
import time
import subprocess
import getpass

inpPass = getpass.getpass("Please enter your password for sudo privileges: ")
inpShutDown = input("Do you want to power off your machine after the update? (1/0): ")


def keep_sudo_alive():
    while True:
        subprocess.run(
            ["sudo", "-S", "-v"],
            input=(inpPass + "\n"),
            text=True,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(300)


sudo_thread = threading.Thread(target=keep_sudo_alive)

sudo_thread.daemon = True
sudo_thread.start()

flatpak_upgrade = "flatpak update -y".split(" ")
offline_upgrade = "sudo -S dnf5 upgrade --offline -y".split(" ")

offline_reboot = "sudo -S dnf5 offline reboot".split(" ")

print("Initializing flatpak update.")
time.sleep(2)
subprocess.run(flatpak_upgrade, check=True)
print("Flatpak update successful!")
time.sleep(5)

print("Initializing system update download.")
time.sleep(1)
subprocess.run(offline_upgrade, check=True)
print("Updates downloaded successfully.")
time.sleep(5)

if inpShutDown == "1":
    offline_reboot.append("--poweroff")

    for i in range(10, 0, -1):
        print(
            f"\rThe system will apply the updates and shutdown in {i} seconds",
            end="",
            flush=True,
        )
        time.sleep(1)

    print()
else:
    print("The system will reboot to apply the updates.")
    print("5 second countdown starts now.")
    time.sleep(1)

    for _ in range(5):
        print("*", end=" ", flush=True)
        time.sleep(1)

    print()
subprocess.run(offline_reboot, input=f"{inpPass}\ny\n", text=True, check=True)
