"""
题号:242
题目:有效的字母异位词
难度:Easy
考点:计数数组 / Counter
链接:https://leetcode.cn/problems/valid-anagram/

判断 t 是否是 s 的字母异位词(字母种类和数量完全相同,顺序可变)。

Constraints: 1 <= len(s), len(t) <= 5*10^4,小写英文字母。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


# def is_anagram(s: str, t: str) -> bool:
#     if len(s) != len(t):
#         return False
#     hashmap1, hashmap2= {},{}
#     for m in s :
#         hashmap1[m] = hashmap1.get(m,0) + 1
#     for n in t :
#         hashmap2[n] = hashmap2.get(n,0) + 1
#     return hashmap1 == hashmap2

# 优化：只用一个hash表，一个做插入，一个做删除，如果最后能空就True
# def is_anagram(s: str, t: str) -> bool:
#     if len(s) != len(t):
#         return False
#     hashmap1 = {}
#     for m in s :
#         hashmap1[m] = hashmap1.get(m,0) + 1
#     for n in t :
#         hashmap1[n] = hashmap1.get(n,0) - 1
#         if hashmap1[n] < 0 :
#             return False
#     return True

# # 这道题本意是考数组，可以建一个26位的列表（数组），这些字符串都是小写字母，可以考虑用ascII码计算
# def is_anagram(s: str, t: str) -> bool:
#     if len(s) != len(t):
#         return False
#     cnt = [0] * 26
#     for c in s:
#         cnt[ord(c) - ord('a')] += 1  #下标0就是对应a,1对应b，这里逻辑跟hash表一致，先加后减，这里可以把ord["a"]直接换成97
#     for c in t:
#         cnt[ord(c) - ord('a')] -= 1
#     return all(x == 0 for x in cnt) #这里也可以优化，做一个早停跟法2一样，优化版本如下

#优化完成的版本
def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    cnt = [0] * 26
    for c in s:
        cnt[ord(c) - 97] += 1  #下标0就是对应a,1对应b，这里逻辑跟hash表一致，先加后减，这里可以把ord["a"]直接换成97
    for c in t:
        cnt[ord(c) - 97] -= 1
        if cnt[ord(c) - 97] < 0 :
            return False
    return True

# 其他的方法更快，但不适合考题：
# Counter（CPython 上最快、最省代码）
from collections import Counter

def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)
# Counter 的构建与比较基本都在 C 层，元素多时优势明显。如果面试要求手写，就交数组版；如果在生产/练习追求速度，直接用 Counter。

#  sorted（一行党，短串极快）
def is_anagram(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)
# 复杂度 O(n log n)，但 sorted 和字符串比较都是 C 层，短串经常比手写数组还快。不推荐作为正解，因为复杂度劣势，且面试官会追问。


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert is_anagram('anagram', 'nagaram') is True
    assert is_anagram('rat', 'car') is False
    assert is_anagram('a', 'a') is True
    assert is_anagram('ab', 'abc') is False      # 长度不同
    assert is_anagram('', '') is True            # 空输入
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
