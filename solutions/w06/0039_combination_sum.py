"""
题号:39
题目:组合总和
难度:Medium
考点:回溯 + 可重复选
链接:https://leetcode.cn/problems/combination-sum/

从无重复正整数数组中选出和为 target 的组合(可重复选),不能有重复组合。

Constraints: 1 <= len(candidates) <= 30, 1 <= target <= 40。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert sorted(map(sorted, combination_sum([2,3,6,7], 7))) == [[2,2,3],[7]]
    assert sorted(map(sorted, combination_sum([2,3,5], 8))) == [[2,2,2,2],[2,3,3],[3,5]]
    assert combination_sum([2], 1) == []        # 无解
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
