public class TheAjaxFunctionBetweenList {
	public static void main(String[] args) {
		String totalRes="";
		double from=0;
		double to=1;
		int times = 46;
		double degree=from;
		for (;degree<to;degree+=(to/times)) {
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
			double resOn = ((Math.round(Try*Math.pow(10, 14)))/(Math.pow(10, 14)));
			totalRes=resOn+"\n"+totalRes;
		}
		System.out.println(totalRes);
	}
}