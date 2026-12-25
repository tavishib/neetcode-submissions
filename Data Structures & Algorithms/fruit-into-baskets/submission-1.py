class Solution:
    def totalFruit(self, fruits: List[int]) -> int:

        if len(fruits) < 2:
            return len(fruits)
        left, right = 0, 1
        maxFruits = 0
        fruitMap = {}
        fruitMap[fruits[0]] = 0

        while left < right and right < len(fruits):
            if fruits[right] not in fruitMap and len(fruitMap) >= 2:
                maxFruits = max(maxFruits, right - left)
                minIndex = min(fruitMap, key = fruitMap.get)
                left = fruitMap[minIndex] + 1
                del fruitMap[minIndex]
            fruitMap[fruits[right]] = right
            right += 1

        return max(maxFruits, right-left)