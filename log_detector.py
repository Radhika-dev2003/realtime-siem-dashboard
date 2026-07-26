import time
from datetime import datetime, timedelta
from collections import defaultdict

LOG_FILE = "auth.log"
ALERT_FILE = "alerts.log"

failed_attempts = defaultdict(list)

def write_alert(message, severity):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert_line = f"[{severity}] {timestamp} - {message}"
    print(alert_line)
    with open(ALERT_FILE, "a") as f:
        f.write(alert_line + "\n")

def parse_line(line):
    try:
        parts = line.strip().split()
        date_str = parts[0]
        time_str = parts[1]
        status = parts[3]
        user = parts[4].split("=")[1]
        ip = parts[5].split("=")[1]
        timestamp = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M:%S")
        return timestamp, status, user, ip
    except Exception:
        return None

def check_brute_force(ip, timestamp):
    failed_attempts[ip].append(timestamp)
    failed_attempts[ip] = [t for t in failed_attempts[ip] if timestamp - t <= timedelta(minutes=1)]

    if len(failed_attempts[ip]) >= 5:
        write_alert(f"Possible brute force attack from IP {ip} ({len(failed_attempts[ip])} failed attempts in 1 min)", "HIGH")
        failed_attempts[ip] = []

def check_odd_hour(timestamp, user, ip):
    hour = timestamp.hour
    if 1 <= hour <= 5:
        write_alert(f"Login attempt at unusual hour ({timestamp.strftime('%H:%M')}) by user={user} ip={ip}", "MEDIUM")

def process_line(line):
    parsed = parse_line(line)
    if not parsed:
        return
    timestamp, status, user, ip = parsed

    if status == "FAILED":
        check_brute_force(ip, timestamp)

    check_odd_hour(timestamp, user, ip)

def tail_file(filepath):
    with open(filepath, "r") as f:
        f.seek(0, 2)
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.5)
                continue
            process_line(line)

print("Log detector started. Watching auth.log for threats...")
tail_file(LOG_FILE)