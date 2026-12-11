class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        dire = deque()
        radiant = deque()
        for i in range(len(senate)):
            if senate[i] == 'R':
                radiant.append(i)
            else:
                dire.append(i)
        while dire and radiant:
            if dire[0] <= radiant[0]:
                radiant.popleft()
                dire.append(dire.popleft() + len(senate))
            else:
                dire.popleft()
                radiant.append(radiant.popleft() + len(senate))
        return "Radiant" if radiant else "Dire"