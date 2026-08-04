package sanidhymywork.java_lab_SY.java_lab.src;

public class exp4 {
 
    public static void main(String[] args) {
        // Autoboxing: primitive -> object
        int a = 10;
        Integer objA = a;
 
        // Unboxing: object -> primitive
        Integer objB = 20;
        int b = objB;
 
        // String -> wrapper conversion
        String s = "30";
        int c = Integer.parseInt(s);
 
        // Wrapper class operations
        int sum = objA + b + c;
        System.out.println("Sum: " + sum);
 
        Double d = 5.5;
        System.out.println("Double value: " + d.doubleValue());
 
        Character ch = 'A';
        System.out.println("Char is letter: " + Character.isLetter(ch));
 
        Integer max = Integer.max(a, b);
        System.out.println("Max: " + max);
    }
}