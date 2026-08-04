package sanidhymywork.java_lab_SY.java_lab.src;
public class exp1 {

    // Instance variables
    String name;
    int marks;

    // Constructor
    exp1(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }

    // Method
    void display() {
        System.out.println(name + " scored " + marks);
    }

    public static void main(String[] args) {
        int localVar = 5;
        System.out.println("Local variable: " + localVar);

        exp1 s1 = new exp1("Sanidhy", 90);
        s1.display();
    }
}