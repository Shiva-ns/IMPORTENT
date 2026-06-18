#include <stdio.h>

#if 0
// Sort first half in ascending order and second half in descending
int main()
{
    int s = 7;
    int arr[7] = {3, 2,1, 5, 9, 8, 10};
    printf("Before the sorinng:\n");
    for (int i = 0; i < s; i++)
    {
        printf("%d ", arr[i]);
    }

    for (int i = 0; i < s; i++)
    {
        for (int j = i + 1; j < s; j++)
        {
            int temp = 0;
            if (((i < s / 2) && (j < s / 2)) && arr[i] > arr[j])
            {
                temp = arr[i];
                arr[i] = arr[j];
                arr[j] = temp;
            }
            else if (i >= s / 2 && arr[i] < arr[j])
            {
                temp = arr[i];
                arr[i] = arr[j];
                arr[j] = temp;
            }
        }
    }
    printf("\nAfter the sorinng:\n");
    for (int i = 0; i < s; i++)
    {
        printf("%d ", arr[i]);
    }
}

#endif

#if 0
// Find Largest and Smallest Element in an Array.
int main()
{
    int size;
    printf("Enter the size of arr: ");
    scanf("%d", &size);
    int arr[size];
    printf("Enter the arr elements: ");
    for (int i = 0; i < size; i++)
    {
        scanf("%d", &arr[i]);
    }
    int lar = arr[0];
    int smallest = arr[0];
    int second_lar = arr[0];
    int second_smallest = arr[0];

    for (int i = 0; i < size; i++)
    {
        if (lar < arr[i])
        {
            lar = arr[i];
        }
        if (smallest > arr[i])
        {
            smallest = arr[i];
        }
    }
    for (int i = 0; i < size; i++)
    {
        if (arr[i] > second_lar && arr[i] < lar)
        // arr[i] > second_lar && arr[i] < lar
        {
            second_lar = arr[i];
        }
        if (arr[i] < second_smallest && arr[i] > smallest)
        // arr[i] < second_smallest && arr[i] > smallest
        {
            second_smallest = arr[i];
        }
    }
    printf("The Largest Elemens is = %d\nThe Smallest Element is = %d\nThe Second_Largest Elements is = %d\nThe Second_Smallest Element is = %d\n", lar, smallest, second_lar, second_smallest);
}

#endif

#if 1
// Find Second Smallest and largest Element in an Array
#include <stdio.h>
#include <limits.h>

int main()
{
    int size;
    printf("Enter the size of arr: ");
    scanf("%d", &size);

    int arr[size];

    printf("Enter the arr elements: ");
    for (int i = 0; i < size; i++)
        scanf("%d", &arr[i]);

    int lar = INT_MIN;
    int smallest = INT_MAX;
    int second_lar = INT_MIN;
    int second_smallest = INT_MAX;

    for (int i = 0; i < size; i++)
    {
        if (arr[i] > lar)
            lar = arr[i];

        if (arr[i] < smallest)
            smallest = arr[i];
    }

    for (int i = 0; i < size; i++)
    {
        if (arr[i] > second_lar && arr[i] < lar)
            second_lar = arr[i];

        if (arr[i] < second_smallest && arr[i] > smallest)
            second_smallest = arr[i];
    }

    printf("Largest = %d\n", lar);
    printf("Smallest = %d\n", smallest);
    printf("Second Largest = %d\n", second_lar);
    printf("Second Smallest = %d\n", second_smallest);
}

#endif

#if 0
//Calculate the sum of elements in an array

#endif

#if 0
//Sort the elements of an array

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif
