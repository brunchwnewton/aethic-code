import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class NameFactors {
	public static List Factors(int num1) {
		List List1=new ArrayList();
		int cur=num1;
		int ph1=2;
		while (cur>1) {
			for(ph1=2; (ph1<cur)&&(!(cur%ph1==0)); ph1+=1) {
			}
			List1.add(ph1);
			cur=cur/ph1;
		}
		return List1;
		
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		int num1=0;
		while (!(num1>0)) {
			System.out.println("Enter a positive integer:");
			num1=kybd.nextInt();
		}
		System.out.println(Factors(num1));
	}
}