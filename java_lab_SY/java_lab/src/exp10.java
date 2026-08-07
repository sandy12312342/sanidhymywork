abstract class Shape {
    abstract double area();
 
    void show() {
        System.out.println("Area: " + area());
    }
}
 
class Circle extends Shape {
    double radius;
 
    Circle(double radius) {
        this.radius = radius;
    }
 
    double area() {
        return 3.14159 * radius * radius;
    }
}
 
public class exp10 {
    public static void main(String[] args) {
        Shape s = new Circle(4);
        s.show();
    }
}