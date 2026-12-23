public class ThreeDoors {
	public static void main(String args[]) {
		int numOf=3;
		int wins1=1;
		int wins2=1;
		while (1==1) {
			int correct= (int)(Math.random() * numOf + 1);
			int try1= (int)(Math.random() * numOf + 1);
			int try2=0;
			if (try1==correct) {
				while (!(try2==try1)) {
					try2= (int)(Math.random() * numOf + 1);
				}
				wins1=wins1+1;
			}else {
				try2=correct;
				wins2=wins2+1;
			}
			double ratio=Double.valueOf(wins2)/Double.valueOf(wins1);
			System.out.println(ratio);
		}
	}
}