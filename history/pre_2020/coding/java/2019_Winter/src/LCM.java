import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class LCM {
	public static int GCF(int num1, int num2) {
		List List1=new ArrayList();
		List List2=new ArrayList();
		int cur=num1;
		int ph1=2;
		while (cur>1) {
			for(ph1=2; (ph1<cur)&&(!(cur%ph1==0)); ph1+=1) {
			}
			List1.add(ph1);
			cur=cur/ph1;
			
		}
		cur=num2;
		while (cur>1) {
			for(ph1=2; (ph1<cur)&&(!(cur%ph1==0)); ph1+=1) {
			}
			List2.add(ph1);
			cur=cur/ph1;
		}
		int AmountList1=List1.size();
		int AmountList2=List2.size();
		int ph2=0;
		int GCF=1;
		for (ph2=0; ph2<AmountList2;ph2+=1) {
			for (ph1=0; ph1<AmountList1;) {
				
				if ((List1.get(ph1)).equals(List2.get(ph2))) {
					GCF=GCF*((int) List1.get(ph1));
					List1.remove(ph1);
					AmountList1=AmountList1-1;
					List2.remove(ph2);
					AmountList2=AmountList2-1;
				}else {
					ph1++;
				}
			}
		}
		return GCF;
	}
	public static int LCM(int num1, int num2) {
		return (num1*num2)/(GCF(num1,num2));
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		int num1=0;
		while (!(num1>0)) {
			System.out.println("Enter a positive integer:");
			num1=kybd.nextInt();
		}
		int num2=0;
		while (!(num2>0)) {
			System.out.println("Enter another positive integer:");
			num2=kybd.nextInt();
		}
		System.out.println("The LEAST COMMON MULTIPLE of "+num1+" and "+num2+" is: "+LCM(num1,num2));
	}
}