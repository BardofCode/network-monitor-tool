# sniffer.py
# NOTE: packet sniffing requires root/admin privileges. This module is optional.
def start_sniffer(prn=None, iface=None, count=0, filter=None):
    """
    Start a blocking sniff using scapy. This is a small-wrapper.
    - prn(packet) will be called for each packet.
    - iface: interface name or None
    - count: 0 => sniff forever (until KeyboardInterrupt)
    - filter: BPF filter string, e.g. "tcp and port 80"
    """
    try:
        from scapy.all import sniff
    except Exception as exc:
        raise RuntimeError("scapy not available or cannot be imported. Install scapy and run with privileges.") from exc

    sniff(iface=iface, prn=prn, count=count, filter=filter)
