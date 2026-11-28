class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = ''

        while columnNumber > 26:
            rem = columnNumber % 26
            columnNumber = columnNumber // 26
            res = chr(65 + rem - 1) + res
        
        if columnNumber:
            res = chr(65 + columnNumber - 1) + res

        return res