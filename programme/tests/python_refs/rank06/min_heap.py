class MinHeap:
    def __init__(self):
        self.data = []

    def push(self, val: int) -> None:
        self.data.append(val)
        index = len(self.data) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self.data[parent] <= self.data[index]:
                break
            self.data[parent], self.data[index] = self.data[index], self.data[parent]
            index = parent

    def pop(self) -> int | None:
        if not self.data:
            return None
        root = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            index = 0
            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                smallest = index
                if left < len(self.data) and self.data[left] < self.data[smallest]:
                    smallest = left
                if right < len(self.data) and self.data[right] < self.data[smallest]:
                    smallest = right
                if smallest == index:
                    break
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
        return root

    def peek(self) -> int | None:
        return self.data[0] if self.data else None

    def size(self) -> int:
        return len(self.data)
