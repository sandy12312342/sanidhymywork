#include <stdio.h>
int main()
{
    printf("enter the number of elements in the array \n");
    int n;
    scanf("%d",&n);
    int arr[n];
    for (int i=0;i<n;i++)
    {
        printf("enter a number for the array \n");
        scanf("%d",&arr[i]);
    }
    for (int i=0;i<n;i++)
    {
        printf("%d ",arr[i]);
    }
    int num;
    printf("enter the num to be searched \n");
    scanf("%d",&num);

    int low=0;
    int high=n-1;
    int found=0;
    while (low<=high)
    {
        
      int mid=(int)(low+high)/2;
      if (arr[mid]==num)
         {
            printf("number found at \n %d",mid);
            found=1;
            break;
         }
      else if (num<arr[mid])
         {
            high =mid-1;
         }
      else
      {
         low=mid+1;
      }
    }
    if (found==0)
{
   printf("num not found");
}    return 0;
}