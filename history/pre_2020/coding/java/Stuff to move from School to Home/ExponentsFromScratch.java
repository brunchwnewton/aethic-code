
public class ExponentsFromScratch {

	public static void main(String[] args) {
		System.out.println(pow(2,2.5));
	}
	public static double sqrt(double num) {
		int times=1000;
		double on=1;
		for (int i=0; i<times; i++) {
			double bord = num/on;//"Border"
			on=(bord+on)/2;
		}
		return on;
	}
	public static int floor(double num) {
		return (int) Math.floor(num);
	}
	public static double pow(double a, double b) {
		double res=1;
		for (int i=0; i<floor(b); i++) {
			res*=a;
		}
		double exOn=b-floor(b);
		for (int i=1; i<=1000; i++) {
			exOn*=2;
			if ((exOn)>=1) {
				double ph1=a;
				for (int j=0; j<i; j++) {
					ph1=sqrt(ph1);
				}
				res*=ph1;
			}
			exOn=exOn-floor(exOn);
		}
		return res;
	}
}
