"""
题号:75
题目:颜色分类
难度:Medium
考点:三指针(荷兰国旗)
链接:https://leetcode.cn/problems/sort-colors/

原地排序,元素只有 0/1/2。不能用内置排序。

Constraints: 1 <= len(nums) <= 300。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def sort_colors(nums: list[int]) -> None:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]; sort_colors(a)
    assert a == [0, 0, 1, 1, 2, 2]
    b = [2, 0, 1]; sort_colors(b)
    assert b == [0, 1, 2]
    c = [0]; sort_colors(c)
    assert c == [0]                        # 单元素
    d = [1, 1, 0]; sort_colors(d)
    assert d == [0, 1, 1]
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
