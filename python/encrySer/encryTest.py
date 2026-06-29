import sys
import os
import time
from encryConf import ConfigParser
from encryLog import Journaling
from encryGui import encryGUI          # 假设 encryGUI 保存在 encryGUI.py 中

class ConfigParserTester:
    def test(self):
        print('#### ConfigParserTester test begin ####')
        cp = ConfigParser()
        port = cp.get_value('encryConf.ini', 'encryption equipment server', 'host')
        print(port)

        port = cp.get_value('encryConf.ini', 'encryption equipment server', 'port')
        print(port)

        port = cp.get_value('encryConf.ini', 'server', 'host')
        print(port)

        port = cp.get_value('encryConf.ini', 'server', 'port')
        print(port)

        port = cp.get_value('encryConf.ini', 'log', 'debug')
        print(port)

        port = cp.get_value('encryConf.ini', 'log', 'format')
        print(port)

        port = cp.get_value('encryConf.ini', 'log', 'rotation')
        print(port)

        port = cp.get_value('encryConf.ini', 'log', 'retention')
        print(port)

        port = cp.get_value('encryConf.ini', 'log', 'compression')
        print(port)

        port = cp.get_value('encryConf.ini', 'log', 'encoding')
        print(port)

        print('#### end of ConfigParserTester test ####')

class JournalingTester:
    def test(self):
        print('#### JournalingTester test begin ####')

        cp = ConfigParser()
        cfg_file = 'encryConf.ini'

        if not os.path.exists(cfg_file):
            print('[WARNING] 配置文件 {} 未找到，测试可能无法完整运行。'.format(cfg_file))

        journal = Journaling(cfg_file, cp)

        print('日志开关状态: {}'.format("开启" if journal.enable else "关闭"))

        journal.debug('这是一条 DEBUG 日志')
        journal.info('这是一条 INFO 日志')
        journal.warning('这是一条 WARNING 日志')
        journal.error('这是一条 ERROR 日志')
        journal.critical('这是一条 CRITICAL 日志')

        try:
            1 / 0
        except ZeroDivisionError:
            journal.exception('捕获到异常：除以零')

        journal.log('INFO', '通用接口记录 INFO 日志')
        journal.log('DEBUG', '通用接口记录 DEBUG 日志，参数: {}', '测试参数')

        if not journal.enable:
            print('[INFO] 日志功能已被配置文件中的 debug 选项关闭，以上调用不会产生实际输出。')

        print('#### end of JournalingTester test ####')

class EncryGUITester:
    """
    测试 encryGUI 类的配置读取与日志记录功能
    """
    def test(self):
        print('#### EncryGUITester test begin ####')

        # 1. 准备依赖
        cp = ConfigParser()
        cfg_file = 'encryConf.ini'

        # 检查配置文件是否存在（不存在时仍会使用默认值，不会崩溃）
        if not os.path.exists(cfg_file):
            print('[WARNING] 配置文件 {} 未找到，测试将全部使用默认值。'.format(cfg_file))

        # 2. 初始化日志记录器
        journal = Journaling(cfg_file, cp)
        print('日志开关状态: {}'.format("开启" if journal.enable else "关闭"))

        # 3. 测试 encryGUI 初始化
        try:
            gui = encryGUI(cfg_file, cp, journal)
            print('[PASS] encryGUI 对象创建成功')
        except Exception as e:
            print('[FAIL] encryGUI 对象创建失败: {}'.format(str(e)))
            print('#### end of EncryGUITester test (failed) ####')
            return

        # 4. 提示检查日志
        print('>> 请检查日志文件，确认以下四个 INFO 日志包含正确的配置值：')
        print('   def_encrySerHost / def_encrySerPort / def_serHost / def_serPort')

        print('#### end of EncryGUITester test ####')

if __name__ == '__main__':
    cpTester = ConfigParserTester()
    cpTester.test()
    print('\n' + '='*10)

    tester = JournalingTester()
    tester.test()
    print('\n' + '='*10)

    #guiTester = EncryGUITester()
    #guiTester.test()
    #print('\n' + '='*10)