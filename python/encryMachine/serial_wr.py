import serial
serial_ = serial.Serial('/dev/pts/12', timeout=1)
serial_.write(b'a')
serial_.close()

