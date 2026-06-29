import sys
from loguru import logger
from encryConf import ConfigParser

class Journaling:
    """
    日志记录器封装类
    根据配置文件动态初始化 loguru，支持按配置开关日志、多种日志级别
    """

    def __init__(self, cfgFile, cfgParser):
        """
        :param cfgFile:   配置文件路径（相对或绝对）
        :param cfgParser: ConfigParser 实例（用于读取配置）
        """
        self.cfgParser = cfgParser
        self.enable = False              # 默认关闭，等待配置确认后再开启

        # ---------- 1. 读取 Debug 开关 ----------
        _debug_raw = self.cfgParser.get_value(cfgFile, 'log', 'debug')
        # 将字符串解释为布尔值：仅当明确为 "en" 或 "true" 等才视为开启
        if isinstance(_debug_raw, str):
            _debug = _debug_raw.strip().lower() in ('en', 'true', 'yes', '1', 'on')
        else:
            _debug = False                # 读取失败或类型不正确时默认禁用

        self.enable = _debug

        # 如果未启用日志，清除 loguru 默认输出后直接返回
        logger.remove()
        if not self.enable:
            return

        # ---------- 2. 读取日志配置项（缺失时采用硬编码的默认值） ----------
        # 辅助函数：从配置读值，失败时返回默认值
        def _get_log_cfg(option, default=None):
            try:
                val = self.cfgParser.get_value(cfgFile, 'log', option)
                if val is None:
                    return default
                return val
            except Exception:
                return default

        _format     = _get_log_cfg('format',     'logs/app_{time:YYYY-MM-DD}.log')
        _rotation   = _get_log_cfg('rotation',   '100 MB')
        _retention  = _get_log_cfg('retention',  '10 days')
        _compression= _get_log_cfg('compression','zip')
        _encoding   = _get_log_cfg('encoding',   'utf-8')

        # ---------- 3. 配置 loguru 文件输出 ----------
        try:
            logger.add(
                _format,
                rotation    = _rotation,
                retention   = _retention,
                compression = _compression,
                encoding    = _encoding,
                enqueue     = True          # 异步安全写入，适用于多线程/多进程
            )
        except Exception as e:
            # 日志文件创建失败时，输出警告并停用文件日志
            self.enable = False
            # 修改为兼容 Python 3.5 的格式化方式
            print("[Journaling] 日志文件配置失败: {}".format(e), file=sys.stderr)
            return

    # ========== 对外提供的日志接口 ==========
    def _should_log(self):
        """内部检查：是否允许记录日志"""
        return self.enable

    def debug(self, msg, *args, **kwargs):
        """记录 DEBUG 级别日志"""
        if self._should_log():
            logger.opt(depth=1).debug(msg, *args, **kwargs)

    def info(self, msg, *args, **kwargs):
        """记录 INFO 级别日志"""
        if self._should_log():
            logger.opt(depth=1).info(msg, *args, **kwargs)

    def warning(self, msg, *args, **kwargs):
        """记录 WARNING 级别日志"""
        if self._should_log():
            logger.opt(depth=1).warning(msg, *args, **kwargs)

    def error(self, msg, *args, **kwargs):
        """记录 ERROR 级别日志"""
        if self._should_log():
            logger.opt(depth=1).error(msg, *args, **kwargs)

    def critical(self, msg, *args, **kwargs):
        """记录 CRITICAL 级别日志"""
        if self._should_log():
            logger.opt(depth=1).critical(msg, *args, **kwargs)

    def exception(self, msg, *args, **kwargs):
        """记录异常信息（包含完整回溯，通常用在 except 块中）"""
        if self._should_log():
            logger.opt(depth=1).exception(msg, *args, **kwargs)

    def log(self, level, msg, *args, **kwargs):
        """通用日志接口，动态指定级别，如 level='DEBUG'"""
        if self._should_log():
            logger.opt(depth=1).log(level, msg, *args, **kwargs)