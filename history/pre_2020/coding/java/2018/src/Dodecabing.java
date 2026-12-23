import java.util.Scanner;
public class Dodecabing {
	public static String TenToTwelve(int n, int b) {
		String res="";
		int last=1;
		String alph="abcdefghijklmnopqrstuvwxyz";
		String lastU=String.valueOf(last);
		int use=n;
		while (!(use==0)) {
			last=use%b;
			if (last>9) {
				lastU=String.valueOf(alph.charAt(last-10));
			}else{
				lastU=String.valueOf(last);
			}
			res=(lastU)+res;
			use=use/b;
		}
		return res;
	}
	public static int TwelveToTen(String n, int b) {
		String alph="abcdefghijklmnopqrstuvwxyz";
		int ph1=(n.length()-1);
		char c = '0';
		int use = 0;
		int ph2=0;
		boolean Is10=false;
		int pow=1;
		int res=0;
		while (!(ph1<0)) {
			ph2=0;
			c=n.charAt(ph1);
			Is10=(c=='0')||((c=='1')||((c=='2')||((c=='3')||((c=='4')||((c=='5')||((c=='6')||((c=='7')||((c=='8')||(c=='9')))))))));
			
			if (Is10) {
				use=Integer.parseInt(String.valueOf(c));
			}else{
				while (!(alph.charAt(ph2)==c)) {
					ph2=ph2+1;
				}
				use=ph2+10;
			}
			//System.out.println(use);
			res=res+(pow*use);
			ph1=ph1-1;
			pow=pow*b;
		}
		return res;
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		int b=37;
		while (b>36||b<2) {
			System.out.println("Enter your base below:");
			b=kybd.nextInt();
		}
		while (1==1) {
			System.out.println("Enter your first number below:");
			int n1=kybd.nextInt();
			System.out.println("Enter your second number below:");
			int n2=kybd.nextInt();
			String n1to12 = TenToTwelve(n1,b);
			String n2to12 = TenToTwelve(n2,b);
			String b12 = n1to12+n2to12;
			int res = TwelveToTen(b12,b);
			System.out.println("Your result is: "+res+"\n");
		}
	}
}