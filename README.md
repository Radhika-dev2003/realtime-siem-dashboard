# Real-Time SIEM Dashboard

This is a small real-time security monitoring project I built to understand how SIEM tools like [Splunk](https://www.splunk.com/) or the [ELK stack](https://www.elastic.co/elastic-stack) actually work, just at a much smaller scale. SIEM stands for Security Information and Event Management - it's basically what security teams use to keep track of login activity and get alerted when something looks off. Instead of just reading about how these tools work, I wanted to build a working version myself.

## What it actually does

There are three scripts here, and they all run at the same time.

The first one is `log_generator.py`. Since I don't have access to a real company's server logs, this script fakes one - it keeps writing login attempts into a file called `auth.log`, over and over. Most of them are normal successful logins, some are random failed attempts, and every now and then it throws in a burst of 5-6 failed logins from the same IP back to back, which is meant to simulate someone trying to [brute-force](https://owasp.org/www-community/attacks/Brute_force_attack) their way in.

The second one, `log_detector.py`, is the actual detection part. It keeps watching `auth.log` live, and the moment a new line gets added, it checks it. If the same IP fails to log in 5 or more times within a minute, it flags it as a possible brute-force attempt. It also checks for logins happening at odd hours like 1 to 5 AM. Whenever something matches, it writes an alert into a separate file called `alerts.log`.

The third one, `app.py`, is a Flask web app that brings everything together visually. Instead of staring at log files in a terminal, this gives an actual dashboard in the browser - one box showing every login as it happens, and another showing alerts as they get detected, both updating live without needing to refresh the page.

## Why I built it this way instead of one script

My first thought was to just write one script that reads a log file and prints alerts. But that felt too basic and didn't really show the real-time part properly. Splitting it into generate, detect, and visualize made it feel a lot closer to how real monitoring systems are actually set up, and it also gave me a reason to learn [Flask-SocketIO](https://flask-socketio.readthedocs.io/) for the live updates, which I hadn't used before this.

## What I used

- [Python](https://www.python.org/) for the log generation and detection logic
- [Flask](https://flask.palletsprojects.com/) and [Flask-SocketIO](https://flask-socketio.readthedocs.io/) for the dashboard backend and the live updates
- HTML, CSS and JavaScript on the frontend, kept simple on purpose since the focus of this project was the detection logic, not the design

## How to run it

Clone the repo, then create and activate a virtual environment:

```
python -m venv venv
venv\Scripts\activate
```

Install the required packages:

```
pip install -r requirements.txt
```

Then open three separate terminals (with the virtual environment activated in each) and run:

```
python log_generator.py
python log_detector.py
python app.py
```

Once all three are running, open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Screenshot

![Dashboard Screenshot](https://raw.githubusercontent.com/Radhika-dev2003/realtime-siem-dashboard/main/Dashboard.png)

This is what it looks like mid-run - normal logins on the left, and brute-force alerts getting caught and shown on the right.

## What I'd add next

Right now the detection is just rule-based, which works fine for showing the idea, but a more advanced version could use actual [anomaly detection](https://en.wikipedia.org/wiki/Anomaly_detection) instead of fixed thresholds. Using real log sources instead of a simulated one, adding geo-location checks on IPs, and maybe sending an email alert for high severity events would be the natural next steps if I keep building on this.

