import java.util.Scanner;
public class InSine {
	public static void main(String[] args) {
		Scanner kybd=new Scanner(System.in);
		Scanner Skybd=new Scanner(System.in);
		System.out.println("Enter a d for degrees and anything else for radians:");
		boolean isDeg=(Skybd.nextLine()).equals("d");
		double dRatio=1;
		int roundAm=6;
		if (isDeg) {
			dRatio=180/Math.PI;
		}
		while (true) {
			System.out.println("Enter a number for me to take the inverse sine of:");
			double x=kybd.nextDouble();
			System.out.println(combComp(round(Arcsin(x,true)*dRatio,roundAm),round(Arcsin(x,false)*dRatio,roundAm))+"\n");
		}
	}
	public static double round(double num, int places) {
		int tens=(int) Math.pow(10, places);
		return (Double.valueOf(Math.round(num*tens)))/tens;
	}
	public static String combComp(double rp, double ip) {
		String plS="+";
		String si=" i";
		if (ip==0) {
			return String.valueOf(rp);
		}else if(rp==0) {
			return ip+si;
		}else if(isNeg(ip)) {
			plS="-";
			ip=ABS(ip);
		}
		return rp+" "+plS+" "+ip+si;
	}
	public static double Arcsin(double x, boolean isRP) {
		double res=0;
		double rp=0;
		double ip=0;
		if (ABS(x)>1) {
			double px=ABS(x);
			double im1=px+Math.sqrt((px*px)-1);
			double im2=0-(Math.log(im1));
			ip=im2;
			rp=Math.PI/2;
			if (isNeg(x)) {
				ip=0-ip;
				rp=0-rp;
			}
		}else {
			rp=Math.asin(x);
			ip=0;
		}
		if (isRP) {
			res=rp;
		}else {
			res=ip;
		}
		return res;
	}
	public static double ABS(double num) {
		if (isNeg(num)) {
			return 0-num;
		}else {
			return num;
		}
	}
	public static boolean isNeg(double num) {
		if (num<0) {
			return true;
		}else {
			return false;
		}
	}
}
