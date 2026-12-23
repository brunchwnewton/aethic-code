import java.util.ArrayList;
import java.util.Scanner;
public class ContinuedFraction {
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		Scanner kybdS = new Scanner(System.in);
		System.out.println("Enter a numerator:");
		int num=kybd.nextInt();
		System.out.println("Enter a denominator:");
		int den=kybd.nextInt();
		double rat=(Double.valueOf(num))/den;
		ArrayList res=conFrac(num,den);
		System.out.println(res+"\nIf you would like to fold it up, where?");
		int fold=kybd.nextInt();
		int upNum=foldFrac(res,fold,1);
		int upDen=foldFrac(res,fold,2);
		int doNum=foldFrac(res,fold,3);
		int doDen=foldFrac(res,fold,4);
		System.out.println(upNum+"/"+upDen+"\t"+doNum+"/"+doDen);
		
	}
	public static int foldFrac(ArrayList l, int fold, int typ) {
		fold = minInt(fold,l.size())-1;
		
		
		int numOn=1;
		int denOn=(int) l.get(fold);
		for (int i=fold;i>0;i--) {
			numOn+=(denOn*((int) l.get(i-1)));
			int ph1=numOn;
			numOn=denOn;
			denOn=ph1;
			
		}
		int rNum1=denOn;
		int rDen1=numOn;
		
		
		numOn=1;
		denOn=((int) l.get(fold))+1;
		for (int i=fold;i>0;i--) {
			numOn+=(denOn*((int) l.get(i-1)));
			int ph1=numOn;
			numOn=denOn;
			denOn=ph1;
		}
		int rNum2=denOn;
		int rDen2=numOn;
		
		if (typ==1) {
			return rNum1;
		}else if (typ==2) {
			return rDen1;
		}else if (typ==3) {
			return rNum2;
		}else {
			return rDen2;
		}
	}
	public static int minInt(int a, int b) {
		int res=b;
		if (a<b) {
			res=a;
		}
		return res;
	}
	public static ArrayList conFrac(int num, int den) {
		ArrayList res=new ArrayList();
		int numOn=num;
		int denOn=den;
		
		while ((!(isWhole((numOn*1.0)/denOn)))) {
			//Isolate the fraction part
			res.add(newNum(numOn,denOn,2));
			numOn=newNum(numOn,denOn,1);
			//Take the reciprocal
			int ph1=numOn;
			numOn=denOn;
			denOn=ph1;
		}
		res.add((numOn)/denOn);
		
		return res;
	}
	public static boolean isWhole(double num) {
		return num==(Double.valueOf(Math.round(num)));
	}
	public static int newNum(int num, int den, int typ) {
		int res1=num;
		int res2=0;
		for (res2=0; res1>den; res2++) {
			res1-=den;
		}
		if (typ==1) {
			return res1;
		}else {
			return res2;
		}
	}
	public static String alc(String s) { // alc stands for "auto-lower-case"
		String res="";
		for (int i=0; i<s.length();i++) {
			res=res+(Character.toLowerCase(s.charAt(i)));
		}
		return res;
	}
	public static boolean checkListFor(ArrayList l, String find, boolean pos) {
		boolean res=false;
		for (int i=0; i<l.size();i++) {
			boolean resOn=(alc(find).equals(alc(String.valueOf(l.get(i)))));
			res=res||resOn;
		}
		if (!pos) {
			res=!(res);
		}
		return res;
	}
}