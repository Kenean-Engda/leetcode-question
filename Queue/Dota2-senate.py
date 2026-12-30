class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        R = deque()
        D = deque()

        for i, sen in enumerate(senate):
            if sen == "R":
                R.append(i)
            else:
                D.append(i)

        while R and D:
            if R[0] < D[0]:
                r = R.popleft()
                D.popleft()
                R.append(r + len(senate))
            else:
                d = D.popleft()
                R.popleft()
                D.append(d + len(senate))
        if R:
            return "Radiant"
        else:
            return "Dire"
