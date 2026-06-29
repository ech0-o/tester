import time
import rpyc
import threading
from rpyc.utils.server import ThreadedServer

class NetworkValidator:
    @staticmethod
    def ValidateIPAddr(IP):
        """验证 IPv4 地址格式是否合法"""
        if not isinstance(IP, str) or not IP.strip():
            return False
        parts = IP.strip().split('.')
        if len(parts) != 4:
            return False
        for part in parts:
            if not part.isdigit():
                return False
            if len(part) > 1 and part[0] == '0':
                return False
            num = int(part)
            if num < 0 or num > 255:
                return False
        return True

    @staticmethod
    def ValidateIPPort(Port):
        """验证端口号是否合法（1-65535）"""
        try:
            port_num = int(Port) if not isinstance(Port, int) else Port
            if 1 <= port_num <= 65535:
                return True
            else:
                return False
        except (ValueError, TypeError):
            return False

class DLLAdpater:
    def __init__(self, cfgFile, cfgParser, log, dllPath):
        """
        外部依赖
        cfgFile : String                 配置文件
        cfgParser: ConfigParser     配置解析器
        log: Journaling                日志记录器
        gui: encryGUI                  GUI主界面
        """
        self.serialEn = False
        self.cfgParser = cfgParser
        self.log = log
        self.gui = None
        self.dllPath = dllPath

    def setGUI(self, gui):
        self.gui = gui
    
    def ConnectDevice(self, host, port, ctime="5"):
        """
        连接加密设备服务器，封装 C 函数：int ConnectDevice(char*, char*, char*)
        :param host:  IP 地址字符串，合法性由外部接口判断
        :param port:  端口号（字符串或整数），合法性由外部接口判断
        :param ctime: 超时时间（秒），字符串格式，默认 "5"
        :return: 0 成功，非 0 失败
        """
        self.log.info("ConnectDevice called: host={}, port={}, ctime={}".format(host, port, ctime))
        time.sleep(5)
        ret = 0
        self.log.info("ConnectDevice return {}".format(ret))
        return ret

class rpycService(rpyc.Service):
    """
    外部依赖
    cfgFile : String                 配置文件
    cfgParser: ConfigParser     配置解析器
    log: Journaling                日志记录器
    DLLAdpt: DLLAdpater        DLL动态库适配器
    gui: encryGUI                  GUI主界面
    """

    def __init__(self, cfgFile, cfgParser, log, DLLAdpt):
        super().__init__()          # 调用父类 __init__
        self.cfgParser = cfgParser
        self.log = log
        self.DLLAdpt = DLLAdpt
        self.gui = None

    def setGUI(self, gui):
        self.gui = gui

    def on_connect(self, conn):
        thread_id = threading.get_ident()
        self.log.info("New connection from {} (thread ID: {})".format(
            conn._config['endpoints'][1], thread_id))
        if self.gui:
            # 通过队列安全更新界面
            self.gui.queue.put({'type': 'add_client', 'addr': conn._config['endpoints'][1]})

    def on_disconnect(self, conn):
        thread_id = threading.get_ident()
        self.log.info("Connection closed, cleaning up... (thread ID: {})".format(thread_id))
        if self.gui:
            self.gui.queue.put({'type': 'remove_client', 'addr': conn._config['endpoints'][1]})

    def exposed_hello(self, msg):          # 修正：添加冒号
        self.log.info("rcv {}".format(msg))
        return 'hello'
