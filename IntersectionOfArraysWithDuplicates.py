from TimeSpaceComplexityDecorator import complexity_analyzer
from collections import Counter

@complexity_analyzer
def intersection_with_duplicates_counter(nums1, nums2):
    """
    Using Counter - includes duplicates
    Time Complexity: O(n + m)
    Space Complexity: O(min(n, m))
    """
    count1 = Counter(nums1)
    count2 = Counter(nums2)
    intersection = []
    for num in count1:
        if num in count2:
            # Add the number min(count1[num], count2[num]) times
            intersection.extend([num] * min(count1[num], count2[num]))
    return intersection

@complexity_analyzer
def intersection_with_duplicates_brute_force(nums1, nums2):
    """
    Brute force with duplicates - checks each occurrence
    Time Complexity: O(n * m)
    Space Complexity: O(m)
    """
    intersection = []
    nums2_copy = list(nums2)
    for num in nums1:
        if num in nums2_copy:
            intersection.append(num)
            nums2_copy.remove(num)
    return intersection

@complexity_analyzer
def intersection_with_duplicates_two_pointer(nums1, nums2):
    """
    Two-pointer approach after sorting
    Time Complexity: O(n log n + m log m)
    Space Complexity: O(1) excluding output
    """
    nums1.sort()
    nums2.sort()
    intersection = []
    i, j = 0, 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] == nums2[j]:
            intersection.append(nums1[i])
            i += 1
            j += 1
        elif nums1[i] < nums2[j]:
            i += 1
        else:
            j += 1
    return intersection

@complexity_analyzer
def intersection_with_duplicates_optimised(nums1, nums2):
    """
    Optimised using sorting and binary search
    Time Complexity: O(n log n + m log n)
    Space Complexity: O(1) excluding output
    """
    d = {}
    for n in nums1:
        if n not in d:
            d[n] = 1
        else:
            d[n]+=1
    result = []
    for n in nums2:
        if n not in d:
            continue
        if d[n]>0:
            d[n]-=1
            result += [n]
    return result

if __name__ == '__main__':
    nums1 = [1, 2, 2, 1]
    nums2 = [2, 2]
    
    print("\n--- Test Case 1 ---")
    print("nums1 = [1, 2, 2, 1]")
    print("nums2 = [2, 2]")
    
    print("\n1. Counter Method:")
    result1 = intersection_with_duplicates_counter(nums1[:], nums2[:])
    print("Result:", result1)
    
    print("\n2. Brute Force Method:")
    result2 = intersection_with_duplicates_brute_force(nums1[:], nums2[:])
    print("Result:", result2)
    
    print("\n3. Two-Pointer Method:")
    result3 = intersection_with_duplicates_two_pointer(nums1[:], nums2[:])
    print("Result:", result3)
    
    # Test Case 2
    print("\n" + "="*70)
    print("\n--- Test Case 2 ---")
    nums1 = [4, 9, 5]
    nums2 = [9, 4, 9, 8, 4]
    
    # print("nums1 = [4, 9, 5]")
    # print("nums2 = [9, 4, 9, 8, 4]")
    
    # print("\n1. Counter Method:")
    # result1 = intersection_with_duplicates_counter(nums1[:], nums2[:])
    # print("Result:", result1)
    
    # print("\n2. Brute Force Method:")
    # result2 = intersection_with_duplicates_brute_force(nums1[:], nums2[:])
    # print("Result:", result2)
    
    # print("\n3. Two-Pointer Method:")
    # result3 = intersection_with_duplicates_two_pointer(nums1[:], nums2[:])
    # print("Result:", result3)

    print("\n4. Optimised Method:")
    result4 = intersection_with_duplicates_optimised(nums1[:], nums2[:])
    print("Result:", result4)