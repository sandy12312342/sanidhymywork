package sanidhymywork.java_lab_SY.java_lab.src;
import java.util.ArrayList;
import java.util.Vector;

public class exp5 {

    public static void main(String[] args) {

        // ArrayList
        ArrayList<String> list = new ArrayList<>();
        list.add("Java");
        list.add("Python");
        list.add("C++");
        list.remove("C++");
        System.out.println("ArrayList: " + list);

        // Vector
        Vector<Integer> vec = new Vector<>();
        vec.add(10);
        vec.add(20);
        vec.add(30);
        vec.remove(0);
        System.out.println("Vector: " + vec);

        // StringBuffer
        StringBuffer sb = new StringBuffer("Hello");
        sb.append(" World");
        sb.insert(5, ",");
        sb.reverse();
        System.out.println("StringBuffer: " + sb);
    }
}