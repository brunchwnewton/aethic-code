import java.util.Scanner;
public class OlympianNumbers {
	public static void main(String args[]) {
		Scanner consule = new Scanner(System.in);
		System.out.println("Enter a Base 10 integer:");
		int input = consule.nextInt();
		String b12=baseConvert(input, 12);
		String ol=twelveToLet(b12);
		System.out.println(ol);
	}
	public static String baseConvert(int b10, int base) {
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
	public static String twelveToLet(String b12) {
		String res="";
		boolean isPast0=false;
		for (int i=0; i<b12.length(); i++) {
			char on = b12.charAt(i);
			isPast0=i>0;
			String suf="";
			if (on=='0') {
				suf="st";
			} else if (on=='1') {
				suf="kr";
			} else if (on=='2') {
				suf="kl";
			} else if (on=='3') {
				suf="fl";
			} else if (on=='4') {
				suf="dr";
			} else if (on=='5') {
				suf="ml";
			} else if (on=='6') {
				suf="pl";
			} else if (on=='7') {
				suf="tl";
			} else if (on=='8') {
				suf="fr";
			} else if (on=='9') {
				suf="tr";
			} else if (on=='a') {
				suf="mr";
			} else if (on=='b') {
				suf="nr";
			}
			res=res+suf+"ô";
		}
		if (isPast0) {
			res=res.substring(0,res.length()-1);
		}
		return res;
	}
}