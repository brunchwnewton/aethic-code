import java.util.ArrayList;
import java.util.List;

public class PrimeHaterNumbers {
	public static void main(String args[]) {
		System.out.println(PHNs(12,false,false,false));
	}
	public static int findPHN(int bound) {
		List PrimesArc=new ArrayList();
		List PrimesOn=new ArrayList();
		PrimesArc=PrimesFromTo(0,bound);
		int max=0;
		int maxN=0;
		int curCount=0;
		for (int i=1;i<=bound;i++) {
			curCount=0;
			for (int j=0;j<PrimesArc.size();j++) {
				if (isPrime(i+((int) (PrimesArc.get(j))))) {
					curCount++;
					
				}
				//System.out.println(i+"\t"+j+"\t"+curCount+"\t"+(int) (PrimesArc.get(j)));
			}
			if (curCount>max) {
				max=curCount;
				maxN=i;
			}
		}
		return maxN;
	}
	public static boolean isPrime(int num) {
		return Factors(num).size()==1;
	}
	public static List PrimesFromTo(int start, int upTo) {
		if (start<2) {
			start=2;
		}
		List result=new ArrayList();
		for (int i=start;i<=upTo;i++) {
			if (isPrime(i)) {
				result.add(i);
			}
		}
		return result;
	}
	public static String PHNs(int upTo, boolean isLastMode, boolean isWaitEnd, boolean isFinite) {
		List l=new ArrayList();
		int last=-12;
		int on=-12;
		if (!isFinite) {
			upTo=2;
		}
		for (int i=2;i<=upTo;i++) {
			on=findPHN(i);
			if (isLastMode) {
				if (!(on==last)) {
					l.add(on);
					if (!isWaitEnd) {
						System.out.println(on);
					}
					
				}
			}else {
				if (!(l.contains(on))) {
					l.add(on);
					if (!isWaitEnd) {
						System.out.println(on);
					}
				}
			}
			
			if ((!isWaitEnd)&&(!(i==2))) {
				System.out.print("----------------\n");
				System.out.println(Lines(l)+"\n"+i);
			}
			
			last=on;
			if (!isFinite) {
				upTo++;
			}
		}
		if (isWaitEnd) {
			return Lines(l);
		}else {
			return "";
		}
		
	}
	public static String Lines(List l) {
		String res="";
		for (int i=0;i<l.size();i++) {
			res=res+(l.get(i))+"\n";
		}
		res=res.substring(0,res.length()-1);
		return res;
	}
	public static List Factors(int num1) {
		List List1=new ArrayList();
		int cur=num1;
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