import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class NumberLikeability {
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
	public static int numScore(int num) {
		List l = pFactor(num);
		List nots= new ArrayList();
		List rights= new ArrayList();
		for (int i=0; i<l.size(); i++) {
			int on=(int) l.get(i);
			if (((on)==2)||((on)==3)) {
				rights.add(on);
			}else {
				nots.add(on);
			}
		}
		
		int score=0;
		for (int i=0; i<nots.size(); i++) {
			score+=primeOrder((int) nots.get(i));
		}
		return score;
	}
	public static int primeOrder(int num) {
		int res=0;
		for (int i=5; i<=num; i++) {
			if (isPrime(i)) {
				res++;
			}
		}
		return res;
	}
	public static boolean isPrime(int num) {
		return ((pFactor(num)).size()==1);
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter your integer");
		int num=kybd.nextInt();
		int before=find23(num,true);
		int after=find23(num,false);
		int score=numScore(num);
		System.out.println(before+"\t\t"+after+"\n\nLIKEABILITY SCORE = "+score);
	}
}