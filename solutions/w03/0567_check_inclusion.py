"""
题号:567
题目:字符串的排列
难度:Medium
考点:固定窗口
链接:https://leetcode.cn/problems/permutation-in-string/

判断 s2 是否包含 s1 的某个排列(连续子串)。

Constraints: 1 <= len(s1), len(s2) <= 10^4,小写字母。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def check_inclusion(s1: str, s2: str) -> bool:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert check_inclusion('ab', 'eidbaooo') is True
    assert check_inclusion('ab', 'eidboaoo') is False
    assert check_inclusion('a', 'a') is True
    assert check_inclusion('abc', 'ab') is False   # s1 比 s2 长
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
