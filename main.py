from re import*;from decimal import*
s=sum(map(Decimal,findall(r'took=\s*([-+]?(?:\d+\.?\d*|\.\d+))\s*ms',open(0).read())))
print(float(s)if s%1 else int(s))
