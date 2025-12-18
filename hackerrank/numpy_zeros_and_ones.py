import numpy

shape = tuple(map(int, input().split()))

zeros_array = numpy.zeros(shape, dtype=int)
ones_array = numpy.ones(shape, dtype=int)

print(zeros_array)
print(ones_array)