import copy
lst = [[1, 2], [3, 4]]
shallow = copy.copy(lst)
deep = copy.deepcopy(lst)

shallow.append(99)
print(lst)
print(shallow)
print(deep)