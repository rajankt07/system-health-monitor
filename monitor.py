import psutil
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import config

# ---------------- Email Function ----------------
def send_email_alert(subject, message):
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = config.SENDER_EMAIL
    msg["To"] = config.RECEIVER_EMAIL

    try:
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        server.login(config.SENDER_EMAIL, config.SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print("Email failed:", e)

# ---------------- System Checks ----------------
def check_system_health():
    alerts = []

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    if cpu > config.CPU_THRESHOLD:
        alerts.append(f"High CPU Usage: {cpu}%")

    if memory > config.MEMORY_THRESHOLD:
        alerts.append(f"High Memory Usage: {memory}%")

    if disk > config.DISK_THRESHOLD:
        alerts.append(f"High Disk Usage: {disk}%")

    return cpu, memory, disk, alerts

# ---------------- Logging ----------------
def log_report(cpu, memory, disk):
    with open("report.log", "a") as file:
        file.write(
            f"{datetime.now()} | CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%\n"
        )

# ---------------- Main ----------------
def main():
    cpu, memory, disk, alerts = check_system_health()
    log_report(cpu, memory, disk)

    if alerts:
        alert_message = "\n".join(alerts)
        send_email_alert(
            "⚠️ System Health Alert",
            alert_message
        )

if __name__ == "__main__":
    main()
