import java.util.Scanner;
public class Substring {
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter your first STRING below:");
		String s1=kybd.nextLine();
		System.out.println("Enter your second STRING below, and then I'll tell you if it's a substring of your first string or not:");
		String s2=kybd.nextLine();
		String out = "No, your second string is NOT a substring of your first string!";
		if (isSubstring(s2,s1)) {
			out = "Yes, your second string IS a substring of your first string!";
		}
		System.out.println("\n\t"+out);
	}
	public static boolean isSubstring(String sub, String full) {
		boolean result=false;
		int max=full.length();
		int min=0;
		int ph1=min;
		while (!(min>max)) {
			ph1=min+1;
			while (!(ph1>max)) {
				result=result||(sub.equals(full.substring(min, ph1)));
				ph1+=1;
				if (result) {
					return result;
				}
			}
			min+=1;
		}
		return result;
	}
}