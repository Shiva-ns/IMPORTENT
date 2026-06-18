#include <stdio.h>

#if 0
// little or big endien
int main()
{
    unsigned int a = 0x12345678;
    unsigned char *ptr = (char *)&a;

    for (int i = 0; i < 4; i++)
    {
        printf("%hx ", *(ptr + i));
    }
    if (*ptr == 0x78)
    {
        printf("\nLittle= %hx\n", *ptr);
    }
    else
    {
        printf("\nbig = %hx\n", *ptr);
    }
}
#endif

#if 0
//Write a program to reverse the byte order of a 16-bit integer.
//Example:
//0x1234 → 0x3412
int main(){
    int c = 0x3412;
    char *p = (char*)&c;
    for(int i=0; i< 2; i++){
        printf("%hhx ", *(p+i));
    }

}

#endif

#if 0
//Write a function to swap the byte order of a 32-bit integer manually (without built-in functions).
//Example:
//0xAABBCCDD → 0xDDCCBBAA
#include <stdint.h>
int main(){
    uint32_t x = 0xAABBCCDD;
printf("Before swap = %X ", x);
printf("\nAfter Swap = %X ", ((x >> 24 & 0x000000FF) | (x << 24 & 0xFF000000) | (x >> 8 & 0x0000FF00) | (x << 8 & 0x00FF0000) ));
}

#endif

#if 0
// Hexa to decimal
int main()
{
    int hexa = 0x2045;
    printf("hexa to decimal conversion - %d\n", hexa);
}
#endif

#if 0
#include <stdio.h>

int main(){
    int oct = 045;
    printf("Octa to decimal %d", oct);
}

#endif

#if 0
int main()
{

    unsigned int h = 0x12345678;
    printf("0x%x\n", h);
    unsigned int swap = ((h << 24) & 0xff000000) | ((h >> 24) & 0x000000ff) | ((h << 8) & 0x00ff0000) | ((h >> 8) & 0x0000ff00);
    printf("After swaping:\n0x%x", swap);
}

#endif

#include <stdio.h>

union data
{
    int i;
    float f;
};

int main()
{
    union data d;

    d.i = 10;
    

    d.f = 5.5;
    printf("f: %.2f\n", d.f);
    printf("i: %d\n", d.i);

    return 0;
}