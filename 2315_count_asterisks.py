class Solution:
    def countAsterisks(self, s: str) -> int:
        characters = []
        for char in s:
            if char == '|':
                if '|' in characters:
                    while '|' in characters:
                        characters.pop()
                else:
                    characters.append(char)
            else:
                characters.append(char)
        # print(f'{characters}') # DEBUG

        return characters.count('*')
