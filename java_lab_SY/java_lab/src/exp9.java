final class Constants {
    static final double PI = 3.14159;
}
 
class Shape {
    final void display() {
        System.out.println("Shape display method");
    }
}
 
public class exp9 extends Shape {
    public static void main(String[] args) {
        final int radius = 5;
        double area = Constants.PI * radius * radius;
        System.out.println("Area: " + area);
 
        exp9 obj = new exp9();
        obj.display();
    }
}