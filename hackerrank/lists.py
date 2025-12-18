if __name__ == '__main__':
    N = int(input())
    lst = []
    
    for _ in range(N):
        command = input().split()
        command_name = command[0]
        
        if command_name == "insert":
            i_pos = int(command[1])
            e = int(command[2])
            lst.insert(i_pos, e)
        elif command_name == "print":
            print(lst)
        elif command_name == "remove":
            e = int(command[1])
            lst.remove(e)
        elif command_name == "append":
            e = int(command[1])
            lst.append(e)
        elif command_name == "sort":
            lst.sort()
        elif command_name == "pop":
            lst.pop()
        elif command_name == "reverse":
            lst.reverse()