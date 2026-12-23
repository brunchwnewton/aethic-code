import java.util.Scanner;
public class MakeIntoVowels {
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Gimme a String:");
		String s=kybd.nextLine();
		System.out.println(vowels(s));
	}
	public static String vowels(String s) {
		String res="";
		for (int ph1=0; ph1<s.length();ph1++) {
			if ((CheckY(ph1,s))||(Character.toUpperCase(s.charAt(ph1))==('A'))||(Character.toUpperCase(s.charAt(ph1))==('E'))||(Character.toUpperCase(s.charAt(ph1))==('I'))||(Character.toUpperCase(s.charAt(ph1))==('O'))||(Character.toUpperCase(s.charAt(ph1))==('U'))) {
				res=res+s.charAt(ph1)+", ";
			}
		}
		return res.substring(0,res.length()-2);
	}
	public static boolean CheckY(int ph1, String str) {
		if (!(Character.toUpperCase(str.charAt(ph1))==('Y'))) {
			return false;
		}
		boolean res=false;
		if (ph1==str.length()-1) {
			if (!(ph1==0)) {
				res=res||(!((str.charAt(ph1-1))==(' ')));
			}
			
		}else {
			if (!(ph1==0)) {
				res=res||((((str.charAt(ph1+1))==(' ')))&&(!((str.charAt(ph1-1))==(' '))));
			}
			
		}
		return res;
	}
}