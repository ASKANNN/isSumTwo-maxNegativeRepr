# 1.Function isSumTwo
def isSumTwo(numbers, s):
    nums = set()

    for x in numbers:
        target = s - x

        if target in nums:
            return True

        nums.add(x)

    return False


# 2.Function maxNegativeRepr
def maxNegativeRepr(numbers):
    nums = set(numbers)
    res = -1

    for x in nums:
        if x > 0 and -x in nums:
            res = max(res, x)

    return res
