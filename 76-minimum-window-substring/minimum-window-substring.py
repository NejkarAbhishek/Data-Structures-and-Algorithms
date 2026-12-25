class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if s == "" or t == "":
            return ""                               

        need = Counter(t)                            
        window = Counter()                           
        l = 0
        shortest = ""                               

        for r in range(len(s)):
            window[s[r]] += 1                       
            while not need - window:                
                if shortest == "" or r - l + 1 < len(shortest):
                    shortest = s[l:r+1]
                window[s[l]] -= 1                    
                l += 1

        return shortest