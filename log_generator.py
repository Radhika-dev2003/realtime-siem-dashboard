import random
import time
from datetime import datetime

LOG_FILE = "auth.log"

usernames = ["admin", "radhika", "guest", "root", "test_user"]
normal_ips = ["192.168.1.10", "192.168.1.15", "192.168.1.20"]
suspicious_ips = ["45.83.12.9", "185.220.101.5", "203.0.113.77"]

def write_log(entry):
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")

def generate_normal_login():
    user = random.choice(usernames)
    ip = random.choice(normal_ips)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{timestamp} LOGIN SUCCESS user={user} ip={ip}"
    write_log(entry)

def generate_failed_login():
    user = random.choice(usernames)
    ip = random.choice(suspicious_ips)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{timestamp} LOGIN FAILED user={user} ip={ip}"
    write_log(entry)

def generate_brute_force_burst():
    ip = random.choice(suspicious_ips)
    user = random.choice(usernames)
    for _ in range(6):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"{timestamp} LOGIN FAILED user={user} ip={ip}"
        write_log(entry)
        time.sleep(1)

print("Log generator started. Writing to auth.log... Press CTRL+C to stop.")

while True:
    action = random.choices(
        ["normal", "failed", "brute_force"],
        weights=[70, 20, 10]
    )[0]

    if action == "normal":
        generate_normal_login()
    elif action == "failed":
        generate_failed_login()
    elif action == "brute_force":
        generate_brute_force_burst()

    time.sleep(random.randint(2, 5))