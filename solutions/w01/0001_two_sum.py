"""
题号:1
题目:两数之和
难度:Easy
考点:哈希表
链接:https://leetcode.cn/problems/two-sum/

给定整数数组 nums 和目标值 target,返回和为 target 的两个数的下标。

Constraints: 2 <= len(nums) <= 10^4, -10^9 <= nums[i] <= 10^9, 只有一个答案,同一元素不能重复用。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    """返回下标列表。题目保证有且只有一个答案。"""
    if not nums :
        return []
    # 1 暴力枚举
    # for i in range(len(nums)):
    #     for j in range(i+1,len(nums)):
    #         if nums[i] + nums[j] == target :
    #             return [i,j]
    # 2 建一个哈希表
    hashmap = {}
    for k,v in enumerate(nums) :
        if target - v in hashmap :
            return [hashmap[target - v],k]
        hashmap[nums[k]] = k


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert two_sum([2 , 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-3, 4, 3, 90], 0) == [0, 2]   # 负数

    print("通过")
