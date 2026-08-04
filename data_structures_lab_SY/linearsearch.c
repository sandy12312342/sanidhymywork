#include <stdio.h>
#include <math.h>
void sortArray(int arr[], int n) {
    for (int i = 0; i < n - 1; i++)
        for (int j = 0; j < n - i - 1; j++)
            if (arr[j] > arr[j + 1]) {
                int tmp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = tmp;
            }
}
int binarySearch(int arr[], int n, int key, int *comparisons) {
    int low = 0, high = n - 1;
    *comparisons = 0;

    while (low <= high) {
        int mid = low + (high - low) / 2; 
        (*comparisons)++;

        if (arr[mid] == key)
            return mid;
        else if (arr[mid] < key)
            low = mid + 1;
        else
            high = mid - 1;
    }
    return -1;
}
int main() {
    int n, key, comparisons, result;
    printf("Enter number of products ");
    scanf("%d", &n);
    if (n <= 0) {
        printf("Invalid input\n");
        return 1;
    }
    int productIDs[n];
    printf("Enter %d product IDs:\n", n);
    for (int i = 0; i < n; i++) {
        printf("  Product[%d]: ", i + 1);
        scanf("%d", &productIDs[i]);
    }
    sortArray(productIDs, n);
    printf("\n--- Sorted Inventory ---\n");
    printf("Index | Product ID\n");
    for (int i = 0; i < n; i++)
        printf("  %3d  |   %d\n", i + 1, productIDs[i]);

    printf("\nEnter product ID to search: ");
    scanf("%d", &key);
    result = binarySearch(productIDs, n, key, &comparisons);
    printf("\n--- Search Result ---\n");
    if (result != -1)
        printf("Product ID %d FOUND at position %d (index %d).\n",
               key, result + 1, result);
    else
        printf("Product ID %d NOT FOUND in inventory.\n", key);

    printf("Total comparisons made : %d\n", comparisons);
    if (result != -1) {
        if (comparisons == 1)
            printf("\nBest case achieved — key was the first mid-point probed.\n");
        else if (comparisons == n)
            printf("\nWorst case achieved — maximum probes used.\n");
        else
            printf("\nNeither best nor worst case — terminated at probe %d of max %d.\n",
                   comparisons, n);
    } else {
        printf("\nElement absent — exhausted all %d probes. Worst case achieved.\n",
               comparisons);
    }

    return 0;
}