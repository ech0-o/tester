import rpyc
from rpyc.utils.server import ThreadedServer

class EncrySer(rpyc.Service):
	def exposed_printf(self, msg):
		print(msg)
		return 'ok'

rpc_server = ThreadedServer(EncrySer, port=8123)
rpc_server.start()
