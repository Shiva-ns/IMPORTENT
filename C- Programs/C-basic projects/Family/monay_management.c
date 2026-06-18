#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

char month[20];

void getDateTime(char *buffer) {
    time_t t = time(NULL);
    struct tm tm = *localtime(&t);
    sprintf(buffer, "%02d-%02d-%04d %02d:%02d", tm.tm_mday, tm.tm_mon+1, tm.tm_year+1900, tm.tm_hour, tm.tm_min);
}

void getFilename(char *filename, const char *type) {
    sprintf(filename, "%s_%s.txt", type, month);
}

void addIncome() {
    char from[20], filename[40], date[30];
    int amount;
    getFilename(filename, "income");

    FILE *fp = fopen(filename, "a");
    if (!fp) return;

    printf("Who gave (father/brother/me): ");
    scanf("%s", from);
    printf("Amount: ");
    scanf("%d", &amount);
    getDateTime(date);

    fprintf(fp, "%s %d %s\n", from, amount, date);
    fclose(fp);
    printf("Income saved in %s.\n", filename);
}

void addExpense() {
    char by[20], product[30], address[50], filename[40], date[30];
    int amount;
    getFilename(filename, "expense");

    FILE *fp = fopen(filename, "a");
    if (!fp) return;

    printf("Who spent: ");
    scanf("%s", by);
    printf("Amount: ");
    scanf("%d", &amount);
    printf("Product: ");
    scanf("%s", product);
    printf("Address: ");
    scanf("%s", address);
    getDateTime(date);

    fprintf(fp, "%s %d %s %s %s\n", by, amount, product, address, date);
    fclose(fp);
    printf("Expense saved in %s.\n", filename);
}

void addTransfer() {
    char from[20], to[20], filename[40], date[30];
    int amount;
    getFilename(filename, "transfer");

    FILE *fp = fopen(filename, "a");
    if (!fp) return;

    printf("From: ");
    scanf("%s", from);
    printf("To: ");
    scanf("%s", to);
    printf("Amount: ");
    scanf("%d", &amount);
    getDateTime(date);

    fprintf(fp, "%s %s %d %s\n", from, to, amount, date);
    fclose(fp);
    printf("Transfer saved in %s.\n", filename);
}

void showData(const char *type) {
    char filename[40];
    getFilename(filename, type);
    FILE *fp = fopen(filename, "r");

    if (!fp) {
        printf("%s file not found for month %s.\n", type, month);
        return;
    }

    printf("\n--- %s Records for %s ---\n", type, month);
    char line[200];
    while (fgets(line, sizeof(line), fp)) {
        printf("%s", line);
    }
    fclose(fp);
}

void deleteData(const char *type) {
    char filename[40];
    getFilename(filename, type);
    if (remove(filename) == 0)
        printf("%s deleted successfully.\n", filename);
    else
        printf("Could not delete %s or file not found.\n", filename);
}

int main() {
    int choice;

    printf("Enter month name to manage data (e.g., July, August): ");
    scanf("%s", month);

    while (1) {
        printf("\n--- Money Manager [%s] ---\n", month);
        printf("1. Add Income\n");
        printf("2. Add Expense\n");
        printf("3. Add Transfer\n");
        printf("4. Show Incomes\n");
        printf("5. Show Expenses\n");
        printf("6. Show Transfers\n");
        printf("7. Delete Income Data\n");
        printf("8. Delete Expense Data\n");
        printf("9. Delete Transfer Data\n");
        printf("10. Exit\n");

        printf("Enter choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1: addIncome(); break;
            case 2: addExpense(); break;
            case 3: addTransfer(); break;
            case 4: showData("income"); break;
            case 5: showData("expense"); break;
            case 6: showData("transfer"); break;
            case 7: deleteData("income"); break;
            case 8: deleteData("expense"); break;
            case 9: deleteData("transfer"); break;
            case 10: exit(0);
            default: printf("Invalid choice.\n");
        }
    }
    return 0;
}