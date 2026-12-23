import java.util.Scanner;
public class AntonFunction {
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		while (1==1) {
			System.out.println("Enter the number you want me to take the Anton Function of:");
			double inp=kybd.nextDouble();
			double res=2;
			double pow=1;
			int ph2=0;
			double old=1;
			double old2=1;
			int ph3=0;
			while (!(old2==res)) {
				ph3=1;
				old2=res;
				while (!(Double.valueOf(ph3)==(Math.round((17*Math.pow(res, 0.75)))))) {
					ph2=0;
					old=res;
					while ((!(ph2==4))) {
						if (Math.pow(res, res)>inp) {
							res=res-Math.pow(10, (0-pow));
						}else {
							res=res+Math.pow(10, (0-pow));
						}
						ph2=ph2+1;
					}
					if (old==res) {
						pow=pow+1;
					}
					ph3=ph3+1;
				}
			}
			System.out.println("The Anton Function of "+inp+" is: "+String.valueOf(res)+"\n");
		}
	}
}