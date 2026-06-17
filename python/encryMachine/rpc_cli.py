import serial, rpyc
serial_ = serial.Serial('/dev/pts/11', timeout=None)
rpc_client = rpyc.connect('127.0.0.1', 8123)
while True:
	line = serial_.read()
	printf_result = rpc_client.root.printf(line)
	print("printf_result is {}".format(printf_result))
