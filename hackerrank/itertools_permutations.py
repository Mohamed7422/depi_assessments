from itertools import permutations

 
s,k = input().split() 

k_int = int(k)

 
s = ''.join(sorted(s))

 
perms = permutations(s, k_int)


for perm in perms:
    print(''.join(perm))
