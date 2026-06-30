import datetime


def write_log_entry(log_message: str, log_file_path: str) -> None:
    """
    Append a timestamped entry to a log file.

    Args:
        log_message: The message to log.
        log_file_path: Path to the log file. Created if it doesn't exist.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {log_message}\n"

    with open(log_file_path, "a", encoding="utf-8") as f:
        f.write(entry)
        f.flush()
