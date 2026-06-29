# client.py
import sys
import rpyc
import tkinter as tk
from tkinter import ttk, messagebox
from encryTool import NetworkValidator   # 复用你已有的验证工具

class RpycClient:
    """RPC 客户端 GUI"""
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("RPC Client")
        self.root.resizable(False, False)
        self._center_window(400, 250)

        # 连接状态
        self.conn = None
        self.connected = False

        self._create_ui()

    def _center_window(self, width, height):
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - width) // 2
        y = (sh - height) // 2
        self.root.geometry("{}x{}+{}+{}".format(width, height, x, y))

    def _create_ui(self):
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill='both', expand=True)

        # ---------- 服务器地址 ----------
        frame_addr = ttk.LabelFrame(main, text="Server Address", padding=8)
        frame_addr.pack(fill='x', pady=5)

        ttk.Label(frame_addr, text="Host:").grid(row=0, column=0, padx=3, pady=3, sticky='e')
        self.host_entry = ttk.Entry(frame_addr, width=20)
        self.host_entry.insert(0, "127.0.0.1")
        self.host_entry.grid(row=0, column=1, padx=3, pady=3)

        ttk.Label(frame_addr, text="Port:").grid(row=1, column=0, padx=3, pady=3, sticky='e')
        self.port_entry = ttk.Entry(frame_addr, width=20)
        self.port_entry.insert(0, "5555")
        self.port_entry.grid(row=1, column=1, padx=3, pady=3)

        btn_frame = ttk.Frame(frame_addr)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=8)

        self.btn_connect = ttk.Button(btn_frame, text="Connect", command=self.do_connect)
        self.btn_connect.pack(side='left', padx=5)

        self.status_label = ttk.Label(btn_frame, text="Disconnected", foreground="red")
        self.status_label.pack(side='left', padx=10)

        # ---------- 调用远程方法 ----------
        frame_call = ttk.LabelFrame(main, text="Remote Call", padding=8)
        frame_call.pack(fill='x', pady=5)

        ttk.Label(frame_call, text="Message:").grid(row=0, column=0, padx=3, pady=3, sticky='e')
        self.msg_entry = ttk.Entry(frame_call, width=30)
        self.msg_entry.insert(0, "Hello from client")
        self.msg_entry.grid(row=0, column=1, padx=3, pady=3)

        self.btn_call = ttk.Button(frame_call, text="Call exposed_hello", 
                                   command=self.do_call, state='disabled')
        self.btn_call.grid(row=1, column=0, columnspan=2, pady=8)

        self.result_label = ttk.Label(frame_call, text="", foreground="blue")
        self.result_label.grid(row=2, column=0, columnspan=2, pady=5)

    def do_connect(self):
        host = self.host_entry.get().strip()
        port_str = self.port_entry.get().strip()

        if not NetworkValidator.ValidateIPAddr(host):
            messagebox.showerror("Error", "Invalid host: {}".format(host))
            return
        if not NetworkValidator.ValidateIPPort(port_str):
            messagebox.showerror("Error", "Invalid port: {}".format(port_str))
            return
        port = int(port_str)

        self.status_label.config(text="Connecting...", foreground="orange")
        self.root.update()

        try:
            self.conn = rpyc.connect(host, port)
            self.conn.ping()
            self.connected = True
            self.status_label.config(text="Connected", foreground="green")
            self.btn_connect.config(text="Disconnect", command=self.do_disconnect)
            self.btn_call.config(state='normal')
            messagebox.showinfo("Success", "Connected to server.")
        except Exception as e:
            self.connected = False
            self.status_label.config(text="Disconnected", foreground="red")
            messagebox.showerror("Connection Error", str(e))

    def do_disconnect(self):
        if self.conn:
            try:
                self.conn.close()
            except:
                pass
            self.conn = None
        self.connected = False
        self.status_label.config(text="Disconnected", foreground="red")
        self.btn_connect.config(text="Connect", command=self.do_connect)
        self.btn_call.config(state='disabled')
        self.result_label.config(text="")

    def do_call(self):
        if not self.connected or not self.conn:
            messagebox.showerror("Error", "Not connected to server.")
            return

        msg = self.msg_entry.get().strip()
        if not msg:
            messagebox.showwarning("Warning", "Message cannot be empty.")
            return

        try:
            result = self.conn.root.hello(msg)
            # 更新标签
            self.result_label.config(text="Reply: {}".format(result), foreground="blue")
            # ★ 新增弹窗，确保能看到应答内容
            messagebox.showinfo("Response", "Server replied: {}".format(result))
        except Exception as e:
            messagebox.showerror("Call Error", str(e))
            self.result_label.config(text="Call failed", foreground="red")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    client = RpycClient()
    client.run()