from itertools import combinations

n = int(input())
letters = input().split()
k = int(input())
 
a_indices = set()
for i in range(n):
    if letters[i] == 'a':
        a_indices.add(i + 1)  

 
all_combinations = list(combinations(range(1, n + 1), k))
total_combinations = len(all_combinations)

 
favorable_combinations = 0
for comb in all_combinations:
     
    if any(idx in a_indices for idx in comb):
        favorable_combinations += 1
 
probability = favorable_combinations / total_combinations
print(round(probability, 4))
