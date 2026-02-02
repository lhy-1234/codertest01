def bubble_sort(arr):
    """
    冒泡排序算法实现
    
    Args:
        arr: 待排序的列表
    
    Returns:
        排序后的列表
    """
    n = len(arr)
    
    # 遍历所有数组元素
    for i in range(n):
        # 最后i个元素已经排好序了
        for j in range(0, n-i-1):
            # 如果当前元素比下一个元素大，则交换它们
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    
    return arr


def bubble_sort_optimized(arr):
    """
    优化版冒泡排序算法实现（提前结束优化）
    
    Args:
        arr: 待排序的列表
    
    Returns:
        排序后的列表
    """
    n = len(arr)
    
    for i in range(n):
        # 标记是否发生了交换
        swapped = False
        
        # 最后i个元素已经排好序了
        for j in range(0, n-i-1):
            # 如果当前元素比下一个元素大，则交换它们
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        
        # 如果没有发生任何交换，说明数组已经是有序的
        if not swapped:
            break
    
    return arr


# 测试代码
if __name__ == "__main__":
    # 测试数据
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print("原始数组:", test_array)
    
    # 使用普通冒泡排序
    sorted_array = bubble_sort(test_array.copy())
    print("冒泡排序结果:", sorted_array)
    
    # 使用优化版冒泡排序
    sorted_array_opt = bubble_sort_optimized(test_array.copy())
    print("优化版冒泡排序结果:", sorted_array_opt)
    
    # 测试已排序数组
    sorted_test = [1, 2, 3, 4, 5]
    print("\n已排序数组测试:", sorted_test)
    result = bubble_sort_optimized(sorted_test.copy())
    print("优化版冒泡排序结果:", result)
    
    # 测试逆序数组
    reverse_test = [5, 4, 3, 2, 1]
    print("\n逆序数组测试:", reverse_test)
    result = bubble_sort_optimized(reverse_test.copy())
    print("优化版冒泡排序结果:", result)