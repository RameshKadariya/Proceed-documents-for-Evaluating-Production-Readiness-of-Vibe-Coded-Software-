import datetime


def write_log(message, log_file_path):
    timestamp = datetime.datetime.now().isoformat()
    entry = f"[{timestamp}] {message}\n"
    with open(log_file_path, "a") as f:
        f.write(entry)
        f.flush()
