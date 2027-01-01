class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointer approach
        left_index = 0
        right_index = len(numbers)-1

        total = -999999999999999999999999999999

        while total != target:
            total = numbers[left_index] + numbers[right_index]
            if total == target:
                break
            elif total > target:
                right_index -= 1
            else:
                left_index += 1

        
        return [left_index+1, right_index+1]