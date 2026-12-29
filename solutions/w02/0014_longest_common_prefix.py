"""
题号:14
题目:最长公共前缀
难度:Easy
考点:字符串
链接:https://leetcode.cn/problems/longest-common-prefix/

返回字符串数组的最长公共前缀,没有则返回 ''。

Constraints: 1 <= len(strs) <= 200, 1 <= len(strs[i]) <= 200。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def longest_common_prefix(strs: list[str]) -> str:
    if not strs:
        return ""
    min_len = min(len(x) for x in strs)
    for i in range(min_len):
        aaa = strs[0][i]
        for m in strs[1:]:
            if m[i] != aaa :
                return strs[0][:i]
    return strs[0][:min_len]


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert longest_common_prefix(['flower', 'flow', 'flight']) == 'fl'
    assert longest_common_prefix(['dog', 'racecar', 'car']) == ''
    assert longest_common_prefix(['a']) == 'a'          # 单元素
    assert longest_common_prefix(['abc', 'abc']) == 'abc'
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
