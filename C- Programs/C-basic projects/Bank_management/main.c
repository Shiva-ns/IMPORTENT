
#include "account.h"
#include<stdio.h>

int main()
{

    int choice;

    printf("Welcome to the bank Mangement System\n");
    while (1)
    {
        printf("\n1.Create Account\n2.Login\n3.Credite\n4.Deposit\n5.Withdraw\n6.Balance\n7.Exit\n");
        printf("Please enter your choice: ");
        scanf("%d", &choice);
        switch (choice)
        {
        case 1:
            printf("Create Account\n");
            // Code to create account goes here
            create_Account();
            break;
        case 2:
            printf("Login selected\n");
            // Code to login goes here
            login_account();
            break;
        case 3:
            printf("Credite\n");
            // Code to credite goes here
            //credite();
            break;
        case 4:
            printf("Deposit\n");
            // Code to deposit goes here
            //deposit();
            break;
        case 5:
            printf("withdraw\n");
            // Code to withdraw goes here
            //withdraw();
            break;
        case 6:
            printf("Balance\n");
            // Code to check balance goes here
            //balance();
            break;
        case 7:
            printf("Exit\n");
            exit(0);
        default:
            printf("Invalid choice, please try again.\n");
            break;
        }
    }
}