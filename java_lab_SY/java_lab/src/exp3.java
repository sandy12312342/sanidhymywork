package sanidhymywork.java_lab_SY.java_lab.src;

public class exp3 {

    String name;
    static int count = 0;

    exp3(String name) {
        this.name = name;
        count++;
    }

    int add(int a, int b) {
        return a + b;
    }

    double add(double a, double b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }
    static int getCount() {
        return count;
    }

    public static void main(String[] args) {
        exp3 s1 = new exp3("Sanidhy");
        exp3 s2 = new exp3("Rahul");

        System.out.println(s1.add(2, 3));
        System.out.println(s1.add(2.5, 3.5));
        System.out.println(s1.add(1, 2, 3));

        System.out.println("Total objects: " + exp3.getCount());
    }
}
