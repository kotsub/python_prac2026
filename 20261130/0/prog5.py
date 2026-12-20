import pickle


class SerCls:
    dct = {"a": 1}
    num = 42


ser = SerCls()
ser.lst = [1, 2, 3]
ser.st = "hello"

s = pickle.dumps(ser)
del ser

ser1 = pickle.loads(s)

print("dct =", ser1.dct)
print("num =", ser1.num)
print("lst =", ser1.lst)
print("st =", ser1.st)