#include "account.h"

void create_Account()
{
    struct Account newAccount;
    printf("Enter account number: ");
    scanf("%d", &newAccount.accountNumber);
    printf("Enter name: ");
    scanf("%s", newAccount.name);
    printf("Enter phone: ");
    scanf("%s", newAccount.phone);
    printf("Enter address: ");
    scanf("%s", newAccount.address);
    printf("Enter Password: ");
    scanf("%s", newAccount.password);
   // newAccount.balance = 0.0; // Initial balance set to 0
    // Open the file to store account data
    FILE *fp = fopen("accounts.txt", "a");
    if (fp == NULL)
    {
        printf("Error opening file!\n");
        return;
    }
    // write the account data to the file
    fprintf(fp, "%d  %s  %s  %s  %s \n", newAccount.accountNumber, newAccount.name, newAccount.phone, newAccount.address, newAccount.password);
    printf("Account created successfully!\n");
}
void login_account()
{
    int accountnum;
    char passwordd[20];
    struct Account temp;
    printf("Please enter your account number: ");
    scanf("%d", &accountnum);
    printf("Please enter your passwotd: ");
    scanf("%s", passwordd);
    FILE *fp = fopen("accounts.txt", "r");
    if (fp == NULL)
    {
        printf("Error: Cpold not open file.\n");
        return;
    }
    int found = 0;
    while (fscanf(fp, "%d  %s  %s  %s \n", temp.accountNumber, temp.name, temp.phone, temp.address, temp.password) != EOF)
    {
        if (temp.accountNumber == accountnum && strcmp(temp.password, passwordd))
        {
            printf("Login Successfull! Welcome, %s\n", temp.name);
            found = 1;
            break;
        }
    }
    fclose(fp);
    if (!found)
    {
        printf("Invalied account number or password.\n");
    }
}
