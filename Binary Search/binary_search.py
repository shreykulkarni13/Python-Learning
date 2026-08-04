nums = [2, 4, 6, 8, 10, 12]
target = 5

def binarySearch(nums, target):
    l = 0
    h = len(nums) - 1

    while (l<=h):
        mid = (l+h)//2
        if (nums[mid] == target):
            return mid 
        elif (nums[mid] > target):
            h = mid - 1
        else:
            l = mid + 1

    return "target is not in array"

print(binarySearch(nums, target))