//this is quick sort
// #include <stdio.h>
// #include <time.h>
 
// long comparisons = 0;
 
// int partition(int arr[], int low, int high)
// {
//     int pivot = arr[high];
//     int i = low - 1, temp;
 
//     for (int j = low; j < high; j++)
//     {
//         comparisons++;
//         if (arr[j] < pivot)
//         {
//             i++;
//             temp = arr[i];
//             arr[i] = arr[j];
//             arr[j] = temp;
//         }
//     }
 
//     temp = arr[i + 1];
//     arr[i + 1] = arr[high];
//     arr[high] = temp;
 
//     return i + 1;
// }
 
// void quickSort(int arr[], int low, int high)
// {
//     if (low < high)
//     {
//         int pi = partition(arr, low, high);
//         quickSort(arr, low, pi - 1);
//         quickSort(arr, pi + 1, high);
//     }
// }
 
// int main()
// {
//     int n, i;
 
//     printf("Enter number of elements: ");
//     scanf("%d", &n);
 
//     int arr[n];
//     printf("Enter %d elements:\n", n);
//     for (i = 0; i < n; i++)
//         scanf("%d", &arr[i]);
 
//     clock_t start = clock();
//     quickSort(arr, 0, n - 1);
//     clock_t end = clock();
//     double timeTaken = ((double)(end - start)) / CLOCKS_PER_SEC;
 
//     printf("\nSorted Array: ");
//     for (i = 0; i < n; i++)
//         printf("%d ", arr[i]);
 
//     printf("\nTotal Comparisons: %ld", comparisons);
//     printf("\nExecution Time: %f seconds\n", timeTaken);
 
//     return 0;
// }

//this is merge sort
#include <stdio.h>
#include <time.h>
#include <stdlib.h>
 
long comparisons = 0;
 
void merge(int arr[], int left, int mid, int right)
{
    int n1 = mid - left + 1;
    int n2 = right - mid;
 
    int *L = (int *)malloc(n1 * sizeof(int));
    int *R = (int *)malloc(n2 * sizeof(int));
 
    for (int i = 0; i < n1; i++) L[i] = arr[left + i];
    for (int j = 0; j < n2; j++) R[j] = arr[mid + 1 + j];
 
    int i = 0, j = 0, k = left;
 
    while (i < n1 && j < n2)
    {
        comparisons++;
        if (L[i] <= R[j])
            arr[k++] = L[i++];
        else
            arr[k++] = R[j++];
    }
 
    while (i < n1) arr[k++] = L[i++];
    while (j < n2) arr[k++] = R[j++];
 
    free(L);
    free(R);
}
 
void mergeSort(int arr[], int left, int right)
{
    if (left < right)
    {
        int mid = left + (right - left) / 2;
        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
}
 
int main()
{
    int n, i;
 
    printf("Enter number of elements: ");
    scanf("%d", &n);
 
    int arr[n];
    printf("Enter %d elements:\n", n);
    for (i = 0; i < n; i++)
        scanf("%d", &arr[i]);
 
    clock_t start = clock();
    mergeSort(arr, 0, n - 1);
    clock_t end = clock();
    double timeTaken = ((double)(end - start)) / CLOCKS_PER_SEC;
 
    printf("\nSorted Array: ");
    for (i = 0; i < n; i++)
        printf("%d ", arr[i]);
 
    printf("\nTotal Comparisons: %ld", comparisons);
    printf("\nExecution Time: %f seconds\n", timeTaken);
 
    return 0;
}
