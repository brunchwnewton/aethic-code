import java.util.ArrayList;
public class QuadrantProb {
	public static boolean findSec(int typ) {
		boolean isSec=true;
		if (typ==1) {
			isSec=true;
		}else {
			boolean phB=true;//"Place Holder Boolean"
			ArrayList place1=new ArrayList();
			ArrayList place2=new ArrayList();
			int rPlace=(int) (Math.random()*4 + 1);//Phoenix Place
			int rPlace2=2;
			if ((rPlace==1)||(rPlace==2)) {
				rPlace2=1;
			}
			int previous=2;//Just an initialization - this value will be overwritten soon
			for (int i=0; i<typ-1; i++) {
				place1.add((int) (Math.random()*4 + 1));
				if ((((int) place1.get(i))==1)||(((int) place1.get(i))==2)) {
					place2.add(1);
				}else {
					place2.add(2);
				}
				if (i==0) {
					previous=(int) place2.get(i);
				}
				phB=phB&&(((int) place2.get(i))==previous);
			}
			isSec=phB&&(!(previous==rPlace2));
		}
		return isSec;
	}
	public static boolean findThi(int typ) {
		boolean isThi=false;
		
		ArrayList place1=new ArrayList();
		ArrayList place2=new ArrayList();
		int rPlace=(int) (Math.random()*4 + 1);//Phoenix Place
		int rPlace2=2;
		if ((rPlace==1)||(rPlace==2)) {
			rPlace2=1;
		}
		int previous=2;//Just an initialization - this value will be overwritten soon
		for (int i=0; i<typ; i++) {
			place1.add((int) (Math.random()*4 + 1));
			if ((((int) place1.get(i))==1)||(((int) place1.get(i))==2)) {
				place2.add(1);
			}else {
				place2.add(2);
			}
		}
		boolean phB=true;//"Place Holder Boolean"
		if (typ==3) {
			if ((int) place2.get(0)==(int) place2.get(2)) {
				if ((int) place1.get(0)==(int) place1.get(2)) {
					phB=false;
				}else {
					if ((int) place1.get(1)==(int) place1.get(2)) {
						phB=false;
					}else {
						phB=phB&&true;
					}
				}
			}else {
				phB=phB&&(!((int) place1.get(1)==(int) place1.get(2)));
			}
			isThi=phB;
		} else if (typ==4) {
			if ((int) place2.get(0)==(int) place2.get(3)) {
				if ((int) place1.get(0)==(int) place1.get(3)) {
					phB=false;
				}else {
					if ((((int) place2.get(1)!=(int) place2.get(3))&&((int) place1.get(0)==(int) place1.get(2)))||(((int) place2.get(2)!=(int) place2.get(3))&&((int) place1.get(0)==(int) place1.get(1)))||(((int) place1.get(0)==(int) place1.get(1))&&((int) place1.get(0)==(int) place1.get(2)))) {
						phB=phB&&true;
					}else {
						phB=false;
					}
				}
			}else {
				if (((int) place1.get(1)==(int) place1.get(3))||((int) place1.get(2)==(int) place1.get(3))) {
					phB=false;
				} else if (((int) place2.get(1)==(int) place2.get(3))^((int) place2.get(2)==(int) place2.get(3))) {
					if (((int) place1.get(1)==(int) place1.get(0))||((int) place1.get(2)==(int) place1.get(0))) {
						phB=phB&&true;
					}else {
						phB=false;
					}
				} else {
					phB=false;
				}
			}
			isThi=phB;
		}
		return isThi;
	}
	public static void main(String args[]) {
		int tot=0;
		int secs=0;
		while (tot<2000000000) {
			tot++;
			if (findThi(4)) {
				secs++;
			}
			System.out.println(100.0*secs/tot);
		}
	}
}