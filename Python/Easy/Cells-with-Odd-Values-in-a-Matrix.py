class Solution:
    def oddCells(self, m: int, n: int, indices: List[List[int]]) -> int:
        answer = [[0 for _ in range(n)] for _ in range(m)]
        counter = 0
        for index in indices:
            for c in range(n):
                answer[index[0]][c] += 1
                if answer[index[0]][c]%2==0:
                    counter-=1
                else:
                    counter+=1
            for r in range(m):
                answer[r][index[1]] += 1
                if answer[r][index[1]]%2==0:
                    counter-=1
                else:
                    counter+=1
        return counter
