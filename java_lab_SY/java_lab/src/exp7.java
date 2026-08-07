interface Sound {
    void makeSound();
}
 
class Animal {
    void eat() {
        System.out.println("Animal eats");
    }
}
 
class Dog extends Animal implements Sound {
    public void makeSound() {
        System.out.println("Dog barks");
    }
}
 
public class exp7 {
    public static void main(String[] args) {
        Dog d = new Dog();
        d.eat();
        d.makeSound();
    }
}