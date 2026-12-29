"""
题号:494
题目:目标和
难度:Medium
考点:01 背包变形
链接:https://leetcode.cn/problems/target-sum/

给每个数前加 + 或 -,使总和等于 target,返回方案数。

Constraints: 1 <= len(nums) <= 20, 0 <= nums[i] <= 1000。

转化:P - N = target 且 P + N = sum -> P = (sum + target) // 2,变成 01 背包计数。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def find_target_sum_ways(nums: list[int], target: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert find_target_sum_ways([1,1,1,1,1], 3) == 5
    assert find_target_sum_ways([1], 1) == 1
    assert find_target_sum_ways([1], 2) == 0
    assert find_target_sum_ways([0,0,0,0,0,0,0,0,1], 1) == 256
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
