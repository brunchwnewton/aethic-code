import java.util.Scanner;
public class Base {
	public static String convert(int b10, int base) {
		String res="";
		if (b10==0) {
			res="0";
		}
		int nex=b10;
		char reme='0';
		while (nex>0) {
			// (nex%base);
			if ((nex%base)>9) {
				reme=("abcdefghijklmnopqrstuvwxyz").charAt((nex%base)-10);
			}else {
				reme=(String.valueOf(nex%base)).charAt(0);
			}
			res=reme + res;
			nex=nex/base;
		}
		return res;
	}
	public static void main(String[] args) {
		Scanner kybd = new Scanner(System.in);
		while (1==1) {
			System.out.println("Enter a number in base 10, and I'll convert it to different bases:");
			int b10=kybd.nextInt();
			int base=1;
			while (!((base>1)&&(base<37))) {
				System.out.println("Now enter a base to convert to, from 2 through 36:");
				base=kybd.nextInt();
			}
			System.out.println("Your number is " + b10 + " in base 10, but " + convert(b10,base) + " in base " + base + ".\n");
		}
	}
}