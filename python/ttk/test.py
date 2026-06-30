'''
基样式名	              控件
TLabel	                ttk.Label
TButton	                ttk.Button
TEntry	                ttk.Entry
TCombobox	              ttk.Combobox
TCheckbutton	          ttk.Checkbutton
TRadiobutton	          ttk.Radiobutton
TFrame	                ttk.Frame
TLabelframe	            ttk.LabelFrame（外框）
TLabelframe.Label	      ttk.LabelFrame 的标题文字
TNotebook	              ttk.Notebook
TNotebook.Tab	          笔记本的标签页
Treeview	              ttk.Treeview
TProgressbar	          ttk.Progressbar

选项	                说明	                                                                    适用于
font	                字体（如 ('Arial', 11, 'bold')）	                                        TLabel, TButton, TEntry, TLabelframe.Label 等
foreground	          文字颜色（'green', '#FF0000' 等）	                                        TLabel, TButton, TCheckbutton 等
background	          背景颜色（部分主题支持）	                                                部分控件（主题可能忽略）
padding	              内边距，格式 [top, right, bottom, left] 或单个数值	                      大多数控件
relief	              边框样式（'flat', 'raised', 'sunken' 等）	                                TFrame, TLabel, TButton 等
anchor	              文字对齐（'w', 'e', 'center' 等）	                                        TLabel, TButton
width	                控件的字符宽度	                                                          TEntry, TCombobox 等
image	                背景图片	                                                                TLabel, TButton
'''

# test.py
import sys
import os
import tkinter as tk
from tkinter import ttk

class _gui:
    """
    演示自定义 ttk 样式的使用
    """
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("TTK Style Demo")
        self.root.resizable(False, False)
        self._center_window(380, 280)

        # ---------- 定义样式 ----------
        style = ttk.Style()
        style.theme_use('clam')

        # 标签样式1：用于标题
        style.configure('Title.TLabel', font=('Arial', 11, 'bold'))
        # 标签样式2：用于状态
        style.configure('Status.TLabel', font=('Arial', 9))
        # 按钮样式1：连接按钮（绿色）
        style.configure('Connect.TButton', font=('Arial', 9, 'bold'),
                        foreground='green')
        # 按钮样式2：监听按钮（蓝色）
        style.configure('Listen.TButton', font=('Arial', 9, 'bold'),
                        foreground='blue')
        # 全局修改 Labelframe 标题字体（对所有 Labelframe 生效）
        style.configure('TLabelframe.Label', font=('Arial', 9, 'bold'))

        # ---------- 界面布局 ----------
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill='both', expand=True)

        # 使用 Title.TLabel 样式
        ttk.Label(main_frame, text='Encryption Server',
                  style='Title.TLabel').pack(pady=(0, 5))

        # 使用 Status.TLabel 样式
        ttk.Label(main_frame, text='Status: Disconnected',
                  style='Status.TLabel').pack(pady=5)

        # 使用 Connect.TButton 样式
        ttk.Button(main_frame, text='Connect',
                   style='Connect.TButton').pack(pady=5)

        # 使用 Listen.TButton 样式
        ttk.Button(main_frame, text='Start Listening',
                   style='Listen.TButton').pack(pady=5)

        # 使用带有自定义标题字体的 Labelframe（通过全局 TLabelframe.Label 样式）
        frame = ttk.LabelFrame(main_frame, text=' Business Server ', padding=8)
        frame.pack(pady=10, fill='both', expand=True)

        # 在 Labelframe 内放置一些控件，不影响样式展示
        ttk.Label(frame, text='Host:', style='Status.TLabel').grid(
            row=0, column=0, padx=3, pady=3, sticky='e')
        ttk.Entry(frame, width=20).grid(row=0, column=1, padx=3, pady=3)

        ttk.Label(frame, text='Port:', style='Status.TLabel').grid(
            row=1, column=0, padx=3, pady=3, sticky='e')
        ttk.Entry(frame, width=20).grid(row=1, column=1, padx=3, pady=3)

    def run(self):
        """启动主事件循环"""
        self.root.mainloop()

    def _center_window(self, width, height):
        """窗口居中显示"""
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.root.geometry('{}x{}+{}+{}'.format(width, height, x, y))


if __name__ == '__main__':
    gui = _gui()
    gui.run()
