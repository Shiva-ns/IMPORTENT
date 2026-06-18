#if 0
//break real time example
#include <stdio.h>
#include <string.h>
int main()
{
    char password[20];
    printf("Enter the password:");
    scanf("%s", password);
    for (int i = 1; i <= 5; i++)
    {
        if (strcmp(password, "Boss123") == 0)
        {
            printf("Accepted\n");
            break;
        }
        printf("Password is incorrect please try again!:");
        scanf("%s", password);
    }

    return 0;
}
#endif

#if 0
// check number is even or odd
#include <stdio.h>
int main()
{
    int num;
    printf("Enter the number: ");
    scanf("%d", &num);
    if (num % 2 == 0)
    {
        printf("its even number");
    }
    else
    {
        printf("Odd number");
    }
}
#endif

#if 0
// sum of digits
#include <stdio.h>
int main()
{
    int digits;
    printf("Enter the digits:");
    scanf("%d", &digits);
     int i = digits;
    int sum = 0;
    while (digits != 0)
    {
        sum = sum + digits % 10;
        digits = digits / 10;
    }
    printf("Sum of digits %d is = %d\n",i,sum );
}

#endif

#if 0
//swap numbers without 3rd var
#include <stdio.h>
int main(){
    int a , b;
    printf("Enter the a & b val\n");
    scanf("%d %d", &a,&b);
    printf("Before swap a = %d b = %d\n", a,b);
    a = a+b;
    b = a-b;
    a = a-b;
    printf("After  swap a = %d b = %d\n", a,b);
}

#endif

#if 1
/*
//EXAAMPLE for do-while loop
#include <stdio.h>
int main(){
    int password = 12345;
    int pin;
    do{
        printf("Enter your ATM pin: ");
        scanf("%d", &pin);

    }while(pin != password);   
    printf("Access granted."); 
}
*/
#include <stdbool.h>
#include <stdio.h>

int main() {

    // Declaring a false variable
    bool c = false;

    do {
        printf("This is loop body.");
      
      // False condition
    } while (c); 

    return 0;
}

#endif

#if 0
#include <stdio.h>
int main()
{
    int password = 12345;
    int pin;
    printf("Enter your ATM pin: ");
    scanf("%d", &pin);

    while (1)
    {
        if (pin == password)
        {
            printf("Access granted.");
            break;
        }
        printf("incorrect try again:");
        scanf("%d", &pin);
    }
}

#endif

#if 0

#endif

#if 0

#endif

#if 0

#endif
