import java.util.ArrayList;
import java.util.List;
//THIS PROGRAM WAS MADE IN AUTUMN 2019
public class PrimeList {
	public static void main(String [] args) {
		int tot=7500;
		int start=7502;
		for (int i=start; i<start+tot; i++) {
			if (pFactor(i).size()==1) {
				System.out.println(i);
			}
		}
	}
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
}
