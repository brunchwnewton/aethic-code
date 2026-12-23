import java.util.Scanner;
public class Jax {
	public static double conv(double s, String sun, int ret) {
		double k=0;
		if (sun.equals("c")) {
			k=s+273.15;
		}else if (sun.equals("f")) {
			k=((s-32)*(5.0/9.0))+273.15;
		}else if (sun.equals("k")) {
			k=s;
		}else if (sun.equals("j")) {
			k=((s+1966.68)*5)/36.0;
		}else {//this one is z
			k=(s*5)/36.0;
		}
		double c=k-273.15;
		double f=((c*9)/(5.0))+32;
		double z=(k*36)/(5.0);
		double j=z-1966.68;
		if (ret==1) {
			return c;
		}else if (ret==2) {
			return f;
		}else if (ret==3) {
			return k;
		}else if (ret==4) {
			return j;
		}else {
			return z;
		}
	}
	public static double round(double x) {
		return Double.valueOf(Math.round(x*100))/100;
	}
	public static void main(String args[]) {
		Scanner kybd= new Scanner(System.in);
		System.out.println("Enter your number below:");
		double s = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the internet to fix a problem I was having
		    s = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		System.out.println("Enter the first letter of the scale that your number corresponds with, below:");
		String sun=kybd.nextLine();
		if (sun.equals("")) {
			sun="c";
		}
		sun=String.valueOf(sun.charAt(0));
		System.out.println(round(conv(s,sun,1))+" degrees Celcius\n"+round(conv(s,sun,2))+" degrees Fahrenheit\n"+round(conv(s,sun,3))+" Kelvin\n"+round(conv(s,sun,4))+" degrees Jax\n"+round(conv(s,sun,5))+" Zax");
	}
}