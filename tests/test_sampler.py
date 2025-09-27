# tests/test_sampler.py
import time
from netmon.sampler import NetworkSampler

def test_sampler_basic():
    s = NetworkSampler(interval=0.5, history_size=10, pernic=False)
    s.start()
    time.sleep(1.5)
    s.stop()
    history = s.get_history()
    assert len(history) >= 1
    latest = s.get_latest()
    assert 'upload_bps' in latest and 'download_bps' in latest
