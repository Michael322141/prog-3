import math
from typing import Iterable

class FibonacciIter:
    """Итератор, который находит числа в коллекции состоящие в последовательности фибоначи"""
    
    def __init__(self, container: Iterable[int]):
        self.container = container
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self) -> int:        
        while True:
            if self.index >= len(self.container):
                raise StopIteration

            n = self.container[self.index]
            self.index += 1

            x = 5*n*n + 4
            s = int(math.sqrt(x))

            if (s*s == x):
                return n
            elif n > 0:
                x = 5*n*n - 4
                s = int(math.sqrt(x))
                if (s*s == x):
                    return n

class FibonacciGetItem:
    """Упрощённая версия итератора, который находит числа состоящие в последовательности фибоначи"""
    
    def __init__(self, container: Iterable[int]):
        self.data = [x for x in container if self._is_fib(x)]

    def _is_fib(self, n: int) -> bool:
        """Функция которая проверяет, что n состоит в последовательности фибоначи"""

        x = 5*n*n + 4
        s = int(math.sqrt(x))

        if (s*s == x):
            return True
        elif n > 0:
            x = 5*n*n - 4
            s = int(math.sqrt(x))
            if (s*s == x):
                return True
        
        return False

    def __getitem__(self, index: int) -> int:
        if index >= len(self.data):
            raise IndexError
        return self.data[index]
