# Assignment 6 - A Fibonacci Series Iterable

#Fibonacci sequence is F(n) = F(n-1) + F(n-2)
#F(0) = 0, and F(1) = 1
#Sequence is infinite, but first 10 digits are 0,1,1,2,3,5,8,13,21,34)

class Fibonacci:
    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        pass

