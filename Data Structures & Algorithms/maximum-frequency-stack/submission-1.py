class FreqStack:

    def __init__(self):
        self.stacks = {}
        self.cnt = {}
        self.maxCount = 0

    def push(self, val: int) -> None:
        curVal = self.cnt.get(val, 0) + 1
        self.cnt[val] = curVal
        if curVal > self.maxCount:
            self.maxCount = curVal
            self.stacks[self.maxCount] = []
        self.stacks[curVal].append(val)

    def pop(self) -> int:
        res = self.stacks[self.maxCount].pop()
        if not self.stacks[self.maxCount]:
            self.maxCount -= 1
        self.cnt[res] -= 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()