# connections.py
import psutil
from typing import List, Dict

def list_connections(kind: str = "inet") -> List[Dict]:
    """
    Returns a list of dicts for active connections.
    kind: "inet" | "tcp" | "udp" | etc. (see psutil docs)
    """
    rows = []
    for c in psutil.net_connections(kind=kind):
        # laddr / raddr may be empty
        def fmt(addr):
            if not addr:
                return ""
            if isinstance(addr, tuple) and len(addr) >= 2:
                return f"{addr[0]}:{addr[1]}"
            return str(addr)
        laddr = fmt(c.laddr)
        raddr = fmt(c.raddr)
        pid = c.pid
        pname = None
        try:
            if pid:
                pname = psutil.Process(pid).name()
        except Exception:
            pname = None
        rows.append({
            'fd': c.fd,
            'family': str(c.family),
            'type': str(c.type),
            'laddr': laddr,
            'raddr': raddr,
            'status': c.status,
            'pid': pid,
            'process': pname
        })
    return rows
