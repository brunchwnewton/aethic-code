import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class NiceNumber {
	public static boolean isNice(int num) {
		boolean isPrime=(!(isPrime(num)))||((num==2)||(num==3));
		return isPrime;
	}
	public static void main(String args[]) {
		Scanner kybd=new Scanner(System.in);
		
		System.out.println("Enter an integer below:");
		int num=kybd.nextInt();
		System.out.println(isBigCancel(num));
		//boolean isNice=isNice(num);
		//System.out.println(isNice);
	}
	public static boolean isPrime(int num) {
		return (int) (Factors(num)).get(0)==num;
	}
	public static String isBigCancel(int num) {
		int TwTh=0;
		List L=new ArrayList();
		List SingN=new ArrayList();
		L=Factors(num);
		int ph1=0;
		while (ph1<L.size()) {
			if (((int) L.get(ph1)==2)||((int) L.get(ph1)==3)) {
				TwTh+=1;
				L.remove(ph1);
			}else {
				ph1+=1;
			}
		}
		int Primes=0;
		int SingProd=1;
		ph1=0;
		while (ph1<L.size()) {
			Primes+=1;
			if (!(SingN.contains(L.get(ph1)))) {
				SingN.add(L.get(ph1));
				SingProd=SingProd*((int) L.get(ph1));
			}
			ph1+=1;
		}
		int max=MaxLi(SingN);
		double ave=Math.pow(SingProd*Primes*max*max, 0.25);
		return ""+TwTh+"\t"+Primes+"\t"+SingProd+"\t"+max+"\t"+ave+"\t"+Math.pow(3, TwTh);
	}
	public static int MaxLi(List L) {
		int ph1=0;
		int max=1;
		int cur=1;
		for (ph1=0; ph1<L.size(); ph1+=1) {
			cur=(int) L.get(ph1);
			if (cur>max) {
				max=cur;
			}
		}
		return max;
	}
	public static List Factors(int num) {
		List List1=new ArrayList();
		int cur=num;
		int ph1=2;
		while (cur>1) {
			for(ph1=2; (ph1<cur)&&(!(cur%ph1==0)); ph1+=1) {
			}
			List1.add(ph1);
			cur=cur/ph1;
		}
		return List1;
		
	}
}