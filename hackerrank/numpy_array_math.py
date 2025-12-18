import numpy
n, m = map(int, input().split())
a = numpy.array([list(map(int, input().split())) for _ in range(n)], int)
b = numpy.array([list(map(int, input().split())) for _ in range(n)], int)

print(a + b)
print(a - b)
print(a * b)
print(a // b)
print(a % b)
print(a ** b)