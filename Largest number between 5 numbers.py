nums = []

for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    nums.append(num)

largest = nums[0]

for num in nums:
    if num > largest:
        largest = num

print(largest, "is the largest number")