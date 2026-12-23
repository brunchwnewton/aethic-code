import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class Factors {
	public static List Factor(int num1) {
		List Factors=new ArrayList();
		int cur=num1;
		int ph1=2;
		while (cur>1) {
			for(ph1=2; (ph1<cur)&&(!(cur%ph1==0)); ph1+=1) {
			}
			Factors.add(ph1);
			cur=cur/ph1;
			
		}
		return Factors;
	}
	public static void ListEm() {
		for (int ph1=0;ph1<5000;ph1+=1) {
			System.out.println(Factor(ph1+1));
		}
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		int num1=0;
		while (!(num1>0)) {
			System.out.println("Enter a positive integer:");
			num1=kybd.nextInt();
		}
		System.out.println("The prime factorization of "+num1+" is: "+Factor(num1));
	}
}