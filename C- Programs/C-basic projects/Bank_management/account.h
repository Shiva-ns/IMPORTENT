#include<stdio.h>
#include<stdlib.h>
#include<string.h>

struct Account{
    int accountNumber;
    char name[50];
    char phone[15];
    char address[100];
    char password[50];
    // Assuming balance is a float for monetary values
    float balance; 
};
void create_Account();

void login_account();
/*void credite();
void deposit();
void withdraw();
//void transfer();
void balance();
//void delete_account();*/


