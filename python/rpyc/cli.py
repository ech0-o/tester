import rpyc
import time

conn = rpyc.connect('localhost', 8123)
print("login", conn.root.login("admin", "secret"))
print("get_data", conn.root.get_data())
time.sleep(10)  # 保持连接 10 秒
conn.close()