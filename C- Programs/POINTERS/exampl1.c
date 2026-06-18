// void pointer
#include <stdio.h>
#if 0
int main()
{
    double x = 7.2;
    void *vptr = &x;
    printf("% hhx\n", *(char *)vptr);
    printf("% hhx\n", *(char *)(vptr + 7));
    printf("% hu\n", *(short *)(vptr + 3));
    printf("% x\n", *(int *)(vptr + 0));
    return 0;
}

#endif

#if 0
int main()
{
    int value = 10;
    int *ptr1 = &value;
    int **ptr2 = &ptr1;
    int ***ptr3 = &ptr2;
    printf("The value of ptr3 is %d\n", ptr1);
    printf("The value of ptr3 is %d\n", ptr2);
    printf("The value of ptr3 is %d\n", ptr3);
}

#endif

#if 0
#include <stdio.h>
#include <stdlib.h>

struct linkedlist
{
    int data;
    struct linkedlist *next;
};

struct linkedlist *head = NULL;
struct linkedlist *node = NULL;
int main()
{
    printf("Read the values: ");
    for (int i = 0; i < 5; i++)
    {
        node = (struct linkedlist *)malloc(sizeof(struct linkedlist));
        if (node == NULL)
        {
            printf("Memory is not allocated\n");
        }
       // printf("Enter the data %d: ", i);
        scanf("%d", &node->data);
        if (head == NULL)
        {
            node->next = head;
            head = node;
        }
        node->next = head;
        head = node;
        // free(node);
    }
    printf("Print the values:");
    for (int i = 0; i < 5; i++)
    {
        printf("%d  ", head->data);
        head = head->next;
    }
    free(node);
}

#endif

#if 0
#include <stdio.h>
#include <stdlib.h>

struct linkedlist
{
    int data;
    struct linkedlist *next;
};

struct linkedlist *head = NULL;

int main()
{
    struct linkedlist *node = NULL;
    struct linkedlist *temp = NULL;
    printf("Read the values: ");
    for (int i = 0; i < 5; i++)
    {
        node = (struct linkedlist *)malloc(sizeof(struct linkedlist));
        if (node == NULL)
        {
            printf("Memory is not allocated\n");
        }

        scanf("%d", &node->data);
        node->next = NULL;
        if (head == NULL)
        {
            head = node;
        }
        else
        {

            temp = head;
            while (temp->next != NULL)
            {
                temp = temp->next;
            }
            temp->next = node;
        }
    }
    printf("Print the values:");
    for (int i = 0; i < 5; i++)
    {
        printf("%d  ", head->data);
        head = head->next;
    }
    free(node);
}
#endif

#if 0
#include <stdio.h>
#include <stdlib.h>

struct linkedlist
{
    int data;
    struct linkedlist *next;
};

struct linkedlist *head = NULL;

int main()
{
    struct linkedlist *node = NULL;
    struct linkedlist *temp = NULL;

    printf("Read the values:\n");

    for (int i = 0; i < 5; i++)
    {
        node = malloc(sizeof(struct linkedlist));
        if (node == NULL)
        {
            printf("Memory not allocated\n");
            return 1;
        }

        scanf("%d", &node->data);
        node->next = NULL;

        if (head == NULL)
        {
            head = node;
        }
        else
        {
            temp = head;
            while (temp->next != NULL)
            {
                temp = temp->next; // ✅ move forward
            }
            temp->next = node;
        }
    }

    printf("Print the values:\n");

    temp = head;
    while (temp != NULL)
    {
        printf("%d ", temp->data);
        temp = temp->next;
    }

    return 0;
}

#endif

#include <stdio.h>
#include <stdlib.h>

#if 0
#define SIZE 5
struct stack
{
    int data;
    int arr[SIZE];
};

int top = -1;
struct stack st;
int push(int data)
{

    if (top == SIZE - 1)
    {
        printf("memory is full\n");
    }
    top++;
    st.arr[top] = data;
}
int display()
{
    for (int i = top; i >= 0; i--)
    {
        printf("%d ", st.arr[i]);
    }
}
int First_or_top_element()
{
    if (top == -1)
    {
        printf("Stack is MT\n");
    }
    printf("\nthe fisrt or top element of the stack is %d\n", st.arr[top]);
}
int pop()
{
    if (top == -1)
    {
        printf("Stack is MT\n");
    }
    top--;
}
int main()
{
    push(10);
    push(20);
    push(30);
    push(40);
    push(50);
    display();
    First_or_top_element();
    pop();
    printf("Deleted one element\n");
    display();
    First_or_top_element();
}
#endif

#if 0
int main()
{
    int num;
    printf("Enter the num:");
    scanf("%d", &num);
    if (num > 0)
    {
        printf("Positive\n");
    }
    else if (num < 0)
    {
        printf("negetive\n");
    }

    else
    {
        printf("Zero\n");
    }
}

#endif

#if 0
int main()
{
    int a = 90;
    int b = 80;
    int c = 20;
    if (a > b && a > c)
    {
        printf("a is greater\n");
    }
    else if (b > c)
    {
        printf("B is greater of 3\n");
    }
    else
    {
        printf("C is greter of 3\n");
    }
}
#endif

#if 0
int main()
{
    int year;
    printf("Enter the Year: ");
    scanf("%d", &year);
    if ((year % 4 == 0 | year % 400 == 0) && (year % 100) != 0)
    {
        printf("%d - is Leap Year\n", year);
    }
    else
    {
        printf("It is not leap Year\n");
    }
}
#endif

#if 0
int main()
{
    int num;
    printf("Enter the number :");
    scanf("%d", &num);
    int i = 2;
    int f = 0;
    while (i < num)
    {
        if (num % i == 0)
        {
            f = 1;
            break;
        }
        i++;
    }
    if (f == 1)
    {
        printf("It is not prime number\n");
    }
    else
    {
        printf("It is prime number\n");
    }
}

#endif

#if 0
int main()
{
    int range;
    printf("Enter the range:");
    scanf("%d", &range);
    int f = 0;
    for (int i = 1; i <= range; i++)
    {
        f = 0;
        for (int j = 2; j < i; j++)
        {
            if (i % j == 0)
            {
                f = 1;
            }
        }
        if (f == 0)
        {
            printf("%d ", i);
        }
    }
}

#endif

#if 0

int main()
{
    int digit;
    printf("Enter the DIGIT: ");
    scanf("%d", &digit);
    int sum = 0;
    
    while (digit)
    {
        int mod = digit % 10;
        sum = sum + mod;
        digit = digit / 10;
    }
    printf("The sum of digits is : %d\n", sum);
}
#endif
#include <string.h>
#if 0
int btod(char binary[])
{
    int len = strlen(binary);
    int decimal = 0;
    for (int i = len - 1; i >= 0; i--)
    {
        if (binary[i] == '1')
        {
            decimal = decimal + 1 << (len - 1 - i);
        }
    }
    return decimal;
}
int main()
{
    char binary[100];
    printf("Enter the binary number : ");
    scanf("%s", binary);
    printf("Binary to decimal  : %d\n", btod(binary));
}
#endif

#if 0
#include <string.h>
int main()
{
    int arr[5];
    printf("Enter the array ellements:");
    for (int i = 0; i < 5; i++)
    {
        scanf("%d", &arr[i]);
    }

    int len = 5;
    printf("Before rotating : ");
    for (int i = 0; i < len; i++)
    {
        printf("%d ", arr[i]);
    }
    int r = 1;
    while (1)
    {

        if (r)
        {

            int temp = arr[len - 1];
            for (int i = len - 2; i >= 0; i--)
            {
                arr[i + 1] = arr[i];
            }
            arr[0] = temp;
            printf("\nAfter rotating : ");
            for (int i = 0; i < len; i++)
            {
                printf("%d ", arr[i]);
            }
        }
        else
        {
            break;
        }
        printf("\nRotate again-->>?\npress = 1\nno means press 0\n");
        scanf("%d", &r);
    }
}

#endif

#if 1
#include <stdlib.h>

struct node
{
    struct node *next;
    struct node *pre;
    int data;
};

struct node *head = NULL;
struct node *tile = NULL;
int insert_at_last(int valu)
{
    struct node *newnode = malloc(sizeof(struct node *));
    if (newnode == NULL)
    {
        printf("Memory allocation failed\n");
    }
    newnode->next = NULL;
    newnode->pre = NULL;
    newnode->data = valu;
    if (head == NULL)
    {
        head = newnode;
        return 0;
    }

    struct node *temp = head;
    while (temp->next != NULL)
    {
        temp = temp->next;
    }
    temp->next = newnode;
    newnode->pre = temp;
    tile = newnode;
}
int display()
{
    if (head == NULL)
    {
        printf("List are MT\n");
        return 0;
    }
    struct node *temp = head;
    while (temp != NULL)
    {
        printf("%d ", temp->data);
        temp = temp->next;
    }
    return 0;
}
int reverse()
{
    if (head == NULL)
    {
        printf("The List are MT\n");
        return 0;
    }
    struct node *temp = tile;
    while (temp != NULL)
    {
        printf("%d ", temp->data);
        temp = temp->pre;
    }
    return 0;
}

int main()
{
    int val;
    printf("Enter the data : ");
    for (int i = 0; i < 5; i++)
    {
        scanf("%d", &val);
        insert_at_last(val);
    }
    display();
    printf("\n");
    reverse();
}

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
