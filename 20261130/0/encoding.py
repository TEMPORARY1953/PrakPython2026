s = "вопрос"
print(s.encode("cp1251").decode("koi8-r"))

for s in ["бМХЛЮМХЕ", "ОХРЮМХЕ"]:
    print(s.encode("koi8-r").decode("cp1251"))
