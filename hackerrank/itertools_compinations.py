from itertools import combinations
 
s, k = input().split()
k_int = int(k)

 
s = ''.join(sorted(s))

 
for size in range(1, k_int + 1):
    for comb in combinations(s, size):
        print(''.join(comb))
