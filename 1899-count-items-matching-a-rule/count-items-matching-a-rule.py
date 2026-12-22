class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        c = 0
        for i in range(len(items)):
            if ruleKey == 'type' and items[i][0] == ruleValue:
                c += 1
            if ruleKey == 'color' and items[i][1] == ruleValue:
                c += 1
            if ruleKey == 'name' and items[i][2] == ruleValue:
                c += 1
        return c