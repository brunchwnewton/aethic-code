import java.util.Scanner;
public class FindTheAjaxSlopeConstant {
	public static double attempt(double degree) {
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
		//System.out.println("The Ajax Function of "+degree+" is: "+((Math.round(Try*Math.pow(10, 14)))/(Math.pow(10, 14)))+"\nThe slope of the Ajax Function Curve at this point will be: "+(d1/d2)+"\n");
		return (d1/d2);
	}
	public static void main(String[] args) {
		Scanner kybd = new Scanner(System.in);
		double degree=0.5;
		int ph1=0;
		int ph2=0;
		int pow=1;
		double old=1;
		double old2=1;
		int ph3=0;
		while (1==1) {
			while (!(old2==degree)) {
				ph3=1;
				old2=degree;
				while (!(ph3==17)) {
					ph2=0;
					old=degree;
					while ((!(ph2==4))) {
						if ((attempt(degree-(Math.pow(10, (0-pow))))+attempt(degree))/2>(attempt(degree+(Math.pow(10, (0-pow))))+attempt(degree))/2) {
							degree=degree-((Math.pow(10, (0-pow)))/2);
						} else if ((attempt(degree-(Math.pow(10, (0-pow))))+attempt(degree))/2<(attempt(degree+(Math.pow(10, (0-pow))))+attempt(degree))/2) {
							degree=degree+((Math.pow(10, (0-pow)))/2);
						}
						ph2=ph2+1;
						System.out.println(degree);
					}
					if (old==degree) {
						pow=pow+1;
					}
					ph3=ph3+1;
				}
			}
		}
	}
}