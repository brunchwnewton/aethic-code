import java.util.Scanner;
public class LetterNum {
	public static void main(String args[]) {
		//System.out.println("Ajax".substring(0,2));
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter some words below:");
		String str=kybd.nextLine();
		String print="The average letter of what you entered is ";
		double ave=LetAve(str);
		if (isWhole(LetAve(str))) {
			print=print+"the letter: "+toLet(ave,1);
		}else{
			print=print+"is between: "+toLet(ave,1)+" and "+toLet(ave,2);
		}
		print=print+".";
		System.out.println(print+"\n"+highlight(ave));
	}
	public static String highlight(double num) {
		int n=(int)Math.floor(num);
		String alph="abcdefghijklmnopqrstuvwxyz";
		String res=alph.substring(0,n-1);
		res=res+" "+Character.toUpperCase(alph.charAt(n-1));
		n=n+1;
		if (!(isWhole(num))) {
			res=res+Character.toUpperCase(alph.charAt(n-1));
			n=n+1;
		}
		res=res+" "+alph.substring(n-1,26);
		return res;
	}
	public static char toLet(double num, int bound) {//entering a 1 for bound will return the floor letter, while entering a 2 will return the ceiling
		int n=(int)Math.floor(num);
		if (bound==2) {
			n=(int)Math.ceil(num);
		}
		String alph="abcdefghijklmnopqrstuvwxyz";
		return alph.charAt(n-1);
	}
	public static boolean isWhole(double num) {
		return Double.valueOf(Math.round(num))==num;
	}
	public static double LetAve(String s) {
		int ph1=0;
		int count=0;
		double tot=0;
		char cur=' ';
		int num=0;
		while (ph1<s.length()) {
			cur=Character.toLowerCase(s.charAt(ph1));
			num=Integer.valueOf(cur)-96;
			if ((!(num<1))&&(!(num>26))) {
				tot+=num;
				count+=1;
			}
			ph1=ph1+1;
		}
		return (tot+0.0)/(count+0.0);
	}
}