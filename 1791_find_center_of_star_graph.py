class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        connected = Counter()

        for e in edges:
            # print(f'[{e[0]}, {e[1]}]') # DEBUG
            connected[e[0]] += 1
            connected[e[1]] += 1

        return connected.most_common()[0][0]
