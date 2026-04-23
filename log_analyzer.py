from datetime import datetime


def read_logs(file_path):
    with open(file_path, "r") as file:
        return file.readlines()


def read_logs(file_path):
    with open(file_path, "r") as file:
        return file.readlines()


def detect_forbidden_access(logs):
    print("\n⚠️ Forbidden Access Attempts:")

    for log in logs:
        if "403" in log:
            ip = log.split()[0]
            print(f"{ip} tried to access a restricted resource")


def detect_brute_force(failed_attempts, threshold=3):
    print("\n🚨 Possible Brute Force Attacks:")

    for ip, count in failed_attempts.items():
        if count >= threshold:
            print(f"ALERT: {ip} has {count} failed login attempts!")


def detect_failed_logins(logs):
    failed_attempts = {}

    for log in logs:
        if "401" in log:
            ip = log.split()[0]

            if ip in failed_attempts:
                failed_attempts[ip] += 1
            else:
                failed_attempts[ip] = 1

    return failed_attempts


logs = read_logs("sample.log")

print("Scan Time:", datetime.now())  # 👈 ADD HERE

failed = detect_failed_logins(logs)

print("Failed Login Attempts:")
for ip, count in failed.items():
    print(f"{ip} → {count} times")

detect_brute_force(failed)
