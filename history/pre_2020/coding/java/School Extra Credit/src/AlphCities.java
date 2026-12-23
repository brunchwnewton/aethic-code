import java.util.Scanner;
public class AlphCities {
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter the name of a city:");
		String c1=kybd.nextLine();
		System.out.println("Enter the name of a second city:");
		String c2=kybd.nextLine();
		System.out.println("Finally, enter the name of a third city:");
		String c3=kybd.nextLine();
		String first=c1;
		String second=c2;
		String third=c3;
		String transfer="";
		String spa="\n\t";
		
		while (!((isAlphAbove(first,second))&&(isAlphAbove(first,third)&&isAlphAbove(second,third)))) {
			if (isAlphAbove(third,second)) {
				transfer=second;
				second=third;
				third=transfer;
			}
			if (isAlphAbove(second,first)) {
				transfer=first;
				first=second;
				second=transfer;
			}
		}
		System.out.println("\nIn alphabetical order, your cities go:"+spa+first+spa+second+spa+third);
	}
	public static boolean isAlphAbove(String s1, String s2) {
		int length=min(s1.length(),s2.length())-1;
		int on=0;
		String Alph="abcdefghijklmnopqrstuvwxyz";
		boolean result=false;
		boolean current=false;
		while (!(on>length)) {
			current=Integer.valueOf(Character.toUpperCase(s1.charAt(on)))<Integer.valueOf(Character.toUpperCase(s2.charAt(on)));
			result=result||current;
			if (Integer.valueOf(Character.toUpperCase(s1.charAt(on)))==Integer.valueOf(Character.toUpperCase(s2.charAt(on)))) {
				on+=1;
			}else {
				return result;
			}
		}
		return true;
	}
	public static int min(int x,int y) {
		if (x<y) {
			return x;
		}else {
			return y;
		}
	}
}