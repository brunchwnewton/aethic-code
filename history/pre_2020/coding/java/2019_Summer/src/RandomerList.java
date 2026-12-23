import java.util.Scanner;
import java.util.ArrayList;
public class RandomerList {
	public static void main(String args[]) {
		Scanner kybdS=new Scanner(System.in);
		Scanner kybd=new Scanner(System.in);
		char betweener=',';
		System.out.println("Enter values, seperated by "+betweener+"'s");
		String input=kybdS.nextLine();
		ArrayList l=sToL(input,betweener);
		l=randomL(l);
		System.out.println("You have "+l.size()+" items in your list. How many columns do you want?");
		int columns=kybd.nextInt();
		String res=tabList(l,columns);
		System.out.println(res);
	}
	public static String tabList(ArrayList l, int columns) {
		ArrayList l2=l;
		String res="";
		String row="";
		for (int i=1; (l2.size()>0); i++) {
			row="";
			
			if (l2.size()>=columns) {
				for (int j=0; j<columns; j++) {
					row=row+l2.get(0)+"\t\t";
					l2.remove(0);
				}
			}else {
				for (;0<l2.size();) {
					row=row+l2.get(0)+"\t\t";
					l2.remove(0);
				}
			}
			row=row.substring(0,row.length()-1);
			res=res+"\n"+row;
			System.out.println(l2);
		}
		res=res.substring(0,res.length()-1);
		return res;
	}
	public static ArrayList randomL(ArrayList l) {
		ArrayList l2=l;
		ArrayList res=new ArrayList();
		int rand=0;
		int rand2=0;
		while (l2.size()>0) {
			rand=(int) (Math.random()*(l2.size()-1));
			rand2=(int) (Math.random()*(res.size()-1));
			res.add(rand2,l2.get(rand));
			l2.remove(rand);
		}
		return res;
	}
	public static ArrayList sToL(String input, char betweener) {
		ArrayList res=new ArrayList();
		String on="";
		for (int i=0;i<input.length();i++) {
			if ((input.charAt(i)==betweener)||(i+1==input.length())) {
				if (i+1==input.length()) {
					on=on+(input.charAt(i));
				}
				res.add(on);
				on="";
			}else {
				on=on+(input.charAt(i));
			}
		}
		return res;
	}
}