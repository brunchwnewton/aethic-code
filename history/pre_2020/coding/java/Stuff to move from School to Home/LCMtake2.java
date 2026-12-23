import java.util.Scanner;
public class LCMtake2 {
	public static int Max(int num1, int num2) {
		if (num1>num2) {
			return num1;
		}else {
			return num2;
		}
	}
	public static int Min(int num1, int num2) {
		if (num1<num2) {
			return num1;
		}else {
			return num2;
		}
	}
	public static int LCM(int num1, int num2) {
		int ph1=1;
		int max=Max(num1,num2);
		int min=Min(num1,num2);
		for (ph1=1;!((ph1*max)%min==0);ph1+=1) {
		}
		return ph1*max;
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		int num1=0;
		while (!(num1>0)) {
			System.out.println("Enter a positive integer:");
			num1=kybd.nextInt();
		}
		int num2=0;
		while (!(num2>0)) {
			System.out.println("Enter another positive integer:");
			num2=kybd.nextInt();
		}
		System.out.println("The LEAST COMMON MULTIPLE of "+num1+" and "+num2+" is: "+LCM(num1,num2));
	}
}