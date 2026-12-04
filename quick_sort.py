def quick_sort(arr, srt, end):
    if srt < end:
        mid = (srt + end) // 2
        piv = arr[mid]
        indx = partition(arr, srt, end, piv)
        print("parted")
        quick_sort(arr, srt, indx - 1)
        quick_sort(arr, indx, end)

def partition(arr, lft, rgt, piv):
    while lft <= rgt:
        while arr[lft] < piv:
            lft += 1
        while arr[rgt] > piv:
            rgt -= 1
        if lft <= rgt:
            arr[lft], arr[rgt] = arr[rgt], arr[lft]
            print(arr)
            lft += 1
            rgt -= 1
    return lft

arr = [10, 7, 8, 9, 1, 5]
n = len(arr)
quick_sort(arr, 0, n - 1)
