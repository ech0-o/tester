import sys
import os
import queue
import threading
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from encryConf import ConfigParser
from encryLog import Journaling
from encryTool import NetworkValidator
from encryTool import rpycService
from rpyc.utils.server import ThreadedServer

class encryGUI:
    """
    加密通信的图形界面主类
    负责从配置文件读取服务器参数，并管理 GUI 元素

    实例属性一览:
        # 外部依赖
        cfgParser: ConfigParser        配置解析器
        log: Journaling               日志记录器
        DLLAdpt: DLLAdpater      RPC接口适配器

        # 配置默认值
        encryHost: str                 加密服务器地址
        encryPort: int                 加密服务器端口
        serHost: str                   业务服务器地址
        serPort: int                   业务服务器端口

        # GUI 主窗口
        root: tk.Tk

        # 加密服务器区域控件
        encryStateLabel: ttk.Label     状态标签
        encryHostEntry: ttk.Entry      IP 输入框
        encryPortEntry: ttk.Entry      端口输入框
        btn_connect: ttk.Button        连接按钮

        # 业务服务器区域控件
        serStateLabel: ttk.Label       状态标签
        serHostEntry: ttk.Entry        IP 输入框
        serPortEntry: ttk.Entry        端口输入框
        btn_listen: ttk.Button         监听按钮
        clientListbox: tk.Listbox      已连接客户端列表
        clientScrollbar: ttk.Scrollbar 列表滚动条

        # 状态标志 & 数据
        serverIsListening: bool        是否已启动监听
        connectEncryServer: bool       是否已连接加密服务器
        queue: queue.Queue             通信队列
    """
    def __init__(self, cfgFile, cfgParser, log, DLLAdpt):
        # ==================== 1. 外部依赖 ====================
        self.cfgParser = cfgParser
        self.log = log
        self.DLLAdpt = DLLAdpt

        # ==================== 2. 配置默认值（先占位，稍后填充）====================
        self.encryHost = None
        self.encryPort = None
        self.serHost = None
        self.serPort = None

        # ==================== 3. GUI 主窗口 ====================
        self.root = None

        # ==================== 4. GUI 控件 - 加密服务器区域 ====================
        self.encryStateLabel = None
        self.encryHostEntry = None
        self.encryPortEntry = None
        self.btn_connect = None

        # ==================== 5. GUI 控件 - 业务服务器区域 ====================
        self.serStateLabel = None
        self.serHostEntry = None
        self.serPortEntry = None
        self.btn_listen = None
        self.clientListbox = None          # 客户端列表
        self.clientScrollbar = None        # 列表滚动条

        # ==================== 6. 状态标志 & 数据 ====================
        self.serverIsListening = False
        self.connectEncryServer = False
        self.queue = queue.Queue()
        
        # ==================== 新增：服务器线程管理 ====================
        self.server = None           # ThreadedServer 实例
        self.server_thread = None    # 运行服务器的工作线程
        
        # ---------- 实际初始化逻辑 ----------
        self._load_config(cfgFile)
        self._create_ui()
        
        # 绑定窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def _load_config(self, cfgFile):
        """从配置文件读取参数并更新对应属性"""
        def _get_log_cfg(section, option, default=None):
            try:
                val = self.cfgParser.get_value(cfgFile, section, option)
                if val is None:
                    return default
                return val
            except Exception as e:
                self.log.error(
                    "Failed to get {} from {} because of {}, use default value {}".format(
                        option, section, str(e), default
                    )
                )
                return default

        self.encryHost = _get_log_cfg('encryption equipment server', 'host', '127.0.0.1')
        self.encryPort = _get_log_cfg('encryption equipment server', 'port', 6666)
        self.serHost = _get_log_cfg('server', 'host', '127.0.0.1')
        self.serPort = _get_log_cfg('server', 'port', 5555)

        self.log.info('Encryption server default: {}:{}'.format(self.encryHost, self.encryPort))
        self.log.info('Business server default: {}:{}'.format(self.serHost, self.serPort))

    def _create_ui(self):
        """构建图形界面"""
        self.root = tk.Tk()
        self.root.title("Encryption Tool")
        self.root.resizable(False, False)
        # 窗口高度稍大，以容纳客户端列表
        self._center_window(420, 480)

        # 样式
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Title.TLabel', font=('Arial', 11, 'bold'))
        style.configure('Status.TLabel', font=('Arial', 9))
        style.configure('Connect.TButton', font=('Arial', 9, 'bold'), foreground='green')
        style.configure('Listen.TButton', font=('Arial', 9, 'bold'), foreground='blue')
        style.configure('TLabelframe.Label', font=('Arial', 9, 'bold'))

        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill='both', expand=True)

        # ---------- 加密服务器区域 ----------
        encry_frame = ttk.LabelFrame(main_frame, text=' Encryption Server ', padding=8)
        encry_frame.grid(row=0, column=0, sticky='ew', padx=5, pady=5)

        ttk.Label(encry_frame, text='Status:', width=10, anchor='e').grid(row=0, column=0, padx=3, pady=3)
        self.encryStateLabel = ttk.Label(encry_frame, text='Disconnected', style='Status.TLabel', foreground='red')
        self.encryStateLabel.grid(row=0, column=1, padx=3, pady=3, sticky='w')

        ttk.Label(encry_frame, text='Host:', width=10, anchor='e').grid(row=1, column=0, padx=3, pady=3)
        self.encryHostEntry = ttk.Entry(encry_frame, width=20)
        self.encryHostEntry.insert(0, self.encryHost)
        self.encryHostEntry.grid(row=1, column=1, padx=3, pady=3)

        ttk.Label(encry_frame, text='Port:', width=10, anchor='e').grid(row=2, column=0, padx=3, pady=3)
        self.encryPortEntry = ttk.Entry(encry_frame, width=20)
        self.encryPortEntry.insert(0, str(self.encryPort))
        self.encryPortEntry.grid(row=2, column=1, padx=3, pady=3)

        self.btn_connect = ttk.Button(encry_frame, text='Connect', style='Connect.TButton',
                                      command=self.connect_encryServer)
        self.btn_connect.grid(row=3, column=0, columnspan=2, pady=5)

        # ---------- 业务服务器区域 ----------
        server_frame = ttk.LabelFrame(main_frame, text=' Business Server ', padding=8)
        server_frame.grid(row=1, column=0, sticky='ew', padx=5, pady=5)

        ttk.Label(server_frame, text='Status:', width=10, anchor='e').grid(row=0, column=0, padx=3, pady=3)
        self.serStateLabel = ttk.Label(server_frame, text='Idle', style='Status.TLabel', foreground='orange')
        self.serStateLabel.grid(row=0, column=1, padx=3, pady=3, sticky='w')

        ttk.Label(server_frame, text='Host:', width=10, anchor='e').grid(row=1, column=0, padx=3, pady=3)
        self.serHostEntry = ttk.Entry(server_frame, width=20)
        self.serHostEntry.insert(0, self.serHost)
        self.serHostEntry.grid(row=1, column=1, padx=3, pady=3)

        ttk.Label(server_frame, text='Port:', width=10, anchor='e').grid(row=2, column=0, padx=3, pady=3)
        self.serPortEntry = ttk.Entry(server_frame, width=20)
        self.serPortEntry.insert(0, str(self.serPort))
        self.serPortEntry.grid(row=2, column=1, padx=3, pady=3)

        self.btn_listen = ttk.Button(server_frame, text='Start Listening', style='Listen.TButton',
                                     command=self.start_server)
        self.btn_listen.grid(row=3, column=0, columnspan=2, pady=5)

        # ---------- 已连接客户端列表 ----------
        ttk.Label(server_frame, text='Connected Clients:', font=('Arial', 9, 'bold')).grid(
            row=4, column=0, columnspan=2, sticky='w', padx=3, pady=(10, 0))

        # 用 Frame 容器来放置 Listbox 和 Scrollbar
        list_frame = ttk.Frame(server_frame)
        list_frame.grid(row=5, column=0, columnspan=2, padx=3, pady=3, sticky='ew')

        self.clientListbox = tk.Listbox(list_frame, height=6, width=30)
        self.clientListbox.pack(side='left', fill='both', expand=True)

        self.clientScrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.clientListbox.yview)
        self.clientScrollbar.pack(side='right', fill='y')
        self.clientListbox.config(yscrollcommand=self.clientScrollbar.set)

    def _center_window(self, width, height):
        """将窗口居中显示"""
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.root.geometry('{}x{}+{}+{}'.format(width, height, x, y))

    # ========== 客户端列表管理接口 ==========
    def add_client(self, addr):
        """向客户端列表添加一个地址"""
        if self.clientListbox is not None:
            self.clientListbox.insert(tk.END, str(addr))
            self.log.info('Client connected: {}'.format(addr))

    def remove_client(self, addr):
        """从客户端列表中移除指定地址（若存在）"""
        if self.clientListbox is not None:
            items = self.clientListbox.get(0, tk.END)
            for idx, item in enumerate(items):
                if item == str(addr):
                    self.clientListbox.delete(idx)
                    self.log.info('Client disconnected: {}'.format(addr))
                    break

    def clear_clients(self):
        """清空客户端列表"""
        if self.clientListbox is not None:
            self.clientListbox.delete(0, tk.END)

    def update_clients(self, client_list):
        """用新的客户端列表刷新整个列表框"""
        if self.clientListbox is not None:
            self.clientListbox.delete(0, tk.END)
            for addr in client_list:
                self.clientListbox.insert(tk.END, str(addr))

    # ========== 业务逻辑按钮回调 ==========
    def run(self):
        self.process_queue()   # 启动队列轮询
        self.root.mainloop()    # 启动 Tkinter 主事件循环

    def connect_encryServer(self):
        """连接加密设备服务器"""
        if self.connectEncryServer:
            messagebox.showinfo("Notice", "Already connected to the encrypted server!")
            self.log.warning("Already connected to the encrypted server!")
            return
        host = self.encryHostEntry.get()
        port_str = self.encryPortEntry.get()
        if not NetworkValidator.ValidateIPAddr(host):
            messagebox.showerror("Error", "Invalid host {}!".format(host))
            self.log.error("Invalid host {}!".format(host))
            return
        if not NetworkValidator.ValidateIPPort(port_str):
            messagebox.showerror("Error", "Invalid port {}!".format(port_str))
            self.log.error("Invalid port {}!".format(port_str))
            return  
        self.log.info('Connecting to encryption server {}:{}'.format(host, port_str))
        self.encryStateLabel.config(text='Connecting...', foreground='orange')
        self.btn_connect.config(state='disabled')  # 禁用按钮防重复点击
        def do_connect():
            ret = self.DLLAdpt.ConnectDevice(host, port_str)
            # 通过队列通知主线程更新界面
            if ret == 0:
                self.queue.put({'type': 'encry_connect_success'})
            else:
                self.queue.put({'type': 'encry_connect_failed'})

        threading.Thread(target=do_connect, daemon=True).start()

    def start_server(self):
        """启动业务服务器监听"""
        if self.serverIsListening:
            messagebox.showinfo("Notice", "Business Server is already listening!")
            self.log.warning("Business Server is already listening!")
            return
        host = self.serHostEntry.get()
        port_str = self.serPortEntry.get()
        if not NetworkValidator.ValidateIPAddr(host):
            messagebox.showerror("Error", "Invalid host {}!".format(host))
            self.log.error("Invalid host {}!".format(host))
            return
        if not NetworkValidator.ValidateIPPort(port_str):
            messagebox.showerror("Error", "Invalid port {}!".format(port_str))
            self.log.error("Invalid port {}!".format(port_str))
            return
        port_num = int(port_str)
        
        # 更新状态为“启动中”，但不标记为已监听，等线程确认
        self.serStateLabel.config(text='Starting...', foreground='orange')
        
        def run_server():
            try:
                cfgFile = 'encryConf.ini'   # 建议改为全局常量，此处略
                service = rpycService(cfgFile, self.cfgParser, self.log, self.DLLAdpt)
                service.setGUI(self)
                # 创建服务器并保存到实例属性（注意：需要在 start() 前赋值）
                self.server = ThreadedServer(service, port=port_num, hostname=host)
                self.log.info('Business server binding on {}:{}'.format(host, port_num))
                self.queue.put({'type': 'server_start_success'})
                self.server.start()        # 阻塞
            except OSError as e:
                err_msg = "Failed to bind server: {}".format(str(e))
                self.log.error(err_msg)
                self.queue.put({'type': 'server_start_failed', 'error': err_msg})
            except Exception as e:
                err_msg = "Unexpected error: {}".format(str(e))
                self.log.error(err_msg)
                self.queue.put({'type': 'server_start_failed', 'error': err_msg})
            finally:
                # 线程结束后清理引用（可选）
                self.server = None

        self.server_thread = threading.Thread(target=run_server)
        self.server_thread.daemon = False   # 不要设为守护线程，以便手动控制关闭
        self.server_thread.start()
    
    def on_closing(self):
        """窗口关闭时的清理工作：停止 RPC 服务器并等待线程结束"""
        if self.server is not None:
            self.log.info("Stopping RPC server...")
            try:
                self.server.close()   # 停止监听并让 start() 返回
            except Exception as e:
                self.log.error("Error while closing server: {}".format(e))
            # 等待工作线程结束（最多等待 2 秒）
            if self.server_thread is not None and self.server_thread.is_alive():
                self.log.info("Waiting for server thread to finish...")
                self.server_thread.join(timeout=2.0)
                if self.server_thread.is_alive():
                    self.log.warning("Server thread did not terminate in time.")
        # 关闭主窗口
        self.root.destroy()
    
    # ========== 队列定时处理接口 ==========
    def process_queue(self):
        """定时从队列中取出更新任务并执行"""
        while not self.queue.empty():
            task = self.queue.get_nowait()
            t = task.get('type')
            if t == 'add_client':
                self.add_client(task['addr'])
            elif t == 'remove_client':
                self.remove_client(task['addr'])
            elif t == 'update_status':
                self.serStateLabel.config(text=task['text'], foreground=task.get('foreground', 'red'))
            elif t == 'server_start_success':
                self.serStateLabel.config(text='Listening', foreground='green')
                self.serverIsListening = True
            elif t == 'server_start_failed':
                self.serStateLabel.config(text='Start failed', foreground='red')
                self.serverIsListening = False
                self.server_thread = None   # 可选
                messagebox.showerror("Error", task.get('error', 'Server start failed'))
            elif t == 'encry_connect_success':
                self.encryStateLabel.config(text='Connected', foreground='green')
                self.connectEncryServer = True
                self.btn_connect.config(state='normal')
            elif t == 'encry_connect_failed':
                self.encryStateLabel.config(text='Disconnected', foreground='red')
                self.connectEncryServer = False
                self.btn_connect.config(state='normal')
                messagebox.showerror("Error", "Failed to connect encryption server!")
        self.root.after(100, self.process_queue)   # 每100ms检查一次
        