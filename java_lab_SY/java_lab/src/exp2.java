package sanidhymywork.java_lab_SY.java_lab.src;

public class exp2 {

    String name;
    int age;
    exp2() {
        name = "Unknown";
        age = 0;
    }

    // Parameterized constructor
    exp2(String name, int age) {
        this.name = name;
        this.age = age;
    }
    exp2(exp2 source) {
        this.name = source.name;
        this.age = source.age;
    }

    void display() {
        System.out.println(name + " - " + age);
    }

    public static void main(String[] args) {
        exp2 p1 = new exp2();
        exp2 p2 = new exp2("Sanidhy", 19);
        exp2 p3 = new exp2(p2);

        p1.display();
        p2.display();
        p3.display();
    }
}