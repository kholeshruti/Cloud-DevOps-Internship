public class Day2 {
    public static void main(String[] args) {
        int testMarks = 85;

        if (testMarks < 0 || testMarks > 100) {
            System.out.println("Invalid marks!");
        } else if (testMarks >= 90) {
            System.out.println("Grade: A");
        } else if (testMarks >= 80) {
            System.out.println("Grade: B");
        } else if (testMarks >= 70) {
            System.out.println("Grade: C");
        } else if (testMarks >= 60) {
            System.out.println("Grade: D");
        } else {
            System.out.println("Grade: Fail");
        }
    }
}