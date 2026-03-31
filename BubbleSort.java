public class BubbleSort {

    /**
     * 冒泡排序方法
     * @param arr 待排序的整型数组
     */
    public static void bubbleSort(int[] arr) {
        if (arr == null || arr.length <= 1) {
            return;
        }

        int n = arr.length;
        // 外层循环控制排序轮数
        for (int i = 0; i < n - 1; i++) {
            // 标记本轮是否发生交换，用于优化
            boolean swapped = false;
            
            // 内层循环进行相邻元素比较和交换
            // 每轮结束后，最大的元素会"冒泡"到末尾，所以范围是 n - 1 - i
            for (int j = 0; j < n - 1 - i; j++) {
                if (arr[j] > arr[j + 1]) {
                    // 交换元素
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                    swapped = true;
                }
            }
            
            // 如果本轮没有发生任何交换，说明数组已经有序，提前结束
            if (!swapped) {
                break;
            }
        }
    }

    /**
     * 打印数组方法
     */
    public static void printArray(int[] arr) {
        for (int num : arr) {
            System.out.print(num + " ");
        }
        System.out.println();
    }

    public static void main(String[] args) {
        // 测试用例
        int[] arr = {64, 34, 25, 12, 22, 11, 90};
        
        System.out.println("排序前的数组:");
        printArray(arr);
        
        bubbleSort(arr);
        
        System.out.println("排序后的数组:");
        printArray(arr);
        
        // 额外测试：已经有序的数组
        int[] sortedArr = {1, 2, 3, 4, 5};
        System.out.println("\n已经有序的数组:");
        printArray(sortedArr);
        bubbleSort(sortedArr);
        printArray(sortedArr);
        
        // 额外测试：逆序数组
        int[] reverseArr = {5, 4, 3, 2, 1};
        System.out.println("\n逆序数组:");
        printArray(reverseArr);
        bubbleSort(reverseArr);
        printArray(reverseArr);
    }
}
