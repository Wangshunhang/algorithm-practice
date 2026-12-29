"""
题号:67
题目:二进制求和
难度:Easy
考点:字符串模拟
链接:https://leetcode.cn/problems/add-binary/

两个二进制字符串相加,返回和的二进制字符串(无前导0)。

Constraints: 1 <= len(a), len(b) <= 10^4。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""

# 1、笨比写法
def add_binary(a: str, b: str) -> str:
    i = len(a) -1
    j = len(b) -1 
    cnt = 0
    res = []
    while i >=0 or j >=0 or cnt :
        bit_a = int(a[i]) if i >= 0 else 0 #字符串转成数字，这里写个判断       是为了如果ij短的先循环完了，可能出现-1
        bit_b = int(b[j]) if j >= 0 else 0
        if bit_a + bit_b +cnt >= 2:
            res.append(bit_a + bit_b + cnt -2)
            cnt = 1
        else :
            res.append(bit_a + bit_b + cnt)
            cnt = 0
        i -= 1
        j -= 1
    return "".join(str(x) for x in reversed(res))

# 2、答案
def add_binary(a: str, b: str) -> str:
    i, j = len(a) - 1, len(b) - 1
    carry = 0
    res = []

    while i >= 0 or j >= 0 or carry:
        bit_a = int(a[i]) if i >= 0 else 0
        bit_b = int(b[j]) if j >= 0 else 0

        total = bit_a + bit_b + carry
        res.append(str(total % 2))
        carry = total // 2

        i -= 1
        j -= 1

    return ''.join(reversed(res))

# 其他答案
# 1. 补零 + for（不用 while）
# 先把短字符串左边补 0，对齐后反向遍历：
# python
# def add_binary(a: str, b: str) -> str:
#     n = max(len(a), len(b))
#     a = a.zfill(n)
#     b = b.zfill(n)

#     carry = 0
#     res = []

#     for i in range(n - 1, -1, -1):
#         total = int(a[i]) + int(b[i]) + carry
#         res.append(str(total % 2))
#         carry = total // 2

#     if carry:
#         res.append("1")

#     return "".join(reversed(res))
# 特点：长度提前确定，适合练习 for + range。
# 2. 直接转成整数（最短）
# python
# def add_binary(a: str, b: str) -> str:
#     return bin(int(a, 2) + int(b, 2))[2:]
# int(a, 2)：把二进制字符串转成十进制整数
# bin(...)：把结果转成二进制字符串
# [2:]：去掉 bin() 自带的 0b
# 示例：
# python
# bin(3 + 1)  # '0b100'
# # [2:] → '100'
# 特点：Python 写起来最短，但面试中通常不建议作为主解法，因为其他语言可能涉及整数溢出。
# 3. 每轮处理一个字符串的最后一位
# 不用维护两个下标：
# python
# def add_binary(a: str, b: str) -> str:
#     carry = 0
#     res = []

#     while a or b or carry:
#         bit_a = int(a[-1]) if a else 0
#         bit_b = int(b[-1]) if b else 0

#         total = bit_a + bit_b + carry
#         res.append(str(total % 2))
#         carry = total // 2

#         a = a[:-1]
#         b = b[:-1]

#     return "".join(reversed(res))
# 特点：
# a[-1] 取当前最后一位
# a[:-1] 去掉最后一位
# 每次切片都会产生新字符串，因此效率不如双指针版
# 4. 不反转，直接放前面
# python
# def add_binary(a: str, b: str) -> str:
#     i, j = len(a) - 1, len(b) - 1
#     carry = 0
#     res = []

#     while i >= 0 or j >= 0 or carry:
#         bit_a = int(a[i]) if i >= 0 else 0
#         bit_b = int(b[j]) if j >= 0 else 0

#         total = bit_a + bit_b + carry
#         res.insert(0, str(total % 2))
#         carry = total // 2

#         i -= 1
#         j -= 1

#     return "".join(res)


# 这里每算出一位就插到最前面，所以最后不用 reversed()。不过 insert(0, ...) 会移动已有元素，通常还是 append + reversed 更自然。
# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert add_binary('11', '1') == '100'
    assert add_binary('1010', '1011') == '10101'
    assert add_binary('0', '0') == '0'
    assert add_binary('1', '1') == '10'
    assert add_binary('1111', '1111') == '11110'
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
