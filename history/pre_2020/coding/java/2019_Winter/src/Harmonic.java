import java.util.Scanner;
public class Harmonic {
	public static double Harmonic(int amount) {
		int count=1;
		double total=0;
		while(!(count>amount)) {
			total+=(1.0/count);
			count+=1;
		}
		return total;
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("ENTER A NUMBER, and I'll tell you the nth harmonic number, where the number you enter is n:");
		int n=kybd.nextInt();
		double harmonic=Harmonic(n);
		System.out.println(harmonic);
	}
}