# ui_tk.py
import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import time

from netmon.sampler import NetworkSampler
from netmon.connections import list_connections

class NetMonApp:
    def __init__(self, root):
        self.root = root
        root.title("Network Monitor - Desktop")
        self.sampler = NetworkSampler(interval=1.0, history_size=300, pernic=False)
        self._running = False

        # top metrics
        self.upload_var = tk.StringVar(value="Upload: 0 KB/s")
        self.download_var = tk.StringVar(value="Download: 0 KB/s")
        ttk.Label(root, textvariable=self.upload_var).pack(padx=4, pady=2)
        ttk.Label(root, textvariable=self.download_var).pack(padx=4, pady=2)

        # Matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(6,3))
        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # connections tree
        self.tree = ttk.Treeview(root, columns=("laddr","raddr","status","pid","proc"), show="headings")
        for c in ("laddr","raddr","status","pid","proc"):
            self.tree.heading(c, text=c)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # controls
        frame = ttk.Frame(root)
        frame.pack(fill=tk.X)
        self.start_btn = ttk.Button(frame, text="Start", command=self.start)
        self.start_btn.pack(side=tk.LEFT, padx=4, pady=4)
        self.stop_btn = ttk.Button(frame, text="Stop", command=self.stop, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=4)

    def start(self):
        if self._running:
            return
        self.sampler.start()
        self._running = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self._update_ui()

    def stop(self):
        if not self._running:
            return
        self._running = False
        self.sampler.stop()
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)

    def _update_ui(self):
        if not self._running:
            return
        # update metrics
        latest = self.sampler.get_latest()
        up = latest.get('upload_bps', 0.0) / 1024.0
        down = latest.get('download_bps', 0.0) / 1024.0
        self.upload_var.set(f"Upload: {up:.2f} KB/s")
        self.download_var.set(f"Download: {down:.2f} KB/s")

        # update chart
        df = self.sampler.get_history_dataframe()
        self.ax.clear()
        if not df.empty:
            df['upload_kbps'].plot(ax=self.ax, label='Upload KB/s')
            df['download_kbps'].plot(ax=self.ax, label='Download KB/s')
            self.ax.legend()
        self.canvas.draw()

        # update connections table
        for row in self.tree.get_children():
            self.tree.delete(row)
        conns = list_connections(kind='inet')
        # show last 30 connections
        for c in conns[:30]:
            self.tree.insert("", "end", values=(c['laddr'], c['raddr'], c['status'], c['pid'], c['process']))

        # schedule next update
        self.root.after(1000, self._update_ui)

def run():
    root = tk.Tk()
    app = NetMonApp(root)
    root.mainloop()

if __name__ == "__main__":
    run()
