import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
public class SimplifyFraction {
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
		for (ph2=0; ph2<AmountList2; ph2+=1) {
			for (ph1=0; (ph1<AmountList1)&&(ph2<AmountList2);) {
				//System.out.println(List1+"\t"+List2+"\t"+ph1+"\t"+ph2);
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
	public static void main(String args[]) {
		//System.out.println(GCF(144,192));
		Scanner kybd = new Scanner(System.in);
		while (1==1) {
			int num=0;
			while (!(num>0)) {
				System.out.println("Enter the NUMERATOR:");
				num=kybd.nextInt();
			}
			int den=0;
			while (!(den>0)) {
				System.out.println("Now, enter the DENOMINATOR:");
				den=kybd.nextInt();
			}
			System.out.println("\t"+(num/GCF(num,den))+"/"+(den/GCF(num,den))+"\n");
		}
		
	}
}