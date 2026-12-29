"""
题号:394
题目:字符串解码
难度:Medium
考点:栈
链接:https://leetcode.cn/problems/decode-string/

解码 k[encoded] 形式(可能嵌套),如 3[a2[c]] -> accaccacc。

Constraints: 1 <= len(s) <= 30,数字只表示重复次数。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def decode_string(s: str) -> str:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert decode_string('3[a]2[bc]') == 'aaabcbc'
    assert decode_string('3[a2[c]]') == 'accaccacc'
    assert decode_string('2[abc]3[cd]ef') == 'abcabccdcdcdef'
    assert decode_string('abc') == 'abc'        # 无编码
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
