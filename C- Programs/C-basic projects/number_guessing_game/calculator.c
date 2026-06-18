#include <stdio.h>
#include <math.h>

double division(double, double);
int modulus(int, int);
void print_menu();

int main()
{
    int choice;
    double first, second, result;
    while (1)
    {
        print_menu();

        scanf("%d", &choice);
        if (choice == 7)
        {
            break;
        }
        if (choice < 1 || choice > 7)
        {
           fprintf(stderr, "Invalid choice"); 
           continue;
        }
        printf("\nPlease enter the first number:");
        scanf("%lf", &first);
        printf("Now, enter the second number:");
        scanf("%lf", &second);
        switch (choice)
        {
        case 1: // add
            result = first + second;
            break;
        case 2: // sub
            result = first - second;
            break;
        case 3: // multy
            result = first * second;
            break;
        case 4: // divide
            result = division(first, second);
            break;
        case 5: // midulus
            result = modulus(first, second);
            break;
        case 6: // power
            result = pow(first, second);
            break;
        }
        if (!isnan(result)){
        printf("\nResult of operation is: %.2f", result);
        }
    };
    return 0;
}
double division(double a, double b)
{
    if (b == 0)
    {
        fprintf(stderr, "Invalid argument for division");
        return NAN;
    }
    else
    {
        return a / b;
    }
}
int modulus(int a, int b)
{
    if (b == 0)
    {
        fprintf(stderr, "Invalid argument for modulus");
        return NAN;
    }
    else
    {
        return a % b;
    }
}
void print_menu()
{
    printf("\n---------------------------\n");
    printf("\nWelcome to simple calucalator\n");
    printf("Choose one of the following operations:");
    printf("\n1. Addition");
    printf("\n2. Subtraction");
    printf("\n3. Multiplication");
    printf("\n4. Division");
    printf("\n5 Modulus");
    printf("\n6 power");
    printf("\n7 exit");
    printf("\nNow enter your chois: ");
}
