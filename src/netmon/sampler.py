# sampler.py
import threading
import time
from collections import deque
from typing import Dict, Any, List, Optional, Union, overload
import psutil
from psutil._common import snetio

class NetworkSampler:
    """
    Background sampler that collects network bytes-per-second (upload/download)
    every `interval` seconds and keeps last `history_size` samples.
    """

    def __init__(self, interval: float = 1.0, history_size: int = 300, pernic: bool = False):
        self.interval = float(interval)
        self.history_size = int(history_size)
        self.pernic = bool(pernic)
        self._lock = threading.RLock()
        self._running = False
        self._thread: Optional[threading.Thread] = None
        # history stores dicts: {'timestamp':..., 'upload_bps':..., 'download_bps':..., 'pernic': {...}}
        self.history: deque[Dict[str, Any]] = deque(maxlen=self.history_size)
        self._prev: Optional[Union[snetio, Dict[str, snetio]]] = None

    def start(self):
        if self._running:
            return
        self._prev = psutil.net_io_counters(pernic=self.pernic)  # type: ignore
        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=2.0)
            self._thread = None

    def _run(self):
        while self._running:
            time.sleep(self.interval)
            curr: Union[snetio, Dict[str, snetio]] = psutil.net_io_counters(pernic=self.pernic)  # type: ignore
            ts = time.time()
            record: Dict[str, Any] = {"timestamp": ts}

            if self.pernic and isinstance(curr, dict):
                pernic_stats: Dict[str, Dict[str, float]] = {}
                prev_dict: Dict[str, snetio] = self._prev if isinstance(self._prev, dict) else {}

                for nic, counters in curr.items():
                    prev = prev_dict.get(nic)
                    if prev:
                        up = (counters.bytes_sent - prev.bytes_sent) / self.interval
                        down = (counters.bytes_recv - prev.bytes_recv) / self.interval
                    else:
                        up = down = 0.0
                    pernic_stats[nic] = {
                        "upload_bps": up,
                        "download_bps": down,
                        "bytes_sent": counters.bytes_sent,
                        "bytes_recv": counters.bytes_recv,
                    }

                record["pernic"] = pernic_stats
                record["upload_bps"] = sum(x["upload_bps"] for x in pernic_stats.values())
                record["download_bps"] = sum(x["download_bps"] for x in pernic_stats.values())

            elif isinstance(curr, snetio):
                prev: Optional[snetio] = self._prev if isinstance(self._prev, snetio) else None
                up = (curr.bytes_sent - prev.bytes_sent) / self.interval if prev else 0.0
                down = (curr.bytes_recv - prev.bytes_recv) / self.interval if prev else 0.0
                record["upload_bps"] = up
                record["download_bps"] = down
                record["bytes_sent"] = curr.bytes_sent
                record["bytes_recv"] = curr.bytes_recv

            with self._lock:
                self.history.append(record)
                self._prev = curr

    # ====== accessor helpers ======
    def get_latest(self) -> Dict[str, Any]:
        with self._lock:
            if not self.history:
                return {}
            return dict(self.history[-1])

    def get_history(self) -> List[Dict[str, Any]]:
        with self._lock:
            return list(self.history)

    def clear_history(self):
        with self._lock:
            self.history.clear()

    def get_history_dataframe(self):
        """
        Returns a pandas DataFrame indexed by datetime with columns upload_kbps, download_kbps.
        (This avoids rebuilding code in the UI).
        """
        import pandas as pd
        with self._lock:
            rows: List[Dict[str, Any]] = []
            for rec in self.history:
                rows.append(
                    {
                        "timestamp": rec["timestamp"],
                        "upload_kbps": rec.get("upload_bps", 0.0) / 1024.0,
                        "download_kbps": rec.get("download_bps", 0.0) / 1024.0,
                    }
                )
            if not rows:
                return pd.DataFrame(columns=["upload_kbps", "download_kbps"])
            df = pd.DataFrame(rows)
            df["datetime"] = pd.to_datetime(df["timestamp"], unit="s")
            return df.set_index("datetime")
