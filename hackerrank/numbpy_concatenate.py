import numpy

n, m, p = map(int, input().split())

array_1 = []
for i in range(n):
    array_1.append(list(map(int, input().split())))

array_2 = []
for i in range(m):
    array_2.append(list(map(int, input().split())))

array_1 = numpy.array(array_1)
array_2 = numpy.array(array_2)

result = numpy.concatenate((array_1, array_2), axis=0)
print(result)