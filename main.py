from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    for idx1, val1 in enumerate(nums):
        for idx2, val2 in enumerate(nums):
            if idx1 == idx2:
                continue

            if val1 + val2 == target:
                return [idx1, idx2]

    return

if __name__ == "__main__":
    nums: List[int] = [2, 7, 11, 15]
    target = 9
    print(twoSum(nums, target))
