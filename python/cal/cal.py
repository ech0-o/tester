#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("简易计算器")
        self.root.geometry("320x420")
        self.root.resizable(False, False)

        # 表达式字符串
        self.expression = ""
        # 结果字符串
        self.result = ""

        # 显示区域 - 表达式
        self.expr_var = tk.StringVar()
        self.expr_var.set("")
        expr_label = tk.Label(root, textvariable=self.expr_var, font=("Arial", 14),
                              anchor="e", bg="white", relief="sunken", padx=10, pady=5)
        expr_label.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        # 显示区域 - 结果
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        result_label = tk.Label(root, textvariable=self.result_var, font=("Arial", 18, "bold"),
                                anchor="e", bg="white", relief="sunken", padx=10, pady=10)
        result_label.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        # 按钮布局
        buttons = [
            ('C', 2, 0, 'lightgray'), ('⌫', 2, 1, 'lightgray'), ('/', 2, 2, 'orange'), ('*', 2, 3, 'orange'),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('-', 3, 3, 'orange'),
            ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('+', 4, 3, 'orange'),
            ('1', 5, 0), ('2', 5, 1), ('3', 5, 2), ('=', 5, 3, 'green'),
            ('0', 6, 0, 'white', 2), ('.', 6, 2)
        ]

        for btn_info in buttons:
            text = btn_info[0]
            row = btn_info[1]
            col = btn_info[2]
            bg = btn_info[3] if len(btn_info) > 3 else 'white'
            colspan = btn_info[4] if len(btn_info) > 4 else 1

            # 每个按钮都使用统一的 click 方法
            btn = tk.Button(root, text=text, font=("Arial", 14), bg=bg,
                            command=lambda t=text: self.click(t))
            btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)

        # 使网格权重均匀
        for i in range(7):
            root.grid_rowconfigure(i, weight=1)
        for j in range(4):
            root.grid_columnconfigure(j, weight=1)

    def click(self, char):
        """处理所有按钮点击"""
        if char == 'C':
            self.expression = ""
            self.result = ""
            self.update_display()
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.update_display()
        elif char == '=':
            self.calculate()
        else:
            self.expression += char
            self.update_display()

    def calculate(self):
        """计算表达式并显示结果"""
        try:
            # 使用 eval 计算（仅允许数字和运算符，安全性可接受）
            result = eval(self.expression)
            self.result = str(result)
            self.expr_var.set(self.expression + " =")
            self.result_var.set(self.result)
        except ZeroDivisionError:
            self.result_var.set("Error: 除零")
            self.expr_var.set(self.expression)
        except Exception:
            self.result_var.set("Error")
            self.expr_var.set(self.expression)

    def update_display(self):
        """更新表达式显示和结果（清空结果）"""
        self.expr_var.set(self.expression)
        self.result_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()