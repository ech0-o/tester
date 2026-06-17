import ctypes

class cal_adpter:
    def __init__(self, cal_lib):
        self.lib = cal_lib

    def add(self, n1, n2):
        self.lib.add.argtypes = [ctypes.c_int, ctypes.c_int]
        self.lib.add.restype = ctypes.c_int
        return self.lib.add(n1, n2)

    def sub(self, n1, n2):
        self.lib.sub.argtypes = [ctypes.c_int, ctypes.c_int]
        self.lib.sub.restype = ctypes.c_int
        return self.lib.sub(n1, n2)

    def stringLen(self, pStr):
        # 如果传入的是 str，则编码为 UTF-8 bytes
        if isinstance(pStr, str):
            pStr = pStr.encode('utf-8')
        self.lib.stringLen.argtypes = [ctypes.c_char_p]
        self.lib.stringLen.restype = ctypes.c_int
        return self.lib.stringLen(pStr)

if __name__ == '__main__':
    lib = ctypes.CDLL('./cal.so')
    calAdpt = cal_adpter(lib)
    print("summary of {} and {} is {}".format(1, 2, calAdpt.add(1, 2)))
    print("difference of {} and {} is {}".format(5, 3, calAdpt.sub(5, 3)))
    test_str = "hello"
    print("length of '{}' is {}".format(test_str, calAdpt.stringLen(test_str)))  # 现在正常工作
    print("length of b'world' is", calAdpt.stringLen(b"world"))