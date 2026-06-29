# main.py
import sys
from encryConf import ConfigParser
from encryLog import Journaling
from encryGui import encryGUI
from encryTool import DLLAdpater

def main():
    cfg_file = 'encryConf.ini'

    # 创建共享的配置解析器和日志记录器
    shared_cp = ConfigParser()
    shared_journal = Journaling(cfg_file, shared_cp)
    shared_DLLAdpt = DLLAdpater(cfg_file, shared_cp, shared_journal, None)

    # 启动 GUI
    try:
        main_gui = encryGUI(cfg_file, shared_cp, shared_journal, shared_DLLAdpt)
        shared_DLLAdpt.setGUI(main_gui)
  
        main_gui.run()
    except Exception as e:
        # 如果 GUI 崩溃，尝试写入日志（此时日志可能仍可用）
        print("GUI 启动失败: {}".format(e), file=sys.stderr)
        shared_journal.error("GUI 启动失败: {}".format(str(e)))
        sys.exit(1)

if __name__ == '__main__':
    main()