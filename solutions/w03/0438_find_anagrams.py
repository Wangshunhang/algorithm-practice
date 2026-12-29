"""
题号:438
题目:找到字符串中所有字母异位词
难度:Medium
考点:固定窗口 + 计数
链接:https://leetcode.cn/problems/find-all-anagrams-in-a-string/

返回 s 中所有 p 的字母异位词子串的起始下标。

Constraints: 1 <= len(s), len(p) <= 3*10^4,小写字母。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def find_anagrams(s: str, p: str) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert find_anagrams('cbaebabacd', 'abc') == [0, 6]
    assert find_anagrams('abab', 'ab') == [0, 1, 2]
    assert find_anagrams('a', 'a') == [0]
    assert find_anagrams('a', 'b') == []
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
