public class Day4 {
    static void greet() {
        System.out.println("Welcome to Java Methods!");
    }

    static int square(int number) {
        return (number * number);
    }

    static void checkEvenOdd(int nos) {
        if (nos % 2 == 0) {
            System.out.println(nos + " number is Even!");
        } else {
            System.out.println(nos + " number is Odd!");
        }
    }

    public static void main(String[] args) {
        greet();
        System.out.println(square(5));
        checkEvenOdd(5);
    }
}