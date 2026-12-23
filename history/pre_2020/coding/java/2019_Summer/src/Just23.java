import java.util.ArrayList;
import java.util.List;
public class Just23 {
	public static List pFactor(int num) {
		List l=new ArrayList();
		int cur=num;
		int ph1=2;
		while (cur>1) {
			for(ph1=2; (ph1<cur)&&(!(cur%ph1==0)); ph1+=1) {
			}
			l.add(ph1);
			cur=cur/ph1;
			
		}
		return l;
	}
	public static int bToi(boolean b) {
		if (b) {
			return 1;
		}else {
			return 0;
		}
	}
	public static boolean isAll23s(List l) {
		for (int i=0; i<l.size(); i++) {
			int current = (int) l.get(i);
			if (!((current==2)||(current==3))) {
				return false;
			}
		}
		return true;
	}
	public static int find23(int num, boolean isBef) {//if isBef is true, find the int before. if isBef is false, find the int after.
		int res=num;
		for (;(res>0)&&(!(isAll23s(pFactor(res))));res+=0-((2*bToi(isBef))-1)) {
		}
		return res;
	}
	public static String listToString(List l) {
		String res="";
		for (int i=0; i<l.size(); i++) {
			res=res+l.get(i)+"\n";
		}
		res=res.substring(0,res.length()-1);
		return res;
	}
	public static void main(String args[]) {
		int num=2;
		List l=new ArrayList();
		for (; num<=1000; num++) {
			if (isAll23s(pFactor(num))) {
				l.add(num);
			}
		}
		System.out.println(l);
		System.out.println(listToString(l));
	}
}