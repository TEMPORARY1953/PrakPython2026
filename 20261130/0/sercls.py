import pickle

class SerCls:
    dct = {"a": 1, "b": 2}
    num = 42
ser = SerCls()
ser.lst = [1, 2, 3]
ser.st = "hello"
s = pickle.dumps(ser)
del ser
ser1 = pickle.loads(s)
print(ser1.dct)
print(ser1.num)
print(ser1.lst)
print(ser1.st)
