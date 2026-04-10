# 1-m
nums = [4, 1, 7, 3, 2]
print(nums)

result = sorted(nums)
print(result)


# 2-m
nums = [10, 5, 8, 1]
print(nums)

result = sorted(nums, reverse=True)
print(result)


# 3-m
words = ["banana", "apple", "cherry"]
print(words)

result = sorted(words)
print(result)


# 4-m
text = "backend"
print(text)

result = "".join(sorted(text))
print(result)


# 5-m
t = (5, 2, 9, 1)
print(t)

result = sorted(t)
print(result)


# 6-m
words = ["python", "js", "java", "c"]
print(words)

result = sorted(words, key=len)
print(result)


# 7-m
nums = [-5, 3, -1, 2]
print(nums)

result = sorted(nums, key=abs)
print(result)


# 8-m
words = ["apple", "banana", "kiwi"]
print(words)

result = sorted(words, key=lambda x: x[-1])
print(result)



# 9-m
words = ["dog", "cat", "apple"]
print(words)

result = sorted(words, key=lambda x: x[0])
print(result)


# 10-m
words = ["Apple", "banana", "Cherry"]
print(words)

result = sorted(words, key=str.lower)
print(result)

