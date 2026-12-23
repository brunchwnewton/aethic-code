import java.util.Scanner;
public class AB {
	public static double AB(double x, double y, double B) {
		return (Math.pow(B, 1+Math.floor(Math.log10(y)/Math.log10(B)))*x)+y;
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter yor first number:");
		double num1=kybd.nextDouble();
		System.out.println("Enter your second number:");
		double num2=kybd.nextDouble();
		System.out.println(AB(num1,num2,10));
	}
}