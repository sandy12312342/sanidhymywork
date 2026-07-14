import java.util.Scanner;
public class java_lab3 
{
    static int count=1;
    int add(int a, int b)
    {
        count++;
        return a+b;
    }
    double add(double a, double b)
    {
        count++;
        return a+b;
    }
    public static void main(String[] args) 
    {
        System.out.println("enter which number do you want to add (1) for int and (2) for double");
        Scanner scr = new Scanner(System.in);
        int choice = scr.nextInt();
        char ans = 'y';
        while (ans=='y')
        {
            if (choice == 1)
        {
            System.out.println("enter two integers");
            int a = scr.nextInt();
            int b = scr.nextInt();
            java_lab3 obj = new java_lab3();
            System.out.println("sum of two integers is: " + obj.add(a,b));
        }
        else if (choice == 2)
        {
            System.out.println("enter two doubles");
            double a = scr.nextDouble();
            double b = scr.nextDouble();
            java_lab3 obj = new java_lab3();
            System.out.println("sum of two doubles is: " + obj.add(a,b));
        }
        else
        {
            System.out.println("invalid choice");
        }
        System.out.println("no. of caluclations done "+ count);
        System.out.println("do you want to continue ?(y/n)");
        ans=scr.next().charAt(0);
        
    }
    

}
        }
        
