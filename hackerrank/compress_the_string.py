from itertools import groupby

list_numbers= input()

result = ' '.join(f"({len(list(group))}, {key})" for key, group in groupby(list_numbers))

print(result)
