from itertools import combinations_with_replacement
 
s, k = input().split()
k_int = int(k)

s = ''.join(sorted(s))

for comb in combinations_with_replacement(s, k_int):
    print(''.join(comb))
