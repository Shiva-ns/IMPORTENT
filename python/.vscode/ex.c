#include <stdio.h>
int main()
{
    for (int i = 0; i < 100; i++)
    {
        if (i % 3 == 0 && i % 5 == 0)
        {
            printf("lov =  %d\n", i);
        }
        else if (i % 3 == 0)
        {
            printf("rok  = %d\n", i);
        }
        else if(i % 5 == 0)
            printf("shiv = %d\n", i);
    }
}