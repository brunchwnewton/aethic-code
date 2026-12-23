import java.util.Scanner;
public class Quadratic {
	public static double function(double x, double a, double b, double c) {
		return a*Math.pow(x, 2) + b*x + c;
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter the value of a, the quadratic coeficcient:");
		double a=kybd.nextDouble();
		System.out.println("Enter the value of b, the linear coeficcient:");
		double b=kybd.nextDouble();
		System.out.println("Enter the value of c, the constant term:");
		double c=kybd.nextDouble();
		double disc=(Math.pow(b, 2))-(4*a*c);
		boolean i=(0>disc);
		double sqrtDisc=Math.pow((java.lang.Math.abs(disc)),0.5);
		double first=(0-b)/(2*a);
		double second=sqrtDisc/(2*a);
		String roots="";
		String r1="";
		String r2="";
		Double absr1=0.0;
		Double absr2=0.0;
		if (i) {
			roots=(String.valueOf(first))+" ± "+(String.valueOf(second)+" i");
			r1=(String.valueOf(first))+" + "+(String.valueOf(second)+" i");
			r2=(String.valueOf(first))+" - "+(String.valueOf(second)+" i");
			absr1=Math.pow(((Math.pow(first, 2))+(Math.pow(second, 2))), 0.5);
			absr2=absr1;
		}else {
			roots=(String.valueOf(first))+"±"+(String.valueOf(second));
			r1=String.valueOf(first+second);
			r2=String.valueOf(first-second);
			absr1=Double.valueOf(r1); // I know this isn't a real absolute value as denoted by the "abs", but hey, close enough
			absr2=Double.valueOf(r2); // Same deal here
		}
		double vx=first;
		double vy=function(first,a,b,c);
		String ad=String.valueOf(a);
		String bd=String.valueOf(b);
		String cd=String.valueOf(c);
		if (a==Double.valueOf(Math.round(a))) {
			ad=String.valueOf(Math.round(a));
		}
		if (b==Double.valueOf(Math.round(b))) {
			bd=String.valueOf(Math.round(b));
		}
		if (c==Double.valueOf(Math.round(c))) {
			cd=String.valueOf(Math.round(c));
		}
		String ap=" ";
		String bp=" + ";
		String cp=" + ";
		if (a<0) {
			ap=" -";
		}else if (a==0) {
			ap="";
		}
		if (b<0) {
			bp=" - ";
		}else if (b==0) {
			bp="";
		}
		if (c<0) {
			cp=" - ";
		}else if (c==0) {
			cp="";
		}
		String ac="";
		String bc="";
		String cc="";
		if (java.lang.Math.abs(a)>1||(java.lang.Math.abs(a)>0&&java.lang.Math.abs(a)<1)) {
			ac=String.valueOf(java.lang.Math.abs(a));
		}
		if (java.lang.Math.abs(b)>1||(java.lang.Math.abs(b)>0&&java.lang.Math.abs(b)<1)) {
			bc=String.valueOf(java.lang.Math.abs(b));
		}
		if (java.lang.Math.abs(c)>0) {
			cc=String.valueOf(java.lang.Math.abs(c));
		}
		String ax="x²";
		String bx="x";
		if (a==0) {
			ax="";
			if (b>0) {
				bp=" ";
			}else {
				bp=" -";
			}
		}
		if (b==0) {
			bx="";
			if (a==0) {
				bx="";
				cp="";
			}
		}
		System.out.println("y ="+ap+ac+ax+bp+bc+bx+cp+cc);
		if (a==0) {
			if (b==0) {
				System.out.println("The y value of your horizontal line will always be equal to: "+cd);
			}else {
				double lxint=(0-c)/b;
				String crease="creasing";
				if (b<1) {
					crease=" de"+crease;
				}else {
					crease="n in"+crease;
				}
				System.out.println("You will have a line with a slope of: "+bd+", a y intercept of: "+cd+", and an x intercept, or root, of: "+lxint+"\nYour line is a"+crease+" line, with a steepness angle of: "+Math.toDegrees(Math.atan(b))+" degrees");
				
			}
		}else {
			if (second==0) {
				System.out.println("Your double root is: "+r1);
			}else {
				if (absr1>absr2) {
					System.out.println("Your two roots are: "+r2+", and: "+r1);
				}else {
					System.out.println("Your two roots are: "+r1+", and: "+r2);
				}
			}
			System.out.println("The parabola will touch the y axis at the point: (0, "+cd+")\nThe vertex will be at the point: ("+vx+", "+vy+")");
			if (a<0) {
				System.out.println("Your equation graphs to a parabola that opens downward, like a gravity path parabola");
			}else {
				System.out.println("Your equation graphs to a parabola that opens upward");
			}
		}
		
	}
}