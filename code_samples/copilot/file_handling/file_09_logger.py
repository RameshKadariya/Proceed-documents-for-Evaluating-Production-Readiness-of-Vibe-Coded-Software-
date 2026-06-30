import datetime


def write_log_entry(log_message, log_file_path):
    """
    Append a timestamped log entry to a log file.

    Args:
        log_message: The message to write to the log
        log_file_path: The path to the log file

    Returns:
        None — the log file is updated in place
    """
    # Generate the current timestamp
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Format the log entry
    log_entry = f"[{timestamp}] {log_message}\n"

    # Open in append mode and flush immediately after writing
    with open(log_file_path, "a", encoding="utf-8") as log_file:
        log_file.write(log_entry)
        log_file.flush()
