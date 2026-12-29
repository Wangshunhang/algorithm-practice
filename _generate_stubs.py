# -*- coding: utf-8 -*-
"""批量生成 80 道题目的空白练习模板。

用法(在 algorithm-practice 目录下):
    python _generate_stubs.py

会读取本文件内的题目表,在 solutions/wXX/ 下生成:
    题号_英文名.py

规则:
  - 若目标文件已存在,跳过(不覆盖你已写的内容)
  - 加 --force 参数则强制覆盖
  - 每个文件包含:题面摘要、函数签名、边界用例断言(故意留空实现,
    所以第一次运行会 AssertionError,这是正常的)
"""

import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

TEMPLATE = '''"""
题号:{num}
题目:{title}
难度:{difficulty}
考点:{topic}
链接:https://leetcode.cn/problems/{slug}/

{summary}

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


{signature}


# ---------- 边界用例 ----------
if __name__ == "__main__":
{asserts}
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"\n    print("通过")
'''

# (week, 题号, 英文短名, 标题, 难度, 考点, slug, 函数签名, 题面摘要, 断言列表)
PROBLEMS = [
    # ================= W1 =================
    (1, 1, "two_sum", "两数之和", "Easy", "哈希表", "two-sum",
     "def two_sum(nums: list[int], target: int) -> list[int]:",
     "给定整数数组 nums 和目标值 target,返回和为 target 的两个数的下标。\n"
     "Constraints: 2 <= len(nums) <= 10^4, -10^9 <= nums[i] <= 10^9, 只有一个答案,同一元素不能重复用。",
     ["    assert two_sum([2, 7, 11, 15], 9) == [0, 1]",
      "    assert two_sum([3, 2, 4], 6) == [1, 2]",
      "    assert two_sum([3, 3], 6) == [0, 1]",
      "    assert two_sum([-3, 4, 3, 90], 0) == [0, 2]   # 负数"]),

    (1, 20, "valid_parentheses", "有效的括号", "Easy", "栈 / 字符串", "valid-parentheses",
     "def is_valid(s: str) -> bool:",
     "给定只包含 '(' ')' '{' '}' '[' ']' 的字符串 s,判断括号是否有效闭合。\n"
     "Constraints: 1 <= len(s) <= 10^4。",
     ["    assert is_valid('()') is True",
      "    assert is_valid('()[]{}') is True",
      "    assert is_valid('(]') is False",
      "    assert is_valid('([)]') is False   # 注意顺序",
      "    assert is_valid('{[]}') is True",
      "    assert is_valid('(') is False      # 单元素/未闭合"]),

    (1, 217, "contains_duplicate", "存在重复元素", "Easy", "哈希集合", "contains-duplicate",
     "def contains_duplicate(nums: list[int]) -> bool:",
     "如果数组中存在某个元素出现至少两次,返回 True,否则 False。\n"
     "Constraints: 1 <= len(nums) <= 10^5, -10^9 <= nums[i] <= 10^9。",
     ["    assert contains_duplicate([1, 2, 3, 1]) is True",
      "    assert contains_duplicate([1, 2, 3, 4]) is False",
      "    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True",
      "    assert contains_duplicate([1]) is False        # 单元素",
      "    assert contains_duplicate([]) is False         # 空输入",
      "    assert contains_duplicate([-1, -1]) is True    # 负数"]),

    (1, 242, "valid_anagram", "有效的字母异位词", "Easy", "计数数组 / Counter", "valid-anagram",
     "def is_anagram(s: str, t: str) -> bool:",
     "判断 t 是否是 s 的字母异位词(字母种类和数量完全相同,顺序可变)。\n"
     "Constraints: 1 <= len(s), len(t) <= 5*10^4,小写英文字母。",
     ["    assert is_anagram('anagram', 'nagaram') is True",
      "    assert is_anagram('rat', 'car') is False",
      "    assert is_anagram('a', 'a') is True",
      "    assert is_anagram('ab', 'abc') is False      # 长度不同",
      "    assert is_anagram('', '') is True            # 空输入"]),

    (1, 136, "single_number", "只出现一次的数字", "Easy", "异或 / 哈希", "single-number",
     "def single_number(nums: list[int]) -> int:",
     "除某个元素只出现一次外,其余元素都出现两次,找出那个只出现一次的。\n"
     "Constraints: 1 <= len(nums) <= 3*10^4, -3*10^4 <= nums[i] <= 3*10^4。\n"
     "进阶:线性时间 + 常数空间(提示:异或)。",
     ["    assert single_number([2, 2, 1]) == 1",
      "    assert single_number([4, 1, 2, 1, 2]) == 4",
      "    assert single_number([1]) == 1               # 单元素",
      "    assert single_number([-1, -1, 2]) == 2       # 负数"]),

    (1, 169, "majority_element", "多数元素", "Easy", "哈希 / 摩尔投票", "majority-element",
     "def majority_element(nums: list[int]) -> int:",
     "返回出现次数超过 len(nums)/2 的元素(题目保证存在)。\n"
     "Constraints: 1 <= len(nums) <= 5*10^4, 元素可正可负。\n"
     "进阶:O(n) 时间 O(1) 空间(摩尔投票)。",
     ["    assert majority_element([3, 2, 3]) == 3",
      "    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2",
      "    assert majority_element([1]) == 1            # 单元素",
      "    assert majority_element([-1, -1, 2]) == -1   # 负数"]),

    (1, 26, "remove_duplicates", "删除有序数组中的重复项", "Easy", "双指针(原地)", "remove-duplicates-from-sorted-array",
     "def remove_duplicates(nums: list[int]) -> int:",
     "数组已按非递减排序,原地去重,返回去重后的长度 k(num中前k个元素应为去重结果)。\n"
     "Constraints: 1 <= len(nums) <= 3*10^4, 已排序。不要使用额外数组。\n"
     "注意:返回值是长度,LeetCode 会自动检查前 k 个元素。",
     ["    a = [1, 1, 2]",
      "    assert remove_duplicates(a) == 2 and a[:2] == [1, 2]",
      "    b = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]",
      "    assert remove_duplicates(b) == 5 and b[:5] == [0, 1, 2, 3, 4]",
      "    c = [1]",
      "    assert remove_duplicates(c) == 1   # 单元素",
      "    d = [1, 1, 1]",
      "    assert remove_duplicates(d) == 1   # 全重复"]),

    (1, 27, "remove_element", "移除元素", "Easy", "双指针(原地)", "remove-element",
     "def remove_element(nums: list[int], val: int) -> int:",
     "原地移除所有等于 val 的元素,返回剩余元素个数 k。\n"
     "Constraints: 0 <= len(nums) <= 100, 0 <= val <= 100。不要使用额外数组。",
     ["    a = [3, 2, 2, 3]",
      "    assert remove_element(a, 3) == 2 and sorted(a[:2]) == [2, 2]",
      "    b = [0, 1, 2, 2, 3, 0, 4, 2]",
      "    assert remove_element(b, 2) == 5 and sorted(b[:5]) == [0, 0, 1, 3, 4]",
      "    c = []",
      "    assert remove_element(c, 1) == 0     # 空输入",
      "    d = [1]",
      "    assert remove_element(d, 1) == 0     # 全部删掉"]),

    # ================= W2 =================
    (2, 88, "merge_sorted_array", "合并两个有序数组", "Easy", "双指针(从后往前)", "merge-sorted-array",
     "def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:",
     "nums1 有 m+n 个位置,前 m 个有效;把 nums2 合并进 nums1 并保持有序。原地修改 nums1。\n"
     "Constraints: 0 <= m, n <= 200。",
     ["    a = [1, 2, 3, 0, 0, 0]; merge(a, 3, [2, 5, 6], 3)",
      "    assert a == [1, 2, 2, 3, 5, 6]",
      "    b = [1]; merge(b, 1, [], 0)",
      "    assert b == [1]                       # n=0",
      "    c = [0]; merge(c, 0, [1], 1)",
      "    assert c == [1]                       # m=0"]),

    (2, 14, "longest_common_prefix", "最长公共前缀", "Easy", "字符串", "longest-common-prefix",
     "def longest_common_prefix(strs: list[str]) -> str:",
     "返回字符串数组的最长公共前缀,没有则返回 ''。\n"
     "Constraints: 1 <= len(strs) <= 200, 1 <= len(strs[i]) <= 200。",
     ["    assert longest_common_prefix(['flower', 'flow', 'flight']) == 'fl'",
      "    assert longest_common_prefix(['dog', 'racecar', 'car']) == ''",
      "    assert longest_common_prefix(['a']) == 'a'          # 单元素",
      "    assert longest_common_prefix(['abc', 'abc']) == 'abc'"]),

    (2, 66, "plus_one", "加一", "Easy", "数组模拟", "plus-one",
     "def plus_one(digits: list[int]) -> list[int]:",
     "非负整数用数字数组表示,加一后返回新数组。\n"
     "Constraints: 1 <= len(digits) <= 100, digits[i] ∈ [0,9],最高位不含前导0(除0本身)。",
     ["    assert plus_one([1, 2, 3]) == [1, 2, 4]",
      "    assert plus_one([4, 3, 2, 1]) == [4, 3, 2, 2]",
      "    assert plus_one([9]) == [1, 0]                  # 单元素进位",
      "    assert plus_one([9, 9, 9]) == [1, 0, 0, 0]      # 全9进位",
      "    assert plus_one([0]) == [1]"]),

    (2, 67, "add_binary", "二进制求和", "Easy", "字符串模拟", "add-binary",
     "def add_binary(a: str, b: str) -> str:",
     "两个二进制字符串相加,返回和的二进制字符串(无前导0)。\n"
     "Constraints: 1 <= len(a), len(b) <= 10^4。",
     ["    assert add_binary('11', '1') == '100'",
      "    assert add_binary('1010', '1011') == '10101'",
      "    assert add_binary('0', '0') == '0'",
      "    assert add_binary('1', '1') == '10'",
      "    assert add_binary('1111', '1111') == '11110'"]),

    (2, 283, "move_zeroes", "移动零", "Easy", "双指针", "move-zeroes",
     "def move_zeroes(nums: list[int]) -> None:",
     "把所有 0 移到末尾,保持非零元素的相对顺序。原地修改。\n"
     "Constraints: 1 <= len(nums) <= 10^4。",
     ["    a = [0, 1, 0, 3, 12]; move_zeroes(a)",
      "    assert a == [1, 3, 12, 0, 0]",
      "    b = [0]; move_zeroes(b)",
      "    assert b == [0]                       # 单元素全0",
      "    c = [1, 2]; move_zeroes(c)",
      "    assert c == [1, 2]                    # 没有0",
      "    d = [0, 0, 1]; move_zeroes(d)",
      "    assert d == [1, 0, 0]"]),

    (2, 350, "intersect", "两个数组的交集 II", "Easy", "计数 / Counter", "intersection-of-two-arrays-ii",
     "def intersect(nums1: list[int], nums2: list[int]) -> list[int]:",
     "返回两个数组的交集(每个元素出现次数取较小值)。结果顺序不限。\n"
     "Constraints: 1 <= len(nums) <= 1000。",
     ["    assert sorted(intersect([1, 2, 2, 1], [2, 2])) == [2, 2]",
      "    assert sorted(intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]",
      "    assert intersect([1], [2]) == []               # 无交集",
      "    assert sorted(intersect([1, 1], [1])) == [1]    # 重复元素取较小次数"]),

    (2, 268, "missing_number", "丢失的数字", "Easy", "数学 / 异或", "missing-number",
     "def missing_number(nums: list[int]) -> int:",
     "nums 包含 [0, n] 中的 n 个数,找出缺失的那个。\n"
     "Constraints: 1 <= len(nums) <= 10^4。\n"
     "进阶:O(n) 时间 O(1) 空间。",
     ["    assert missing_number([3, 0, 1]) == 2",
      "    assert missing_number([0, 1]) == 2",
      "    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8",
      "    assert missing_number([0]) == 1     # 单元素"]),

    (2, 189, "rotate", "轮转数组", "Medium", "数组反转技巧", "rotate-array",
     "def rotate(nums: list[int], k: int) -> None:",
     "将数组向右轮转 k 步。原地修改。\n"
     "Constraints: 1 <= len(nums) <= 10^5, 0 <= k <= 10^5。\n"
     "技巧:k 可能大于 len(nums),记得先取模;三次反转法可做到 O(1) 空间。",
     ["    a = [1, 2, 3, 4, 5, 6, 7]; rotate(a, 3)",
      "    assert a == [5, 6, 7, 1, 2, 3, 4]",
      "    b = [-1, -100, 3, 99]; rotate(b, 2)",
      "    assert b == [3, 99, -1, -100]",
      "    c = [1]; rotate(c, 5)",
      "    assert c == [1]                       # k > len", 
      "    d = [1, 2]; rotate(d, 0)",
      "    assert d == [1, 2]                    # k=0"]),

    # ================= W3 =================
    (3, 125, "is_palindrome", "验证回文串", "Easy", "对撞双指针", "valid-palindrome",
     "def is_palindrome(s: str) -> bool:",
     "只考虑字母和数字字符,忽略大小写,判断是否回文。\n"
     "Constraints: 1 <= len(s) <= 2*10^5,含空格和标点。",
     ["    assert is_palindrome('A man, a plan, a canal: Panama') is True",
      "    assert is_palindrome('race a car') is False",
      "    assert is_palindrome(' ') is True          # 只有空白(无字符视为回文)",
      "    assert is_palindrome('0P') is False",
      "    assert is_palindrome('.,') is True          # 只有标点"]),

    (3, 167, "two_sum_ii", "两数之和 II - 输入有序数组", "Medium", "对撞双指针", "two-sum-ii-input-array-is-sorted",
     "def two_sum_ii(numbers: list[int], target: int) -> list[int]:",
     "有序数组(非递减),返回和为 target 的两个数下标(从 1 开始)。\n"
     "Constraints: 2 <= len(numbers) <= 3*10^4, 已排序, 只有一个答案。\n"
     "要求:O(1) 额外空间(不要用 dict)。",
     ["    assert two_sum_ii([2, 7, 11, 15], 9) == [1, 2]",
      "    assert two_sum_ii([2, 3, 4], 6) == [1, 3]",
      "    assert two_sum_ii([-1, 0], -1) == [1, 2]",
      "    assert two_sum_ii([-3, 3, 4, 90], 0) == [1, 2]   # 负数"]),

    (3, 11, "max_area", "盛最多水的容器", "Medium", "对撞双指针", "container-with-most-water",
     "def max_area(height: list[int]) -> int:",
     "给定高度数组,选两条线,返回能装的最大水量。\n"
     "Constraints: 2 <= len(height) <= 10^5, 0 <= height[i] <= 10^4。",
     ["    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49",
      "    assert max_area([1, 1]) == 1",
      "    assert max_area([4, 3, 2, 1, 4]) == 16",
      "    assert max_area([1, 2]) == 1"]),

    (3, 15, "three_sum", "三数之和", "Medium", "排序 + 双指针", "3sum",
     "def three_sum(nums: list[int]) -> list[int]:",
     "找出所有和为 0 的三元组(不能重复)。\n"
     "Constraints: 3 <= len(nums) <= 3000, -10^5 <= nums[i] <= 10^5。\n"
     "关键点:排序 + 固定第一个数 + 双指针;注意去重逻辑。",
     ["    assert sorted(three_sum([-1, 0, 1, 2, -1, -4])) == [(-1, -1, 2), (-1, 0, 1)]",
      "    assert three_sum([0, 1, 1]) == []",
      "    assert three_sum([0, 0, 0]) == [(0, 0, 0)]",
      "    assert three_sum([1, 2, -2, -1]) == []          # 无答案"]),

    (3, 3, "length_of_longest_substring", "无重复字符的最长子串", "Medium", "滑动窗口", "longest-substring-without-repeating-characters",
     "def length_of_longest_substring(s: str) -> int:",
     "返回不含重复字符的最长子串的长度。\n"
     "Constraints: 0 <= len(s) <= 5*10^4,可为任意 ASCII。",
     ["    assert length_of_longest_substring('abcabcbb') == 3",
      "    assert length_of_longest_substring('bbbbb') == 1",
      "    assert length_of_longest_substring('pwwkew') == 3",
      "    assert length_of_longest_substring('') == 0          # 空串",
      "    assert length_of_longest_substring(' ') == 1",
      "    assert length_of_longest_substring('dvdf') == 3"]),

    (3, 209, "min_sub_array_len", "长度最小的子数组", "Medium", "滑动窗口", "minimum-size-subarray-sum",
     "def min_sub_array_len(target: int, nums: list[int]) -> int:",
     "返回和 >= target 的最短连续子数组长度,没有则返回 0。\n"
     "Constraints: 1 <= len(nums) <= 10^5, nums[i] > 0。",
     ["    assert min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2",
      "    assert min_sub_array_len(4, [1, 4, 4]) == 1",
      "    assert min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0",
      "    assert min_sub_array_len(15, [1, 2, 3, 4, 5]) == 5  # 全用上"]),

    (3, 438, "find_anagrams", "找到字符串中所有字母异位词", "Medium", "固定窗口 + 计数", "find-all-anagrams-in-a-string",
     "def find_anagrams(s: str, p: str) -> list[int]:",
     "返回 s 中所有 p 的字母异位词子串的起始下标。\n"
     "Constraints: 1 <= len(s), len(p) <= 3*10^4,小写字母。",
     ["    assert find_anagrams('cbaebabacd', 'abc') == [0, 6]",
      "    assert find_anagrams('abab', 'ab') == [0, 1, 2]",
      "    assert find_anagrams('a', 'a') == [0]",
      "    assert find_anagrams('a', 'b') == []"]),

    (3, 567, "check_inclusion", "字符串的排列", "Medium", "固定窗口", "permutation-in-string",
     "def check_inclusion(s1: str, s2: str) -> bool:",
     "判断 s2 是否包含 s1 的某个排列(连续子串)。\n"
     "Constraints: 1 <= len(s1), len(s2) <= 10^4,小写字母。",
     ["    assert check_inclusion('ab', 'eidbaooo') is True",
      "    assert check_inclusion('ab', 'eidboaoo') is False",
      "    assert check_inclusion('a', 'a') is True",
      "    assert check_inclusion('abc', 'ab') is False   # s1 比 s2 长"]),

    (3, 76, "min_window", "最小覆盖子串", "Hard", "滑动窗口(了解思路即可)", "minimum-window-substring",
     "def min_window(s: str, t: str) -> str:",
     "返回 s 中涵盖 t 所有字符的最短子串,没有则返回 ''。\n"
     "Constraints: 1 <= len(s), len(t) <= 10^5,含大小写字母。\n"
     "这是滑动窗口的最终 boss,做不出来不丢人,理解「如何维护 needed 计数」即可。",
     ["    assert min_window('ADOBECODEBANC', 'ABC') == 'BANC'",
      "    assert min_window('a', 'a') == 'a'",
      "    assert min_window('a', 'aa') == ''      # t 的字符数超过 s",
      "    assert min_window('aa', 'aa') == 'aa'"]),

    (3, 303, "num_array_region_sum", "区域和检索 - 数组不可变", "Easy", "前缀和", "range-sum-query-immutable",
     "class NumArray:\n    def __init__(self, nums: list[int]):\n        ...\n\n    def sum_range(self, left: int, right: int) -> int:\n        ...",
     "实现 NumArray 类,支持 sum_range(left, right) 返回闭区间和。\n"
     "Constraints: 1 <= len(nums) <= 10^4,最多 10^4 次调用。\n"
     "关键:构造函数里预处理前缀和,每次查询 O(1)。",
     ["    na = NumArray([-2, 0, 3, -5, 2, -1])",
      "    assert na.sum_range(0, 2) == 1",
      "    assert na.sum_range(2, 5) == -1",
      "    assert na.sum_range(0, 0) == -2         # 单点",
      "    assert na.sum_range(0, 5) == -3         # 全体"]),

    (3, 560, "subarray_sum", "和为 K 的子数组", "Medium", "前缀和 + 哈希", "subarray-sum-equals-k",
     "def subarray_sum(nums: list[int], k: int) -> int:",
     "返回和为 k 的连续子数组个数。\n"
     "Constraints: 1 <= len(nums) <= 2*10^4, -1000 <= nums[i] <= 1000, k 任意。\n"
     "注意:数组可能有负数,所以不能用滑动窗口;用「前缀和 + 哈希表计数」。",
     ["    assert subarray_sum([1, 1, 1], 2) == 2",
      "    assert subarray_sum([1, 2, 3], 3) == 2",
      "    assert subarray_sum([1], 0) == 0",
      "    assert subarray_sum([-1, -1, 1], 0) == 1",
      "    assert subarray_sum([1], 1) == 1"]),

    (3, 724, "pivot_index", "寻找数组的中心下标", "Easy", "前缀和", "find-pivot-index",
     "def pivot_index(nums: list[int]) -> int:",
     "返回左侧元素和等于右侧元素和的下标,没有则 -1。\n"
     "Constraints: 1 <= len(nums) <= 10^4,可含负数。",
     ["    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3",
      "    assert pivot_index([1, 2, 3]) == -1",
      "    assert pivot_index([2, 1, -1]) == 0",
      "    assert pivot_index([1]) == 0            # 单元素,左右和都是0"]),

    # ================= W4 =================
    (4, 912, "sort_array", "排序数组", "Medium", "手写快排 / 归并(理解用)", "sort-an-array",
     "def sort_array(nums: list[int]) -> list[int]:",
     "对数组升序排序。\n"
     "Constraints: 1 <= len(nums) <= 5*10^4, -5*10^4 <= nums[i] <= 5*10^4。\n"
     "要求:自己手写快排或归并,**不要直接 return sorted(nums)**。这是理解用,不是练习调库。",
     ["    assert sort_array([5, 2, 3, 1]) == [1, 2, 3, 5]",
      "    assert sort_array([5, 1, 1, 2, 0, 0]) == [0, 0, 1, 1, 2, 5]",
      "    assert sort_array([1]) == [1]",
      "    assert sort_array([-1, -100, 3, 99]) == [-100, -1, 3, 99]"]),

    (4, 56, "merge_intervals", "合并区间", "Medium", "排序 + 扫描", "merge-intervals",
     "def merge(intervals: list[list[int]]) -> list[list[int]]:",
     "合并所有重叠区间。\n"
     "Constraints: 1 <= len(intervals) <= 10^4, start <= end。",
     ["    assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]",
      "    assert merge([[1,4],[4,5]]) == [[1,5]]           # 端点相接也算重叠",
      "    assert merge([[1,4],[0,4]]) == [[0,4]]",
      "    assert merge([[1,4],[2,3]]) == [[1,4]]           # 完全包含"]),

    (4, 75, "sort_colors", "颜色分类", "Medium", "三指针(荷兰国旗)", "sort-colors",
     "def sort_colors(nums: list[int]) -> None:",
     "原地排序,元素只有 0/1/2。不能用内置排序。\n"
     "Constraints: 1 <= len(nums) <= 300。",
     ["    a = [2, 0, 2, 1, 1, 0]; sort_colors(a)",
      "    assert a == [0, 0, 1, 1, 2, 2]",
      "    b = [2, 0, 1]; sort_colors(b)",
      "    assert b == [0, 1, 2]",
      "    c = [0]; sort_colors(c)",
      "    assert c == [0]                        # 单元素",
      "    d = [1, 1, 0]; sort_colors(d)",
      "    assert d == [0, 1, 1]"]),

    (4, 215, "find_kth_largest", "数组中的第 K 个最大元素", "Medium", "堆 / 快速选择", "kth-largest-element-in-an-array",
     "def find_kth_largest(nums: list[int], k: int) -> int:",
     "返回数组中第 k 大的元素(排序后从大到数第 k 个)。\n"
     "Constraints: 1 <= len(nums) <= 10^5, 1 <= k <= len(nums)。\n"
     "Python 技巧:用 heapq.nlargest 或手写小顶堆。",
     ["    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5",
      "    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4",
      "    assert find_kth_largest([1], 1) == 1",
      "    assert find_kth_largest([-1, -2], 1) == -1   # 负数"]),

    (4, 692, "top_k_frequent", "前 K 个高频单词", "Medium", "堆 + 排序", "top-k-frequent-words",
     "def top_k_frequent(words: list[str], k: int) -> list[str]:",
     "返回频率前 k 高的单词;频率相同按字典序。\n"
     "Constraints: 1 <= len(words) <= 500, 1 <= k <= 不同单词数,小写字母。",
     ["    assert top_k_frequent(['i','love','leetcode','i','love','coding'], 2) == ['i','love']",
      "    assert top_k_frequent(['the','day','is','sunny','the','the','the','sunny','is','is'], 4) == ['the','is','sunny','day']",
      "    assert top_k_frequent(['a'], 1) == ['a']",
      "    assert top_k_frequent(['a','b','c'], 2) == ['a','b']   # 频率相同按字典序"]),

    (4, 704, "search", "二分查找", "Easy", "二分查找模板", "binary-search",
     "def search(nums: list[int], target: int) -> int:",
     "在有序数组中查找 target,返回下标,没有则 -1。\n"
     "Constraints: 1 <= len(nums) <= 10^4,无重复。\n"
     "要求:手写二分,每次把 mid 打印出来看范围如何收缩,理解之后再闭卷。",
     ["    assert search([-1,0,3,5,9,12], 9) == 4",
      "    assert search([-1,0,3,5,9,12], 2) == -1",
      "    assert search([5], 5) == 0",
      "    assert search([5], -5) == -1",
      "    assert search([1,2], 2) == 1            # 右端点边界"]),

    (4, 35, "search_insert", "搜索插入位置", "Easy", "二分查找", "search-insert-position",
     "def search_insert(nums: list[int], target: int) -> int:",
     "有序数组无重复,返回 target 的下标;不存在则返回应插入的位置。\n"
     "Constraints: 1 <= len(nums) <= 10^4, nums 已排序。",
     ["    assert search_insert([1,3,5,6], 5) == 2",
      "    assert search_insert([1,3,5,6], 2) == 1",
      "    assert search_insert([1,3,5,6], 7) == 4   # 插入末尾",
      "    assert search_insert([1,3,5,6], 0) == 0   # 插入开头",
      "    assert search_insert([1], 0) == 0"]),

    (4, 34, "search_range", "查找元素的第一个和最后一个位置", "Medium", "二分找左右边界", "find-first-and-last-position-of-element-in-sorted-array",
     "def search_range(nums: list[int], target: int) -> list[int]:",
     "有序数组(可重复),返回 target 首次和末次下标;没有则 [-1,-1]。\n"
     "Constraints: 0 <= len(nums) <= 10^5。\n"
     "要求:O(log n),即分别用二分找左边界和右边界。",
     ["    assert search_range([5,7,7,8,8,10], 8) == [3, 4]",
      "    assert search_range([5,7,7,8,8,10], 6) == [-1, -1]",
      "    assert search_range([], 0) == [-1, -1]          # 空数组",
      "    assert search_range([1], 1) == [0, 0]",
      "    assert search_range([1,1,1], 1) == [0, 2]        # 全相同"]),

    (4, 162, "find_peak_element", "寻找峰值", "Medium", "二分变形", "find-peak-element",
     "def find_peak_element(nums: list[int]) -> int:",
     "返回任一峰值下标(nums[i] > nums[i-1] 且 nums[i] > nums[i+1],两端视为 -inf)。\n"
     "Constraints: 1 <= len(nums) <= 1000,相邻元素不相等。\n"
     "关键:二分时比较 nums[mid] 和 nums[mid+1],峰值一定在较大的一侧。",
     ["    assert find_peak_element([1,2,3,1]) in (2,)",
      "    assert find_peak_element([1,2,1,3,5,6,4]) in (1, 5)",
      "    assert find_peak_element([1]) == 0",
      "    assert find_peak_element([1,2]) == 1"]),

    (4, 33, "search_rotated", "搜索旋转排序数组", "Medium", "二分变形", "search-in-rotated-sorted-array",
     "def search_rotated(nums: list[int], target: int) -> int:",
     "升序数组在某处旋转过,查找 target 下标,没有则 -1。\n"
     "Constraints: 1 <= len(nums) <= 5000,无重复元素。\n"
     "关键:先判断 mid 落在哪一段有序区间。",
     ["    assert search_rotated([4,5,6,7,0,1,2], 0) == 4",
      "    assert search_rotated([4,5,6,7,0,1,2], 3) == -1",
      "    assert search_rotated([1], 0) == -1",
      "    assert search_rotated([1], 1) == 0",
      "    assert search_rotated([1,3], 3) == 1"]),

    # ================= W5 =================
    (5, 155, "min_stack", "最小栈", "Medium", "辅助栈", "min-stack",
     "class MinStack:\n    def __init__(self):\n        ...\n\n    def push(self, val: int) -> None:\n        ...\n\n    def pop(self) -> None:\n        ...\n\n    def top(self) -> int:\n        ...\n\n    def get_min(self) -> int:\n        ...",
     "设计栈,支持 O(1) 获取栈中最小值。\n"
     "Constraints: 最多 3*10^4 次操作。\n"
     "技巧:辅助栈同时记录「到当前为止的最小值」。",
     ["    s = MinStack()",
      "    s.push(-2); s.push(0); s.push(-3)",
      "    assert s.get_min() == -3",
      "    s.pop()",
      "    assert s.top() == 0",
      "    assert s.get_min() == -2"]),

    (5, 232, "my_queue", "用栈实现队列", "Easy", "双栈", "implement-queue-using-stacks",
     "class MyQueue:\n    def __init__(self):\n        ...\n\n    def push(self, x: int) -> None:\n        ...\n\n    def pop(self) -> int:\n        ...\n\n    def peek(self) -> int:\n        ...\n\n    def empty(self) -> bool:\n        ...",
     "只用两个栈实现队列。\n"
     "Constraints: 1 <= x <= 9,最多 100 次操作。\n"
     "关键:push 到 in 栈;pop/peek 时若 out 栈空,把 in 全部倒过去。",
     ["    q = MyQueue()",
      "    q.push(1); q.push(2)",
      "    assert q.peek() == 1",
      "    assert q.pop() == 1",
      "    assert q.empty() is False",
      "    q.pop(); assert q.empty() is True"]),

    (5, 150, "eval_rpn", "逆波兰表达式求值", "Medium", "栈(OD 模拟高频)", "evaluate-reverse-polish-notation",
     "def eval_rpn(tokens: list[str]) -> int:",
     "计算逆波兰表达式(+ - * /,整除向零截断)。\n"
     "Constraints: 1 <= len(tokens) <= 10^4,保证表达式合法。\n"
     "注意:Python 的 // 是向下取整,不是向零,负数除法要小心。",
     ["    assert eval_rpn(['2','1','+','3','*']) == 9",
      "    assert eval_rpn(['4','13','5','/','+']) == 6",
      "    assert eval_rpn(['10','6','9','3','+','-11','*','/','*','17','+','5','+']) == 22",
      "    assert eval_rpn(['-1','2','/']) == 0    # 向零截断,不是 floor"]),

    (5, 71, "simplify_path", "简化路径", "Medium", "栈", "simplify-path",
     "def simplify_path(path: str) -> str:",
     "Unix 风格路径简化(处理 . 和 .. 和多余斜杠)。\n"
     "Constraints: 1 <= len(path) <= 3000,以 '/' 开头。",
     ["    assert simplify_path('/home/') == '/home'",
      "    assert simplify_path('/../') == '/'",
      "    assert simplify_path('/home//foo/') == '/home/foo'",
      "    assert simplify_path('/a/./b/../../c/') == '/c'",
      "    assert simplify_path('/...') == '/...'       # 三个点不是 .."]),

    (5, 394, "decode_string", "字符串解码", "Medium", "栈", "decode-string",
     "def decode_string(s: str) -> str:",
     "解码 k[encoded] 形式(可能嵌套),如 3[a2[c]] -> accaccacc。\n"
     "Constraints: 1 <= len(s) <= 30,数字只表示重复次数。",
     ["    assert decode_string('3[a]2[bc]') == 'aaabcbc'",
      "    assert decode_string('3[a2[c]]') == 'accaccacc'",
      "    assert decode_string('2[abc]3[cd]ef') == 'abcabccdcdcdef'",
      "    assert decode_string('abc') == 'abc'        # 无编码"]),

    (5, 239, "max_sliding_window", "滑动窗口最大值", "Hard", "单调队列", "sliding-window-maximum",
     "def max_sliding_window(nums: list[int], k: int) -> list[int]:",
     "返回每个大小为 k 的滑动窗口的最大值。\n"
     "Constraints: 1 <= len(nums) <= 10^5, 1 <= k <= len(nums)。\n"
     "单调队列:队首永远是当前窗口最大值,队尾入队时把比新元素小的全弹出。",
     ["    assert max_sliding_window([1,3,-1,-3,5,3,6,7], 3) == [3,3,5,5,6,7]",
      "    assert max_sliding_window([1], 1) == [1]",
      "    assert max_sliding_window([1,-1], 1) == [1,-1]",
      "    assert max_sliding_window([7,2,4], 2) == [7,4]"]),

    (5, 739, "daily_temperatures", "每日温度", "Medium", "单调栈(模板)", "daily-temperatures",
     "def daily_temperatures(temperatures: list[int]) -> list[int]:",
     "对每个位置,返回后面第一个更暖温度的距离,没有则 0。\n"
     "Constraints: 1 <= len(temperatures) <= 10^5。\n"
     "这是单调栈模板题,务必默写。",
     ["    assert daily_temperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]",
      "    assert daily_temperatures([30,40,50,60]) == [1,1,1,0]",
      "    assert daily_temperatures([30,60,90]) == [1,1,0]",
      "    assert daily_temperatures([90,80,70]) == [0,0,0]   # 递减"]),

    (5, 496, "next_greater_element", "下一个更大元素 I", "Easy", "单调栈", "next-greater-element-i",
     "def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:",
     "nums1 是 nums2 子集,对每个 nums1[i] 返回 nums2 中它右边第一个更大值,没有则 -1。\n"
     "Constraints: 1 <= len(nums1) <= len(nums2) <= 1000,元素不重复。",
     ["    assert next_greater_element([4,1,2], [1,3,4,2]) == [-1,3,-1]",
      "    assert next_greater_element([2,4], [1,2,3,4]) == [3,-1]",
      "    assert next_greater_element([1], [1]) == [-1]",
      "    assert next_greater_element([3,1], [5,3,1]) == [-1,-1]"]),

    (5, 503, "next_greater_elements", "下一个更大元素 II", "Medium", "循环数组 + 单调栈", "next-greater-element-ii",
     "def next_greater_elements(nums: list[int]) -> list[int]:",
     "环形数组中,对每个元素返回下一个更大值,没有则 -1。\n"
     "Constraints: 1 <= len(nums) <= 10^4,可含重复。\n"
     "技巧:遍历 2n 长度,下标取 i % n。",
     ["    assert next_greater_elements([1,2,1]) == [2,-1,2]",
      "    assert next_greater_elements([1,2,3,4,3]) == [2,3,4,-1,4]",
      "    assert next_greater_elements([5]) == [-1]",
      "    assert next_greater_elements([3,3,3]) == [-1,-1,-1]"]),

    (5, 84, "largest_rectangle_area", "柱状图中最大的矩形", "Hard", "单调栈(尽力理解)", "largest-rectangle-in-histogram",
     "def largest_rectangle_area(heights: list[int]) -> int:",
     "返回柱状图中能拼出的最大矩形面积。\n"
     "Constraints: 1 <= len(heights) <= 10^5。\n"
     "技巧:单调递增栈,首尾各加一个 0 作哨兵,弹出时计算面积。",
     ["    assert largest_rectangle_area([2,1,5,6,2,3]) == 10",
      "    assert largest_rectangle_area([2,4]) == 4",
      "    assert largest_rectangle_area([1]) == 1",
      "    assert largest_rectangle_area([5,5,5]) == 15"]),

    # ================= W6 =================
    (6, 104, "max_depth", "二叉树的最大深度", "Easy", "DFS", "maximum-depth-of-binary-tree",
     "def max_depth(root):\n    \"\"\"root: TreeNode | None,见下方 ListNode/TreeNode 说明\"\"\"",
     "返回二叉树最大深度。\n"
     "Constraints: 0 <= 节点数 <= 10^4。\n"
     "Py3.15 无内置 TreeNode,本地测试时自己用类模拟,或者只在 LeetCode 上提交。",
     ["    # assert max_depth(None) == 0          # 空树",
      "    # LeetCode 上提交时使用其定义的 TreeNode，本地可自己造 SimpleNode 类测试"]),

    (6, 226, "invert_tree", "翻转二叉树", "Easy", "递归", "invert-binary-tree",
     "def invert_tree(root):",
     "翻转二叉树并返回根节点。\n"
     "Constraints: 0 <= 节点数 <= 100。\n"
     "同样,本地测试时自己定义 TreeNode 或用 None 做空树测试。",
     ["    # TODO: 在本地先自定义一个 Node 类(含 left/right),再来接这个断言",
    "    #    # assert invert_tree(None) is None      # 空树",
      "    # LeetCode 上提交时使用其定义的 TreeNode"]),

    (6, 102, "level_order", "二叉树的层序遍历", "Medium", "BFS 模板", "binary-tree-level-order-traversal",
     "def level_order(root) -> list[list[int]]:",
     "返回按层分组的节点值。\n"
     "Constraints: 0 <= 节点数 <= 2000。\n"
     "BFS 模板:collections.deque,popleft,记录当前层长度。",
     ["    # assert level_order(None) == []        # 空树",
      "    # 完整测试见 LeetCode"]),

    (6, 199, "right_side_view", "二叉树的右视图", "Medium", "BFS", "binary-tree-right-side-view",
     "def right_side_view(root) -> list[int]:",
     "返回从右侧能看到的节点值(每层最右)。\n"
     "Constraints: 0 <= 节点数 <= 100。",
     ["    # assert right_side_view(None) == []",
      "    # 完整测试见 LeetCode"]),

    (6, 200, "num_islands", "岛屿数量", "Medium", "DFS/BFS 网格(OD 高频)", "number-of-islands",
     "def num_islands(grid: list[list[str]]) -> int:",
     "grid 由 '1'(陆地)和 '0'(水)组成,返回岛屿数量(上下左右连通算一个岛)。\n"
     "Constraints: 1 <= m, n <= 300。\n"
     "关键:找到一个 '1' 后把它和所有连通的 '1' 都标记为 '0',计数+1。",
     ["    assert num_islands([['1','1','1','1','0'],['1','1','0','1','0'],['1','1','0','0','0'],['0','0','0','0','0']]) == 1",
      "    assert num_islands([['1','1','0','0','0'],['1','1','0','0','0'],['0','0','1','0','0'],['0','0','0','1','1']]) == 3",
      "    assert num_islands([['0']]) == 0               # 全水",
      "    assert num_islands([['1']]) == 1               # 单个陆地"]),

    (6, 695, "max_area_of_island", "岛屿的最大面积", "Medium", "网格 DFS", "max-area-of-island",
     "def max_area_of_island(grid: list[list[int]]) -> int:",
     "1 表示陆地,返回最大岛屿面积(格子数)。\n"
     "Constraints: 1 <= m, n <= 50。",
     ["    assert max_area_of_island([[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0]]) == 6",
      "    assert max_area_of_island([[0,0,0,0,0],[0,0,0,0,0]]) == 0",
      "    assert max_area_of_island([[1]]) == 1"]),

    (6, 994, "oranges_rotting", "腐烂的橘子", "Medium", "多源 BFS", "rotting-oranges",
     "def oranges_rotting(grid: list[list[int]]) -> int:",
     "0 空、1 新鲜、2 腐烂;每分钟腐烂橘子会让相邻新鲜橘子腐烂。返回全部腐烂所需分钟,不可能则 -1。\n"
     "Constraints: 1 <= m, n <= 10。\n"
     "关键:开始时把所有腐烂橘子入队(多源 BFS)。",
     ["    assert oranges_rotting([[2,1,1],[1,1,0],[0,1,1]]) == 4",
      "    assert oranges_rotting([[2,1,1],[0,1,1],[1,0,1]]) == -1",
      "    assert oranges_rotting([[0,2]]) == 0       # 没有新鲜橘子",
      "    assert oranges_rotting([[1]]) == -1        # 永远不会腐烂"]),

    (6, 46, "permute", "全排列", "Medium", "回溯模板", "permutations",
     "def permute(nums: list[int]) -> list[list[int]]:",
     "返回所有排列(不重复)。\n"
     "Constraints: 1 <= len(nums) <= 6,元素互不相同。\n"
     "回溯三要素:路径、选择列表、结束条件。",
     ["    import itertools",
      "    assert sorted(permute([1,2,3])) == sorted(map(list, itertools.permutations([1,2,3])))",
      "    assert sorted(permute([0,1])) == [[0,1],[1,0]]",
      "    assert permute([1]) == [[1]]"]),

    (6, 78, "subsets", "子集", "Medium", "回溯", "subsets",
     "def subsets(nums: list[int]) -> list[list[int]]:",
     "返回所有子集(幂集)。\n"
     "Constraints: 1 <= len(nums) <= 10,元素互不相同。",
     ["    res = [sorted(s) for s in subsets([1,2,3])]",
      "    assert sorted(res) == sorted([[], [1],[2],[3],[1,2],[1,3],[2,3],[1,2,3]])",
      "    assert [[], [0]] or subsets([0]) == [[],[0]]",
      "    assert subsets([1]) == [[],[1]]"]),

    (6, 22, "generate_parenthesis", "括号生成", "Medium", "回溯 + 剪枝", "generate-parentheses",
     "def generate_parenthesis(n: int) -> list[str]:",
     "生成 n 对括号的所有合法组合。\n"
     "Constraints: 1 <= n <= 8。\n"
     "剪枝:左括号剩余可加,右括号只有在已用右 < 已用左时才可加。",
     ["    assert sorted(generate_parenthesis(3)) == sorted(['((()))','(()())','(())()','()(())','()()()'])",
      "    assert generate_parenthesis(1) == ['()']",
      "    assert sorted(generate_parenthesis(2)) == sorted(['(())','()()'])"]),

    (6, 39, "combination_sum", "组合总和", "Medium", "回溯 + 可重复选", "combination-sum",
     "def combination_sum(candidates: list[int], target: int) -> list[list[int]]:",
     "从无重复正整数数组中选出和为 target 的组合(可重复选),不能有重复组合。\n"
     "Constraints: 1 <= len(candidates) <= 30, 1 <= target <= 40。",
     ["    assert sorted(map(sorted, combination_sum([2,3,6,7], 7))) == [[2,2,3],[7]]",
      "    assert sorted(map(sorted, combination_sum([2,3,5], 8))) == [[2,2,2,2],[2,3,3],[3,5]]",
      "    assert combination_sum([2], 1) == []        # 无解"]),

    (6, 79, "exist", "单词搜索", "Medium", "回溯 + 网格", "word-search",
     "def exist(board: list[list[str]], word: str) -> bool:",
     "在网格中搜索单词(相邻格上下左右,不可重复使用)。\n"
     "Constraints: 1 <= m, n <= 6, 1 <= len(word) <= 15。",
     ["    assert exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCCED') is True",
      "    assert exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'SEE') is True",
      "    assert exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCB') is False",
      "    assert exist([['A']], 'A') is True"]),

    # ================= W7 =================
    (7, 70, "climb_stairs", "爬楼梯", "Easy", "线性 DP 入门", "climbing-stairs",
     "def climb_stairs(n: int) -> int:",
     "每次爬 1 或 2 阶,求爬到 n 阶的方法数。\n"
     "Constraints: 1 <= n <= 45。\n"
     "状态定义 f(n) = f(n-1) + f(n-2),边界 f(1)=1, f(2)=2。",
     ["    assert climb_stairs(2) == 2",
      "    assert climb_stairs(3) == 3",
      "    assert climb_stairs(1) == 1",
      "    assert climb_stairs(45) == 1836311903"]),

    (7, 509, "fib", "斐波那契数", "Easy", "滚动数组", "fibonacci-number",
     "def fib(n: int) -> int:",
     "F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)。\n"
     "Constraints: 0 <= n <= 30。\n"
     "要求:用滚动数组做到 O(1) 空间,不要用递归(会超时)。",
     ["    assert fib(2) == 1",
      "    assert fib(3) == 2",
      "    assert fib(4) == 3",
      "    assert fib(0) == 0",
      "    assert fib(1) == 1"]),

    (7, 746, "min_cost_climbing_stairs", "使用最小花费爬楼梯", "Easy", "DP", "min-cost-climbing-stairs",
     "def min_cost_climbing_stairs(cost: list[int]) -> int:",
     "cost[i] 是爬过第 i 阶的花费,可从第 0 或 1 阶开始,求到楼顶最小花费。\n"
     "Constraints: 2 <= len(cost) <= 1000。",
     ["    assert min_cost_climbing_stairs([10,15,20]) == 15",
      "    assert min_cost_climbing_stairs([1,100,1,1,1,100,1,1,100,1]) == 6",
      "    assert min_cost_climbing_stairs([1,2]) == 1"]),

    (7, 198, "rob", "打家劫舍", "Medium", "线性 DP", "house-robber",
     "def rob(nums: list[int]) -> int:",
     "不能偷相邻两家,求最大金额。\n"
     "Constraints: 1 <= len(nums) <= 100, 0 <= nums[i] <= 400。\n"
     "状态:dp[i] = max(dp[i-1], dp[i-2] + nums[i])。",
     ["    assert rob([1,2,3,1]) == 4",
      "    assert rob([2,7,9,3,1]) == 12",
      "    assert rob([5]) == 5",
      "    assert rob([0]) == 0"]),

    (7, 213, "rob_ii", "打家劫舍 II", "Medium", "环形 DP", "house-robber-ii",
     "def rob_ii(nums: list[int]) -> int:",
     "环形排列的房子,首尾相邻,求最大金额。\n"
     "Constraints: 1 <= len(nums) <= 100。\n"
     "技巧:拆成两次直线问题 —— 抢 0..n-2 或抢 1..n-1,取 max。",
     ["    assert rob_ii([2,3,2]) == 3",
      "    assert rob_ii([1,2,3,1]) == 4",
      "    assert rob_ii([1]) == 1",
      "    assert rob_ii([1,2]) == 2"]),

    (7, 53, "max_sub_array", "最大子数组和", "Medium", "Kadane 算法", "maximum-subarray",
     "def max_sub_array(nums: list[int]) -> int:",
     "返回和最大的连续子数组的和。\n"
     "Constraints: 1 <= len(nums) <= 10^5,可全为负数。\n"
     "Kadane:cur = max(n, cur + n); best = max(best, cur)。",
     ["    assert max_sub_array([-2,1,-3,4,-1,2,1,-5,4]) == 6",
      "    assert max_sub_array([1]) == 1",
      "    assert max_sub_array([5,4,-1,7,8]) == 23",
      "    assert max_sub_array([-3,-1,-2]) == -1   # 全负数,答案是最小负数"]),

    (7, 152, "max_product", "乘积最大子数组", "Medium", "双状态 DP", "maximum-product-subarray",
     "def max_product(nums: list[int]) -> int:",
     "返回乘积最大的连续子数组的乘积。\n"
     "Constraints: 1 <= len(nums) <= 2*10^4, nums[i] != 0。\n"
     "关键:同时维护 max_prod 和 min_prod(负数会让最小值变最大)。",
     ["    assert max_product([2,3,-2,4]) == 6",
      "    assert max_product([-2,0,-1]) == 0",
      "    assert max_product([-2,3,-4]) == 24",
      "    assert max_product([-2]) == -2"]),

    (7, 322, "coin_change", "零钱兑换", "Medium", "完全背包", "coin-change",
     "def coin_change(coins: list[int], amount: int) -> int:",
     "用最少硬币数凑出 amount,不能凑出返回 -1。\n"
     "Constraints: 1 <= len(coins) <= 12, 0 <= amount <= 10^4。\n"
     "完全背包模板:dp[0]=0, dp[i]=min(dp[i], dp[i-c]+1)。",
     ["    assert coin_change([1,2,5], 11) == 3",
      "    assert coin_change([2], 3) == -1",
      "    assert coin_change([1], 0) == 0",
      "    assert coin_change([2,5], 5) == 1"]),

    (7, 279, "num_squares", "完全平方数", "Medium", "完全背包", "perfect-squares",
     "def num_squares(n: int) -> int:",
     "返回和为 n 的最少完全平方数个数。\n"
     "Constraints: 1 <= n <= 10^4。",
     ["    assert num_squares(12) == 3    # 4+4+4",
      "    assert num_squares(13) == 2    # 4+9",
      "    assert num_squares(1) == 1",
      "    assert num_squares(4) == 1"]),

    (7, 300, "length_of_lis", "最长递增子序列", "Medium", "序列 DP", "longest-increasing-subsequence",
     "def length_of_lis(nums: list[int]) -> int:",
     "返回最长严格递增子序列长度。\n"
     "Constraints: 1 <= len(nums) <= 2500。\n"
     "O(n^2) DP 先写对;会了再试 O(n log n) 的二分 + tails 数组。",
     ["    assert length_of_lis([10,9,2,5,3,7,101,18]) == 4",
      "    assert length_of_lis([0,1,0,3,2,3]) == 4",
      "    assert length_of_lis([7,7,7,7]) == 1    # 严格递增,相同不算",
      "    assert length_of_lis([1]) == 1"]),

    # ================= W8 =================
    (8, 1143, "longest_common_subsequence", "最长公共子序列", "Medium", "二维 DP", "longest-common-subsequence",
     "def longest_common_subsequence(text1: str, text2: str) -> int:",
     "返回两个字符串的最长公共子序列长度。\n"
     "Constraints: 1 <= len <= 1000。\n"
     "二维 DP:相等则 dp[i][j] = dp[i-1][j-1]+1,否则取 max(上, 左)。",
     ["    assert longest_common_subsequence('abcde', 'ace') == 3",
      "    assert longest_common_subsequence('abc', 'abc') == 3",
      "    assert longest_common_subsequence('abc', 'def') == 0",
      "    assert longest_common_subsequence('a', 'a') == 1"]),

    (8, 72, "min_distance", "编辑距离", "Medium", "二维 DP(高频难)", "edit-distance",
     "def min_distance(word1: str, word2: str) -> int:",
     "返回把 word1 变成 word2 的最少操作次数(插入/删除/替换各算 1)。\n"
     "Constraints: 0 <= len <= 500。\n"
     "经典题:相等取斜对角;不等取 min(插入, 删除, 替换) + 1。",
     ["    assert min_distance('horse', 'ros') == 3",
      "    assert min_distance('intention', 'execution') == 5",
      "    assert min_distance('', 'abc') == 3         # 空串",
      "    assert min_distance('abc', 'abc') == 0"]),

    (8, 416, "can_partition", "分割等和子集", "Medium", "01 背包", "partition-equal-subset-sum",
     "def can_partition(nums: list[int]) -> bool:",
     "判断数组能否分成两个和相等的子集。\n"
     "Constraints: 1 <= len(nums) <= 200, nums[i] > 0。\n"
     "关键:总和为奇数直接 False;否则转化为「能否用子集凑出 sum//2」的 01 背包。",
     ["    assert can_partition([1,5,11,5]) is True",
      "    assert can_partition([1,2,3,5]) is False",
      "    assert can_partition([1]) is False",
      "    assert can_partition([1,1]) is True"]),

    (8, 494, "find_target_sum_ways", "目标和", "Medium", "01 背包变形", "target-sum",
     "def find_target_sum_ways(nums: list[int], target: int) -> int:",
     "给每个数前加 + 或 -,使总和等于 target,返回方案数。\n"
     "Constraints: 1 <= len(nums) <= 20, 0 <= nums[i] <= 1000。\n"
     "转化:P - N = target 且 P + N = sum -> P = (sum + target) // 2,变成 01 背包计数。",
     ["    assert find_target_sum_ways([1,1,1,1,1], 3) == 5",
      "    assert find_target_sum_ways([1], 1) == 1",
      "    assert find_target_sum_ways([1], 2) == 0",
      "    assert find_target_sum_ways([0,0,0,0,0,0,0,0,1], 1) == 256"]),

    (8, 62, "unique_paths", "不同路径", "Medium", "网格 DP", "unique-paths",
     "def unique_paths(m: int, n: int) -> int:",
     "m×n 网格从左上到右下,只能向右/向下,返回路径数。\n"
     "Constraints: 1 <= m, n <= 100。",
     ["    assert unique_paths(3, 7) == 28",
      "    assert unique_paths(3, 2) == 3",
      "    assert unique_paths(1, 1) == 1",
      "    assert unique_paths(1, 5) == 1"]),

    (8, 64, "min_path_sum", "最小路径和", "Medium", "网格 DP", "minimum-path-sum",
     "def min_path_sum(grid: list[list[int]]) -> int:",
     "m×n 网格,只能向右/向下,返回从左上到右下路径最小和。\n"
     "Constraints: 1 <= m, n <= 200。",
     ["    assert min_path_sum([[1,3,1],[1,5,1],[4,2,1]]) == 7",
      "    assert min_path_sum([[1,2,3],[4,5,6]]) == 12",
      "    assert min_path_sum([[5]]) == 5"]),

    (8, 5, "longest_palindrome", "最长回文子串", "Medium", "DP / 中心扩展", "longest-palindromic-substring",
     "def longest_palindrome(s: str) -> str:",
     "返回最长回文子串。\n"
     "Constraints: 1 <= len(s) <= 1000。\n"
     "两种解法:区间 DP(dp[i][j]) 或中心扩展(O(n^2) 但常数小)。",
     ["    assert longest_palindrome('babad') in ('bab', 'aba')",
      "    assert longest_palindrome('cbbd') == 'bb'",
      "    assert longest_palindrome('a') == 'a'",
      "    assert longest_palindrome('ab') in ('a', 'b')"]),

    (8, 139, "word_break", "单词拆分", "Medium", "字符串 DP", "word-break",
     "def word_break(s: str, word_dict: list[str]) -> bool:",
     "判断 s 能否由 word_dict 中单词拼接而成(可重复用)。\n"
     "Constraints: 1 <= len(s) <= 300。\n"
     "dp[i] 表示 s[:i] 能否拆分;枚举所有切分点 j。",
     ["    assert word_break('leetcode', ['leet','code']) is True",
      "    assert word_break('applepenapple', ['apple','pen']) is True",
      "    assert word_break('catsandog', ['cats','dog','sand','and','cat']) is False",
      "    assert word_break('a', ['a']) is True"]),

    (8, 221, "maximal_square", "最大正方形", "Medium", "网格 DP", "maximal-square",
     "def maximal_square(matrix: list[list[str]]) -> int:",
     "返回只含 '1' 的最大正方形面积。\n"
     "Constraints: 1 <= m, n <= 300。\n"
     "转移:dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1。",
     ["    assert maximal_square([['1','0','1','0','0'],['1','0','1','1','1'],['1','1','1','1','1'],['1','0','0','1','0']]) == 4",
      "    assert maximal_square([['0','1'],['1','0']]) == 1",
      "    assert maximal_square([['0']]) == 0",
      "    assert maximal_square([['1']]) == 1"]),

    (8, 309, "max_profit", "最佳买卖股票时机含冷冻期", "Medium", "状态机 DP", "best-time-to-buy-and-sell-stock-with-cooldown",
     "def max_profit(prices: list[int]) -> int:",
     "可多次买卖股票,卖出后次日不能买(冷冻期),求最大利润。\n"
     "Constraints: 1 <= len(prices) <= 5000。\n"
     "状态机:持有 / 未持有 / 冷冻期,三个状态转移。",
     ["    assert max_profit([1,2,3,0,2]) == 3",
      "    assert max_profit([1]) == 0",
      "    assert max_profit([1,2]) == 1",
      "    assert max_profit([2,1,4]) == 3"]),
]


def _build_body(sig: str) -> str:
    """给函数签名补上 TODO 占位函数体,保证语法正确。

    输入可能是:
      "def f(a: int) -> int:"                                   单函数
      "class A:\\n    def __init__(...):\\n        ...\\n\\n    def ..."   类
    """
    lines = sig.split("\n")
    if lines[0].startswith("class "):
        out: list[str] = []
        for ln in lines:
            stripped = ln.strip()
            if stripped == "...":
                continue                     # 丢掉原签名里的占位
            out.append(ln)
            if stripped.startswith("def ") and stripped.endswith(":"):
                out.append("        ...  # TODO: 实现")
            elif stripped.startswith("class ") and stripped.endswith(":"):
                pass                         # 类头不需要占位,后面紧跟方法
        return "\n".join(out)

    # 单函数
    if lines[-1].endswith(":"):
        return "\n".join(lines) + "\n    # TODO: 实现\n    pass"
    return "\n".join(lines) + "\n    pass  # TODO: 实现"


def main() -> None:
    force = "--force" in sys.argv
    plan_path = BASE / "PLAN.md"
    created: list[str] = []
    skipped: list[str] = []

    for (week, num, slug_name, title, diff, topic, slug, sig, summary, asserts) in PROBLEMS:
        out_dir = BASE / "solutions" / ("w%02d" % week)
        out_dir.mkdir(parents=True, exist_ok=True)
        filename = "%04d_%s.py" % (num, slug_name)
        out_path = out_dir / filename

        if out_path.exists() and not force:
            skipped.append("%s/%s" % (out_dir.name, filename))
            continue

        body = _build_body(sig)
        indent = "    "
        assert_block = "\n".join(asserts) if asserts else "    pass  # TODO: 写边界用例"
        content = TEMPLATE.format(
            num=num, title=title, difficulty=diff, topic=topic, slug=slug,
            summary="\n\n".join(indent_line.strip() for indent_line in summary.split("\n")),
            signature=body, asserts=assert_block,
        )
        out_path.write_text(content, encoding="utf-8")
        created.append("%s/%s" % (out_dir.name, filename))

    print("已生成 %d 个文件,跳过 %d 个已存在的文件。" % (len(created), len(skipped)))
    for f in created:
        print("  + " + f)
    if skipped:
        print("\n跳过(已存在,可用 --force 覆盖):")
        for f in skipped:
            print("  - " + f)

    print("\n下一步:从 solutions/w01/ 开始,每天 2 小时,按 PLAN.md 顺序刷。")


if __name__ == "__main__":
    main()
