class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        max_far = -1
        current = 0

        for num in range(len(arr) - 1, -1, -1):
                current = arr[num]
                arr[num] = max_far
                max_far = max(max_far, current)
        
        return arr

        