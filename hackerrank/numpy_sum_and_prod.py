import numpy

n, m = map(int, input().split())
array = numpy.array([list(map(int, input().split())) for _ in range(n)])

sum_axis0 = numpy.sum(array, axis=0)
product = numpy.prod(sum_axis0)
print(product)