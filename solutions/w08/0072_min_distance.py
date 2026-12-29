"""
题号:72
题目:编辑距离
难度:Medium
考点:二维 DP(高频难)
链接:https://leetcode.cn/problems/edit-distance/

返回把 word1 变成 word2 的最少操作次数(插入/删除/替换各算 1)。

Constraints: 0 <= len <= 500。

经典题:相等取斜对角;不等取 min(插入, 删除, 替换) + 1。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def min_distance(word1: str, word2: str) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert min_distance('horse', 'ros') == 3
    assert min_distance('intention', 'execution') == 5
    assert min_distance('', 'abc') == 3         # 空串
    assert min_distance('abc', 'abc') == 0
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
