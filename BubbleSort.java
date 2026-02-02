public class BubbleSort {
    
    /**
     * 冒泡排序算法实现
     * 
     * @param arr 待排序的数组
     */
    public static void bubbleSort(int[] arr) {
        int n = arr.length;
        
        // 遍历所有数组元素
        for (int i = 0; i < n; i++) {
            // 最后i个元素已经排好序了
            for (int j = 0; j < n - i - 1; j++) {
                // 如果当前元素比下一个元素大，则交换它们
                if (arr[j] > arr[j + 1]) {
                    // 交换 arr[j] 和 arr[j+1]
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                }
            }
        }
    }
    
    /**
     * 优化版冒泡排序算法实现（提前结束优化）
     * 
     * @param arr 待排序的数组
     */
    public static void bubbleSortOptimized(int[] arr) {
        int n = arr.length;
        
        for (int i = 0; i < n; i++) {
            // 标记是否发生了交换
            boolean swapped = false;
            
            // 最后i个元素已经排好序了
            for (int j = 0; j < n - i - 1; j++) {
                // 如果当前元素比下一个元素大，则交换它们
                if (arr[j] > arr[j + 1]) {
                    // 交换 arr[j] 和 arr[j+1]
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                    swapped = true;
                }
            }
            
            // 如果没有发生任何交换，说明数组已经是有序的
            if (!swapped) {
                break;
            }
        }
    }
    
    /**
     * 打印数组元素
     * 
     * @param arr 要打印的数组
     */
    public static void printArray(int[] arr) {
        for (int i = 0; i < arr.length; i++) {
            System.out.print(arr[i]);
            if (i < arr.length - 1) {
                System.out.print(", ");
            }
        }
        System.out.println();
    }
    
    /**
     * 主方法，用于测试冒泡排序算法
     */
    public static void main(String[] args) {
        // 测试数据
        int[] testArray = {64, 34, 25, 12, 22, 11, 90};
        System.out.println("原始数组:");
        printArray(testArray);
        
        // 使用普通冒泡排序
        int[] arrayCopy1 = testArray.clone();
        bubbleSort(arrayCopy1);
        System.out.println("\n冒泡排序结果:");
        printArray(arrayCopy1);
        
        // 使用优化版冒泡排序
        int[] arrayCopy2 = testArray.clone();
        bubbleSortOptimized(arrayCopy2);
        System.out.println("\n优化版冒泡排序结果:");
        printArray(arrayCopy2);
        
        // 测试已排序数组
        int[] sortedTest = {1, 2, 3, 4, 5};
        System.out.println("\n已排序数组测试:");
        printArray(sortedTest);
        bubbleSortOptimized(sortedTest);
        System.out.println("优化版冒泡排序结果:");
        printArray(sortedTest);
        
        // 测试逆序数组
        int[] reverseTest = {5, 4, 3, 2, 1};
        System.out.println("\n逆序数组测试:");
        printArray(reverseTest);
        bubbleSortOptimized(reverseTest);
        System.out.println("优化版冒泡排序结果:");
        printArray(reverseTest);
    }
}