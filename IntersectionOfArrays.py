from TimeSpaceComplexityDecorator import complexity_analyzer

@complexity_analyzer
def intersection_of_arrays(nums1, nums2):
    set1 = set(nums1)
    set2 = set(nums2)
    intersection = set1.intersection(set2)
    return list(intersection)

@complexity_analyzer
def intersection_of_arrays_brute_force(nums1, nums2):
    intersection = []
    for num in nums1:
        if num in nums2 and num not in intersection:
            intersection.append(num)
    return intersection

@complexity_analyzer
def intersection_of_arrays_optimised(nums1, nums2):
    return list(set(nums1) & set(nums2))

if __name__ == '__main__':
    nums1 = [1,2,2,1]
    nums2 = [2,2]
    print(intersection_of_arrays(nums1, nums2))