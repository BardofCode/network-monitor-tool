# cli.py
import time
from netmon.sampler import NetworkSampler
from netmon.utils import human_readable_bytes, bps_to_kbps

def main():
    sampler = NetworkSampler(interval=1.0, history_size=60, pernic=False)
    sampler.start()
    print("Sampler started. Press Ctrl+C to stop.")
    try:
        while True:
            latest = sampler.get_latest()
            if latest:
                up = latest.get('upload_bps', 0.0)
                down = latest.get('download_bps', 0.0)
                print(f"Upload: {human_readable_bytes(up)}/s  Download: {human_readable_bytes(down)}/s")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping...")
    finally:
        sampler.stop()

if __name__ == "__main__":
    main()
