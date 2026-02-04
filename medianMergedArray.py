def medianOfMergedArray(nums1, nums2):
    mergedList = sorted(nums1 + nums2)
    mid = len(mergedList) // 2
    res = (mergedList[mid] + mergedList[~mid]) / 2
    return res

if __name__ == '__main__':
    print(medianOfMergedArray(nums1=[1,3], nums2=[2,4]))