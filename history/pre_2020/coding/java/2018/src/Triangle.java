import java.util.Scanner;
public class Triangle {
	public static double Rad2Deg(double Rad) {
		return 180*(Rad/Math.PI);
	}
	public static String Tri(double a, double b, double c, double typ) {
		//typ values - 1=exist - 0=information
		double semper=(a+b+c)/2;
		double area=Math.pow((semper*(semper-a)*(semper-b)*(semper-c)), 0.5);
		boolean exist=area>0;
		if (typ==1) {
			if (exist) {
				return "1";//TRUE
			}else {
				return "0";//FALSE
			}
		}
		double hAtC=(2*area)/c;
		double angA=Rad2Deg(java.lang.Math.asin(hAtC/b));
		double angB=Rad2Deg(java.lang.Math.asin(hAtC/a));
		double angC=(180-(angA+angB));
		double cirRad=(a*b*c)/Math.pow((a+b+c)*(b+c-a)*(c+a-b)*(a+b-c), 0.5);
		exist=exist&&(a>0)&&(b>0)&&(c>0);
		String type1="";
		String type2="";
		if (exist) {
			if (angA==90||(angB==90||angC==90)) {
				type2="right";
			} else if (angA>90||(angB>90||angC>90)) {
				type2="obtuse";
			} else {
				type2="acute";
			}
			if (!(a==b||(b==c||a==c))) {
				type1="scalene";
			}else if (a==b&&b==c) {
				type1="equilateral";
			}else {
				type1="isosceles";
			}
			return ("Your triangle will have a perimeter of: "+semper*2+", and an area of: "+area+"\nThe angles of your triangle will be: "+angA+", "+angB+", and "+angC+"\nThe inradius of your triangle is: "+(area/semper)+", and the circumradius of your triangle is: "+cirRad+"\nYour triangle is "+type1+" and "+type2);
		}else{
			return ("Sorry, but this triangle isn't possible!");
		}
	}
	public static void main(String args[]){
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter the value of your first side:");
		double a=kybd.nextDouble();
		System.out.println("Enter the value of your second side:");
		double b=kybd.nextDouble();
		System.out.println("Enter the value of your third side:");
		double c=kybd.nextDouble();
		System.out.println(Tri(a,b,c,0));
	}
}