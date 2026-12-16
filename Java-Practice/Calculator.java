public class Calculator {
    static int add(int a, int b) {
        return (a + b);
    }

    static int subtract(int a, int b) {
        return (a - b);
    }

    static int multiply(int a, int b) {
        return (a * b);
    }

    static double divide(double a, double b) {
        return (a / b);
    }

    public static void main(String[] args) {
        int result = add(20, 10);
        System.out.println("Addition = " + result);

        int answer = subtract(20, 10);
        System.out.println("Subtraction = " + answer);

        int multi_result = multiply(20, 10);
        System.out.println("Multiplication = " + multi_result);

        double divi_result = divide(20, 10);
        System.out.println("Divison = " + divi_result);
    }
}