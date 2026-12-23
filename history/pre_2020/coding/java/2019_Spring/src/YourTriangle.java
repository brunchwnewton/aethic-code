import java.util.Scanner;
public class YourTriangle {
	public static void main(String args[]) {
		while (1==1) {
			AskTriangle();
			System.out.println("\n\n");
		}
	}
	public static void AskTriangle() {
		Scanner kybd = new Scanner(System.in);
		System.out.println("In the following lines, you are going to enter either a side, or an angle of a triangle.\nEnter a number:");
		double in1=kybd.nextDouble();
		
		System.out.println("Is that a side, (s), or an angle, (a)?");
		String in1T = (kybd.next());
	    boolean is1A = (in1T.equals("a"))||(in1T.equals("A"))||(in1T.equals("angle"))||(in1T.equals("Angle"));		
		System.out.println("Enter a number:");
		double in2 =kybd.nextDouble();
		System.out.println("Is that a side, (s), or an angle, (a)?");
		String in2T = (kybd.next());
		boolean is2A = (in2T.equals("a"))||(in2T.equals("A"))||(in2T.equals("angle"))||(in2T.equals("Angle"));
		System.out.println("Enter a number:");
		double in3 = kybd.nextDouble();
		System.out.println("Is that a side, (s), or an angle, (a)?");
		String in3T = (kybd.next());
		boolean is3A = (in3T.equals("a"))||(in3T.equals("A"))||(in3T.equals("angle"))||(in3T.equals("Angle"));
		boolean vers=true;
		if (check9(Tri(in1,is1A,in2,is2A,in3,is3A,11,vers))!=0) {
			if (check9(Tri(in1,is1A,in2,is2A,in3,is3A,14,vers))==0) {
				System.out.println("Hey, genius! You can't just enter three angles if you expect to get side lengths! This time, enter whatever SIDE is oppisite the first angle you entered:");
				in3 = kybd.nextDouble();
				is3A = false;
			}
			for (int i=0; i<((int) (Math.round(check9(Tri(in1,is1A,in2,is2A,in3,is3A,11,vers)))));i++) {
				if (Tri(in1,is1A,in2,is2A,in3,is3A,11,vers)==2) {
					if (vers) {
						System.out.println("\tFOR YOUR FIRST TRIANGLE:");
					}else {
						System.out.println("\n\n\tFOR YOUR SECOND TRIANGLE:");
					}
				}
				System.out.println("Your triangle has side lengths of: "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,1,vers))+", "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,2,vers))+", and "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,3,vers))+"\nIt will have angles measuring "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,4,vers))+", "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,5,vers))+", and "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,6,vers))+" degrees\nThe altitudes will have measures of "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,15,vers))+", "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,16,vers))+", and "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,17,vers)));
				System.out.println("The area will be "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,7,vers))+", the perimeter will be "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,8,vers))+", the inradius will be "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,9,vers))+", and the circumradius will be "+check9(Tri(in1,is1A,in2,is2A,in3,is3A,10,vers)));
				System.out.println("It is "+convertType(check9(Tri(in1,is1A,in2,is2A,in3,is3A,12,vers)),true)+" and "+convertType(check9(Tri(in1,is1A,in2,is2A,in3,is3A,13,vers)),false));
				vers=false;
			}
		}else {
			System.out.println("Sorry, but this triangle is impossible :-(");
		}
		
	}
	public static double Tri(double in1, boolean is1A, double in2, boolean is2A, double in3, boolean is3A, int ord, boolean isSol1) {//ord: 1=side a, 2=side b, 3=side c, 4=ang A, 5=ang B, 6=ang C, 7=area, 8=perimeter, 9=inradius, 10=circumradius, 11=possibility? (1=true, 0=false, 2=two solutions), 12=type side lengths (1=equ, 2=isosc, 3=scal), 13=type angles (1=acute, 2=right, 3=obtuse), 14=any sides given? (1==true, 0==false), 15=altitude A, 16=altitude B, 17=altitude C
		int LawNum=FindLawNum(is1A,is2A,is3A);
		double a=-1;//Just make sure you remember to label them clockwise!
		double b=-1;
		double c=-1;
		double A=-1;
		double B=-1;
		double C=-1;
		
		double a2=-1;
		double b2=-1;
		double c2=-1;
		double A2=-1;
		double B2=-1;
		double C2=-1;
		
		boolean is2s=false;
		boolean sGiven=true;
		boolean isPos=true;
		if (LawNum==1) {
			if (!is1A) {
				a=in1;
				C=in2;
				A=in3;
				
				c=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(C));
				B=180-(C+A);
				b=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(B));
			}else if (!is2A) {
				a=in2;
				B=in1;
				C=in3;
				
				A=180-(B+C);
				c=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(C));
				b=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(B));
			}else {
				a=in3;
				B=in2;
				A=in1;
				
				C=180-(B+A);
				c=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(C));
				b=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(B));
			}
			
			
		}else if (LawNum==2) {
			a=in1;
			if (is2A) {
				C=in2;
				b=in3;
				c=Math.pow((a*a+b*b-(2*a*b*Math.cos(Math.toRadians(C)))), 0.5);
			}else {
				b=in2;
				c=in3;
				C=Math.toDegrees(Math.acos((a*a+b*b-c*c)/(2*a*b)));
			}
			A=Math.toDegrees(Math.asin(a*((Math.sin(Math.toRadians(C)))/(c))));
			B=180-(A+C);
			
		}else if (LawNum==3) {
			if (is1A) {
				B=in1;
				a=in2;
				b=in3;
				
				B2=B;
				a2=a;
				b2=b;
				
				if (b<(a*Math.sin(Math.toRadians(B)))) {
					isPos=isPos&&false;
				}else {
					A=Math.toDegrees(Math.asin(a*(Math.sin(Math.toRadians(B))/b)));
					C=180-(A+B);
					c=Math.sin(Math.toRadians(C))/(Math.sin(Math.toRadians(B))/b);
					
					if ((b>(a*Math.sin(Math.toRadians(B))))&&(b<a)) {
						A2=180-A;
						C2=180-(A2+B2);
						c2=Math.sin(Math.toRadians(C2))/(Math.sin(Math.toRadians(B2))/b2);
						is2s=true;
					}else {
						A2=A;
						C2=C;
						c2=c;
					}
				}
			}else {
				a=in1;
				b=in2;
				A=in3;
				
				a2=a;
				b2=b;
				A2=A;
				
				if (ord==1) {
					
				}
				
				if (a<(b*Math.sin(Math.toRadians(A)))) {
					isPos=isPos&&false;
				}else {
					B=Math.toDegrees(Math.asin(b*(Math.sin(Math.toRadians(A))/a)));
					C=180-(A+B);
					c=Math.sin(Math.toRadians(C))/(Math.sin(Math.toRadians(A))/a);
					
					if ((a>(b*Math.sin(Math.toRadians(A))))&&(a<b)) {
						B2=180-B;
						C2=180-(A2+B2);
						c2=Math.sin(Math.toRadians(C2))/(Math.sin(Math.toRadians(A2))/a2);
						is2s=true;
					}else {
						B2=B;
						C2=C;
						c2=c;
					}
				}
			}
			
		}else {
			A=in1;
			B=in2;
			C=in3;
			sGiven=false;
			if (A+B+C!=180) {
				isPos=isPos&&false;
			}	
			C=180-(A+B);
			a=1;
			b=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(B));
			c=(a/Math.sin(Math.toRadians(A)))*Math.sin(Math.toRadians(C));
		}
		
		if (!isSol1) {
			a=a2;
			b=b2;
			c=c2;
			A=A2;
			B=B2;
			C=C2;
		}
		double sp=(a+b+c)/2;
		double sqArea=sp*(sp-a)*(sp-b)*(sp-c);
		if (!(sqArea>0)) {
			return 0;
		}
		double area=Math.sqrt(sqArea);
		if (ord==1) {
			return a;
		}else if (ord==2) {
			return b;
		}else if (ord==3) {
			return c;
		}else if (ord==4) {
			return A;
		}else if (ord==5) {
			return B;
		}else if (ord==6) {
			return C;
		}else if (ord==7) {
			return area;
		}else if (ord==8) {
			return sp*2;
		}else if (ord==9) {
			return area/sp;
		}else if (ord==10) {
			return (a*b*c)/Math.pow((a+b+c)*(b+c-a)*(c+a-b)*(a+b-c), 0.5);
		}else if (ord==11) {
			if (isPos) {
				if (is2s==false) {
					return 1;
				}else {
					return 2;
				}
			}else {
				return 0;
			}
		}else if (ord==12) {
			if ((a==b)&&(a==c)) {
				return 1;
			}else if ((a==b)||(b==c)||(a==c)) {
				return 2;
			}else {
				return 3;
			}
		}else if (ord==13) {
			if ((A>90)||(B>90)||(C>90)) {
				return 3;
			}else if ((A==90)||(B==90)||(C==90)) {
				return 2;
			}else {
				return 1;
			}
		}else if (ord==14) {
			if (sGiven) {
				return 1;
			}else {
				return 0;
			}
		}else if (ord==15) {
			return 2*area/a;
		}else if (ord==16) {
			return 2*area/b;
		}else if (ord==17) {
			return 2*area/c;
		}else {
			return 0;
		}
	}
	public static int FindLawNum(boolean b1, boolean b2, boolean b3) {
		int res=0;
		boolean swap=b1;
		for (int count=1; !(count>2); count++) {
			if ((b1&&b2&&(!b3))||(b1&&(!b2)&&(b3))) {
				res=1;
			}else if ((!b1)&&(!b2)&&(b3)) {
				res=3;
			}else if(b1&&b2&&b3) {
				res=4;
			}else if (((!b1)&&(!b2)&&(!b3))||((!b1)&&(b2)&&(!b3))){
				res=2;
			}
			swap=b1;
			b1=b3;
			b3=swap;
		}
		return res;//res 1 = law of sines, res 2 = law of cosines, res 3 = ssa (a law of sines subsection), res 4 = only angles given
	}
	public static String convertType(double type, boolean isL) {
		if (isL) {
			if (type==1) {
				return "Equilateral";
			}else if (type==2) {
				return "Isosceles";
			}else {
				return "Scalene";
			}
		}else {
			if (type==1) {
				return "Acute";
			}else if (type==2) {
				return "Right";
			}else {
				return "Obtuse";
			}
		}
	}
	public static double check9(double num) {//To Ajax - copy and paste this to other projects, if need be!
		int PowerTo=5;
		return ((int) Math.round(Math.pow(10, PowerTo)*num))/(Math.pow(10, PowerTo));
	}
}