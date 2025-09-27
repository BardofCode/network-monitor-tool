# utils.py
def human_readable_bytes(bytes_num: float, suffix="B"):
    """
    Convert bytes to human readable (KB/MB/GB).
    """
    bytes_num = float(bytes_num)
    for unit in ["", "K", "M", "G", "T", "P"]:
        if abs(bytes_num) < 1024.0:
            return f"{bytes_num:3.1f} {unit}{suffix}"
        bytes_num /= 1024.0
    return f"{bytes_num:.1f} P{suffix}"

def bps_to_kbps(bps: float) -> float:
    return bps / 1024.0
