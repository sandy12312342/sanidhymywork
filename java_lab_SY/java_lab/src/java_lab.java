import java.util.Scanner;
class java_lab
{
  public static void main()
    {
        System.out.println("Hello World");
        Scanner scr = new Scanner(System.in);
        System.out.println("input a string");
        String input = scr.nextLine();
        System.out.println("You entered: " + input);
    }
}
