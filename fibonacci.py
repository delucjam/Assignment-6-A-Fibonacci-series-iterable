# Assignment 6 - A Fibonacci Series Iterable

class Fibonacci:
    def __init__(self, stop):
        self.current_value = 0
        self.stop = stop
        self.n = 1
        self.fiblist = [0, 1]

    def __iter__(self):
        return self

    def __next__(self):
        if type(self.stop) != int:
            raise ValueError('Variable must be an integer')
        else:
            self.stop += 1
            while self.n <= self.stop:
                self.current_value = self.fiblist[-1] + self.fiblist[-2]
                self.fiblist.append(self.current_value)
                self.n += 1
                return self.fiblist[-3]
            raise StopIteration


