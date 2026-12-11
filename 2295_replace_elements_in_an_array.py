class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        elements = defaultdict(list)

        for i,n in enumerate(nums):
            elements[n].append(i)
        
        # print(f'{elements}') # DEBUG

        for op in operations:
            a,b=op[0],op[1]

            for x in elements[a]:
                elements[b].append(x)
                elements[a].pop(0)
        
        # print(f'{elements}') # DEBUG

        output = [0] * len(nums)

        for key,indices in elements.items():
            for i in indices:
                output[i] = key

        return output
