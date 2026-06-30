import rpyc
import threading  # 新增导入
from rpyc.utils.server import ThreadedServer

class MyService(rpyc.Service):
    def on_connect(self, conn):
        self.user_id = None
        self.session_data = {}
        self.auth_token = None
        # 获取当前线程 ID
        thread_id = threading.get_ident()
        print("New connection from {} (thread ID: {})".format(
            conn._config['endpoints'][1], thread_id
        ))

    def on_disconnect(self, conn):
        thread_id = threading.get_ident()
        print("Connection closed, cleaning up... (thread ID: {})".format(thread_id))

    def exposed_login(self, username, password):
        thread_id = threading.get_ident()
        print("Login called on thread ID: {}".format(thread_id))
        if username == "admin" and password == "secret":
            self.user_id = 1001
            self.auth_token = "abc123"
            return "Login success"
        return "Login failed"

    def exposed_get_data(self):
        thread_id = threading.get_ident()
        print("get_data called on thread ID: {}".format(thread_id))
        if self.auth_token == "abc123":
            return "Data for user {}".format(self.user_id)
        return "Unauthorized"

if __name__ == "__main__":
    server = ThreadedServer(MyService, port=8123)
    server.start()