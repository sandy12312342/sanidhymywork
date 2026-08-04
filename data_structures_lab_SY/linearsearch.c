#include <stdio.h>
int linearSearch(int arr[], int n, int key, int *comparisons) {
    *comparisons = 0;
    for (int i = 0; i < n; i++) {
        (*comparisons)++;
        if (arr[i] == key)
            return i; 
    }
    return -1; 
}

int main() {
    int n, key, comparisons, result;

    // Input: number of students
    printf("Enter number of students ");
    scanf("%d", &n);

    if (n <= 0) {
        printf("Invalid input. Enter between 1 and %d.\n");
        return 1;
    }

    int rollNumbers[n];

    // Input: roll numbers (unsorted)
    printf("Enter %d roll numbers (unsorted):\n", n);
    for (int i = 0; i < n; i++) {
        printf("  Roll[%d]: ", i + 1);
        scanf("%d", &rollNumbers[i]);
    }

    // Display stored array
    printf("\n--- Class Roll List ---\n");
    printf("Index | Roll Number\n");
    printf("------+------------\n");
    for (int i = 0; i < n; i++)
        printf("  %3d  |    %d\n", i + 1, rollNumbers[i]);

    // Input: search key
    printf("\nEnter roll number to search: ");
    scanf("%d", &key);

    // Search
    result = linearSearch(rollNumbers, n, key, &comparisons);

    // Output
    printf("\n--- Search Result ---\n");
    if (result != -1)
        printf("Roll number %d FOUND at position %d (index %d).\n",
               key, result + 1, result);
    else
        printf("Roll number %d NOT FOUND in the list.\n", key);

    printf("Total comparisons made: %d\n", comparisons);

    // Time complexity analysis
    printf("\n--- Time Complexity Analysis ---\n");
    printf("Array size (n)       : %d\n", n);
    printf("Comparisons made     : %d\n", comparisons);
    printf("Best Case  O(1)      : Target is at index 0 (1 comparison)\n");
    printf("Worst Case O(n)      : Target at last index or absent (%d comparisons)\n", n);
    printf("Average Case O(n/2)  : ~%d comparisons on average\n", n / 2);

    if (result != -1) {
        printf("\nThis search terminated at position %d out of %d.\n",
               result + 1, n);
        if (result == 0)
            printf("Best case achieved.\n");
        else if (result == n - 1)
            printf("Worst case achieved (last position).\n");
        else
            printf("Neither best nor worst case.\n");
    } else {
        printf("\nElement absent — full traversal done. Worst case achieved.\n");
    }

    return 0;
}