#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main()
{
	int n1;
	printf("enter a number");
	scanf("%d", &n1);
	int n2;
	printf("enter another number");
	scanf("%d", &n2);
	char arith[6][5] = {'+','-','*','/','%','exit'};
	int len=strlen(arith);
	int i;
	for(i=0;i<len;i++)
	{
		printf(i+1,".",arith[i]);
	}
	int c;
    printf("enter a choice(number)");
	scanf("%d", &c);
    int add =0;
    int sub =0;
    int mul =0;
    int div =0;
    int mod =0;
	switch(c)
	{
		case 1 :
			add=n1+n2;
			printf("the answer is :",add);
			break;
		case 2:
			sub=n1-n2;
			printf("the answer is :",sub);
			break;
		case 3:
			mul=n1*n2;
			printf("the answer is :",mul);
			break;
		case 4:
			div=n1/n2;
			printf("the answer is :",div);
			break;
		case 5:
			mod=n1%n2;
			printf("the answer is :",mod);
			break;
		case 6:
			printf("thank you");
			void exit(int status);
	}
	return 0;
}
