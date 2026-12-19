class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            desired = target - numbers[i]
            left = i+1
            right = len(numbers)

            while left < right:
                middle = int((left+right)/2)

                if desired < numbers[middle]:
                    right = middle

                elif desired > numbers[middle]:
                    left = middle + 1

                elif desired == numbers[middle]:
                    return [i + 1, middle + 1]
        return []