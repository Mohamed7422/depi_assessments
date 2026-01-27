###  Ex 3
#Write a void function gaps_min_max() that reads a sequence of n integers (n is read from input, as well as the sequence, and must be >= 2),
#  compute and print the positive differences between each consecutive pairs (absolute gaps), the max and the min gap.
#(Hint: You can use the abs() function, which returns the absolute value for the given number.)




def gaps_min_max():
    ints_range_size =0
    while True:
         ints_range_size = int(input("Enter numbers size which should be greater than or equal 2:")) 
         if ints_range_size >= 2:
             break
         print("Number should be greater than or equal 2")
    
    numbers_list = []

    for i in range(ints_range_size):
        num = int(input("Enter your number:"))
        numbers_list.append(num)

    numbers_list.sort()
    abs_diff_gaps = [abs(numbers_list[i+1]- numbers_list[i]) for i in range (len(numbers_list)-1)]
    print(f"The postive diffs: {abs_diff_gaps}")

    max_gap = max(abs_diff_gaps)   
    min_gap = min(abs_diff_gaps)

    print(f"The max gap: {max_gap}")
    print(f"The min gap: {min_gap}")


gaps_min_max()      