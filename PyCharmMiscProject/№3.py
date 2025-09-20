import copy

sp=[7, 2, 5]
sp.append(4)
sp.insert(2, 10)
sp.extend([1, 1, 1])
sp.remove(7)
sp.pop(-1)
sp.sort()
sp.reverse()
a=sp.count(2)
print(a)
b=sp.index(1)
print(b)
c=sp.copy()
d=copy.deepcopy(sp)
sp.clear()
print(sp)
print(c)
print(d)


