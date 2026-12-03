class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        return 2 if abs(z - y) < abs(z - x) else 1 if abs(z - y) > abs(z - x) else 0
