if __name__ == '__main__':
    n = int(input())
    students = [] 
    for _ in range(n):
        name = input()
        score = float(input())
        students.append([name, score])
        
    grades = sorted(set([score for name, score in students]))
     
    second_lowest_grade = grades[1]
    result = [name for name, score in students if score == second_lowest_grade]
    result.sort()
    for name in result:
        print(name)
