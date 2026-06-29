import os
import re
import ast
import json

class ConfigParser:
    """解析自定义 INI 配置文件"""

    def __init__(self):
        # 缓存已解析的文件，避免重复读取
        self._cache = {}

    # ---------- 公开接口 ----------
    def get_value(self, filepath: str, section: str, option: str):
        """
        获取指定配置项的值
        :param filepath: 配置文件路径（支持相对/绝对路径）
        :param section:  节名称（方括号中的文字）
        :param option:   键名
        :return: 转换后的 Python 对象；失败时返回 None
        """
        # 转换为绝对路径，统一作为缓存键
        if not os.path.isabs(filepath):
            filepath = os.path.abspath(filepath)

        # 按需解析
        if filepath not in self._cache:
            self._parse(filepath)

        section_data = self._cache.get(filepath, {}).get(section)
        if section_data is None:
            return None
        return section_data.get(option)

    # ---------- 内部解析 ----------
    def _parse(self, filepath):
        """解析整个文件并存入缓存"""
        config = {}
        current_section = None

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for raw_line in f:
                    line = self._strip_comment(raw_line).strip()
                    if not line:
                        continue

                    # 匹配节 [section]
                    sec_match = re.match(r'^\[(.+?)\]$', line)
                    if sec_match:
                        current_section = sec_match.group(1).strip()
                        if current_section not in config:
                            config[current_section] = {}
                        continue

                    # 匹配配置项：类型 键名 = 值
                    opt_match = re.match(
                        r'^(\w+)\s+(\w+)\s*=\s*(.*)$', line
                    )
                    if opt_match and current_section is not None:
                        type_name = opt_match.group(1)
                        key = opt_match.group(2)
                        raw_value = opt_match.group(3).strip()
                        value = self._convert(type_name, raw_value)
                        config[current_section][key] = value

        except (FileNotFoundError, PermissionError, OSError):
            # 文件无法读取时，缓存为空字典
            config = {}

        self._cache[filepath] = config

    @staticmethod
    def _strip_comment(line: str) -> str:
        """移除行尾注释（第一个 # 之后的内容），忽略引号内的情况"""
        # 简单处理：找到第一个不在引号内的 # 并截断
        # 为保持简单，假设值内不含 # 号
        if '#' in line:
            return line.split('#', 1)[0]
        return line

    # ---------- 类型转换 ----------
    @staticmethod
    def _convert(type_name: str, raw: str):
        """
        根据类型关键字将字符串转换为对应 Python 对象
        转换失败时返回 None
        """
        t = type_name.strip().lower()

        # ---- 数字 ----
        if t in ('numbers', 'number'):
            # 先尝试 int，再尝试 float
            try:
                return int(raw)
            except ValueError:
                try:
                    return float(raw)
                except ValueError:
                    return None

        # ---- 字符串 ----
        elif t == 'string':
            return raw

        # ---- 列表 ----
        elif t == 'list':
            # 尝试用 ast.literal_eval 安全解析（如 "[1,2,3]"）
            try:
                parsed = ast.literal_eval(raw)
                if isinstance(parsed, list):
                    return parsed
            except (ValueError, SyntaxError):
                pass
            # 否则按逗号分隔，去掉空字符串
            items = [x.strip() for x in raw.split(',') if x.strip()]
            return items if items else None

        # ---- 元组 ----
        elif t == 'tuple':
            # 先尝试 ast.literal_eval（如 "(1,2,3)"）
            try:
                parsed = ast.literal_eval(raw)
                if isinstance(parsed, tuple):
                    return parsed
            except (ValueError, SyntaxError):
                pass
            # 否则按逗号分隔转为元组
            items = [x.strip() for x in raw.split(',') if x.strip()]
            return tuple(items) if items else None

        # ---- 字典 ----
        elif t == 'dictionary' or t == 'dict':
            # 优先尝试 JSON
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                pass
            # 再尝试 ast.literal_eval（Python 字典字面量）
            try:
                parsed = ast.literal_eval(raw)
                if isinstance(parsed, dict):
                    return parsed
            except (ValueError, SyntaxError):
                pass
            return None

        # 未知类型，默认返回字符串
        else:
            return raw


# ---------- 简单的功能测试 ----------
if __name__ == '__main__':
    import tempfile

    # 创建一个临时配置文件用于测试
    test_config = """
[server]
String host = 0.0.0.0
Numbers port = 5555
List allow_ips = 192.168.1.1,192.168.1.2, 10.0.0.1
Tuple dimensions = 800,600
Dictionary db_config = {"host": "localhost", "port": 3306}

[invalid_types]
Numbers broken = 100 MB
List empty = 
"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.ini', delete=False) as f:
        f.write(test_config)
        tmp_name = f.name

    cp = ConfigParser()
    # 正常取值
    print(cp.get_value(tmp_name, 'server', 'host'))        # 0.0.0.0
    print(cp.get_value(tmp_name, 'server', 'port'))        # 5555 (int)
    print(cp.get_value(tmp_name, 'server', 'allow_ips'))   # ['192.168.1.1', '192.168.1.2', '10.0.0.1']
    print(cp.get_value(tmp_name, 'server', 'dimensions'))  # ('800', '600')
    print(cp.get_value(tmp_name, 'server', 'db_config'))   # {'host': 'localhost', 'port': 3306}

    # 转换失败的例子
    print(cp.get_value(tmp_name, 'invalid_types', 'broken'))  # None (带单位无法转数字)
    print(cp.get_value(tmp_name, 'invalid_types', 'empty'))   # None (空列表)

    os.unlink(tmp_name)