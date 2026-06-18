#include <stdio.h>
#include <stdlib.h>
#include <time.h>


int main()
{
    int random, guess;
    int num_of_guss = 0;
    srand(time(NULL)); //"seed" the pseudo-random number generator used by the rand()
    printf("Welcome to the world of guessing numbers:");
    random = rand() % 100 + 1;// generating between 0 to 100
    //random = 6625168 % 100 + 1;
    //printf("number is generated = %d", random);

    do
    {
        printf("\nPlease enter your guess between (1 to 100):");
        scanf("%d", &guess);
        num_of_guss++;

        if (guess < random)
        {
            printf("\nguess a larger numnber");
        }
        else if (guess > random)
        {
            printf("\nguss a smaller number\n");
        }
        else
        {
            printf("\nCongradulation !!You have successfully guess the number in %d attempts\n", num_of_guss);
        }

    } while (guess != random);
    printf("\n Bye Bye, Thanks for playing.");
}