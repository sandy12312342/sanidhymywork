class Vehicle {
    String type = "Vehicle";
 
    Vehicle() {
        System.out.println("Vehicle constructor");
    }
 
    void show() {
        System.out.println("Type: " + type);
    }
}
 
class Car extends Vehicle {
    String type = "Car";
 
    Car() {
        super();
        System.out.println("Car constructor");
    }
 
    void show() {
        super.show();
        System.out.println("Type: " + type);
    }
}
public class exp8 {
    public static void main(String[] args) {
        Car c = new Car();
        c.show();
    }
}