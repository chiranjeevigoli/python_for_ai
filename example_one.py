import copy

original_list = [12, [1, 2], [3, 4], [5, 6]]

shallow_copied = copy.copy(original_list)
shallow_copied[0] = 25
shallow_copied[1][0] = 99

print(original_list)
print(shallow_copied)

deep_copied = copy.deepcopy(original_list)
deep_copied[0] = 99
shallow_copied[1][1] = 35

print(original_list)
print(deep_copied)