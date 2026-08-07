public class exp6 {
 
    // Inner class
    class Inner {
        void show() {
            System.out.println("Inside inner class");
        }
    }
 
    interface Greet {
        void message();
    }
 
    public static void main(String[] args) {
        exp6 outer = new exp6();
        exp6.Inner in = outer.new Inner();
        in.show();
 
        // Anonymous class
        Greet g = new Greet() {
            public void message() {
                System.out.println("Hello from anonymous class");
            }
        };
        g.message();
    }
}