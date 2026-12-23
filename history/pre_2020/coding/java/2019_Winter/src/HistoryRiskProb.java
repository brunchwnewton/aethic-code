public class HistoryRiskProb {
	public static void main(String args[]) {
		int total=0;
		int ofW=0;
		while (1==1) {
			total=total+1;
			if (dice()) {
				ofW=ofW+1;
			}
			System.out.println((100.0*ofW)/total);
		}
	}
	public static boolean dice() {
		int ofS=0;
		int ph1=0;
		int offense1=0;
		int offense2=0;
		int defense=0;
		while (ph1<3) {
			defense=(int)(Math.random() * 6 + 1);
			offense1=(int)(Math.random() * 6 + 1);
			offense2=(int)(Math.random() * 6 + 1);
			if ((offense1>defense)||(offense2>defense)) {
				ofS=ofS+1;
			}
			ph1=ph1+1;
		}
		return ((2*ofS)>ph1);
	}
}