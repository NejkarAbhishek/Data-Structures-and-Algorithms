class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        res=[0]*len(temperatures)
        stack = []
        for index, value in enumerate(temperatures):
            while stack and stack[-1][0] < temperatures[index]:
                a, b = stack.pop()
                res[b] = index - b
            stack.append((value, index))

        return res