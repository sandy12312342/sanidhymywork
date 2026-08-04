#include <stdio.h>
#include <stdlib.h>
 
void merge(int nums[], int left, int mid, int right)
{
    int n1 = mid - left + 1;
    int n2 = right - mid;
 
    int *L = malloc(n1 * sizeof(int));
    int *R = malloc(n2 * sizeof(int));
 
    for (int i = 0; i < n1; i++) L[i] = nums[left + i];
    for (int j = 0; j < n2; j++) R[j] = nums[mid + 1 + j];
 
    int i = 0, j = 0, k = left;
 
    while (i < n1 && j < n2)
        nums[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];
 
    while (i < n1) nums[k++] = L[i++];
    while (j < n2) nums[k++] = R[j++];
 
    free(L);
    free(R);
}
 
void mergeSort(int nums[], int left, int right)
{
    if (left < right)
    {
        int mid = left + (right - left) / 2;
        mergeSort(nums, left, mid);
        mergeSort(nums, mid + 1, right);
        merge(nums, left, mid, right);
    }
}
 
int* sortArray(int* nums, int numsSize, int* returnSize)
{
    mergeSort(nums, 0, numsSize - 1);
    *returnSize = numsSize;
    return nums;
}
 
int main()
{
    int n, i;
    printf("Enter number of elements: ");
    scanf("%d", &n);
 
    int nums[n];
    printf("Enter %d integers:\n", n);
    for (i = 0; i < n; i++)
        scanf("%d", &nums[i]);
 
    int returnSize;
    int *result = sortArray(nums, n, &returnSize);
 
    printf("Sorted Array: ");
    for (i = 0; i < returnSize; i++)
        printf("%d ", result[i]);
    printf("\n");
 
    return 0;
}
