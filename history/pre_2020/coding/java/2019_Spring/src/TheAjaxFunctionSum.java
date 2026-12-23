import java.util.Scanner;
public class TheAjaxFunctionSum {
	public static double Ajax(double degree, boolean isY) {
		double Try=2;
		double degUse=degree;
		if (degree<1) {
			degUse=Math.pow(degUse, -1);
		}
		int ph2=0;
		int pow=1;
		double old=1;
		double old2=1;
		int ph3=0;
		while (!(old2==Try)) {
			ph3=1;
			old2=Try;
			while (!(Double.valueOf(ph3)==(Math.round((17*Math.pow(Try, 0.75)))))) {
				ph2=0;
				old=Try;
				while ((!(ph2==4))) {
					if ((((Try)+(Math.pow(Try, (0-degUse))))>2)) {
						Try=Try-Math.pow(10, (0-pow));
					}else{
						Try=Try+Math.pow(10, (0-pow));
					}
					ph2=ph2+1;
				}
				if (old==Try) {
					pow=pow+1;
				}
				ph3=ph3+1;
			}
		}
		if (degree==1) {
			Try=1;
		}
		if (!(degUse==degree)) {
			Try=Math.pow(Try, (0-degUse));
		}
		double d1=Try*java.lang.Math.log(Try);
		double d2=(0-degree)+(Math.pow(Try, (1+degree)));
		double slope=d1/d2;
		if (degree==0) {
			slope=0;
		}else if (Math.abs(degree-1)<0) {
			slope=1;
		}
		if (isY) {
			return Try;
		}else {
			return slope;
		}
	}
	public static void RunAjax() {
		Scanner kybd = new Scanner(System.in);
		while (1==1) {
			double degree=1001;
			while (degree>1000) {
				System.out.println("Enter a degree for your sequence under that is a thousand or under. (2=Fibonacci, 3=Tribonacci, and so on):");
				degree=kybd.nextDouble();
			}
			double Try=Ajax(degree,true);
			double slope=Ajax(degree,false);
			if (degree<0) {
				System.out.println("The number you entered, "+degree+", is outside the domain for the Ajax Function, meaning there is no result for it\n");
			}else {
				System.out.println("The Ajax Function of "+degree+" is: "+((Math.round(Try*Math.pow(10, 14)))/(Math.pow(10, 14)))+"\nThe slope of the Ajax Function Curve at this point will be: "+slope+"\n");
			}
		}
	}
	public static void main(String[] args) {
		Scanner kybd=new Scanner(System.in);
		int to=-10;
		while (to<=0) {
			System.out.println("Enter how far you want it to be summed to:");
			to=kybd.nextInt();
		}
		double sum=SumAjax(to,false);
		System.out.println(sum);
	}
	public static double SumAjax(double to, boolean isStop) {
		int degree=1;
		double on=1;
		double sum=2;
		if (isStop) {
			for (;degree<=to;degree++) {
				on=2-Ajax(degree,true);
				sum+=on;
			}
		}else {
			for (;true;degree++) {
				on=2-Ajax(degree,true);
				sum+=on;
				System.out.println(sum+"\t"+degree);
			}
		}
		
		return sum;
	}
}