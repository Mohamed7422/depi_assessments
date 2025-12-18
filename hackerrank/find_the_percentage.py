if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    
    marks_for_query=student_marks[query_name]
    avg = sum(marks_for_query)/len(marks_for_query)
    print(f"{avg:.2f}")
