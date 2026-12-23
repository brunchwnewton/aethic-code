import java.util.ArrayList;
import java.util.List;
public class NiceNumbersSums {
//THIS WAS MADE IN AUTUMN 2019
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
		int times=20000;
		List l=new ArrayList();//The actual nice numbers
		l.add(1);
		for (; num<=times; num++) {
			if (isAll23s(pFactor(num))) {
				l.add(num);
			}
		}
		List l2=new ArrayList();//The possible sums of the nice numbers not in order
		for (int i=0; i<l.size(); i++) {
			for (int j=0; j<l.size(); j++) {
				int on=((int) l.get(i))+((int) l.get(j));
				if (!(l2.contains(on))) {
					l2.add(on);
				}
			}
		}
		List l3=new ArrayList();//The possible sums of the nice numbers from least to greatest
		int place=0;
		for (int i=0; i<l2.size(); i++) {
			int on=(int) l2.get(i);
			place=0;
			if (i>0) {
				while ((place<l3.size())&&(((int) l3.get(place))<on)) {
					place++;
				}
				if (place<l3.size()) {
					l3.add(place,on);
				}else {
					l3.add(on);
				}
			}else {
				l3.add(on);
			}
		}
		List l4=new ArrayList();//The sequence of numbers that cannot be written as a sum of nice numbers
		for (int i=1; i<=(int) (l.get(l.size()-1)); i++) {
			if (!(l3.contains(i))) {
				l4.add(i);
			}
		}
		List l5=new ArrayList();//The difference from the "Not Nice Sums" to the next Nice Number
		for (int i=0; i<l4.size(); i++) {
			int on = (int) l4.get(i);
			l5.add(find23(on,false)-on);
		}
		List l6=new ArrayList();//Every Nice Number that's 1 greater than a Not Nice Sum
		for (int i=0; i<l4.size(); i++) {
			int on1 = (int) l4.get(i);
			int on2 = (int) l5.get(i);
			if (on2==1) {
				l6.add(on1+on2);
			}
		}
		double sum=0;
		for (int i=0; i<l6.size(); i++) {
			sum+=1/Double.valueOf((int) l6.get(i));
		}
		System.out.println(listToString(l6));
	}
}