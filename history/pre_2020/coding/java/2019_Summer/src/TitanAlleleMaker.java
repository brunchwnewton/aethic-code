import java.util.ArrayList;
import java.util.Scanner;
public class TitanAlleleMaker {
	public static void main(String args[]) {
		char m1='.';
		char m2=m1;
		char f1=m1;
		char f2=m1;
		int wTimes=0;
		Scanner kybdS=new Scanner(System.in);
		while (!((letCheck(String.valueOf(m1)))&&(letCheck(String.valueOf(m2)))&&(letCheck(String.valueOf(f1)))&&(letCheck(String.valueOf(f2))))) {
			if (wTimes>0) {
				System.out.println("\nTRY AGAIN\n");
			}
			System.out.println("Enter the Mother's genotype:");
			String mother=kybdS.nextLine();
			System.out.println("Enter the Father's genotype:");
			String father=kybdS.nextLine();
			m1=mother.charAt(0);
			m2=mother.charAt(1);
			f1=father.charAt(0);
			f2=father.charAt(1);
			wTimes++;
		}
		boolean m1b=false;
		boolean m2b=false;
		boolean f1b=false;
		boolean f2b=false;
		if (m1==Character.toUpperCase(m1)) {
			m1b=true;
		}
		if (m2==Character.toUpperCase(m2)) {
			m2b=true;
		}
		if (f1==Character.toUpperCase(f1)) {
			f1b=true;
		}
		if (f2==Character.toUpperCase(f2)) {
			f2b=true;
		}
		boolean o1b=f1b;
		boolean o2b=m1b;
		if (Math.random()<0.5) {
			o1b = f2b;
		}
		if (Math.random()<0.5) {
			o2b = m2b;
		}
		int typ=0;
		if (o1b&&o2b) {
			typ=1;//Titan Homozygous Dominant
		}else if (o1b||o2b) {
			typ=2;//Titan Heterozygous
		}else {
			typ=3;//God
		}
		String print="Titan";
		if (typ==3) {
			print="God";
		}
		System.out.println("\nThe baby is a "+print);
		String blank=kybdS.nextLine();
		String print2="Homozygous";
		if (typ==2) {
			print2="Heterozygous";
		}
		String print3="Dominant";
		if (typ==3) {
			print3="Recessive";
		}
		char let=m1;
		double prob=Math.random()*4;
		if (prob>3) {
			let=m2;
		}else if (prob>2) {
			let=f1;
		}else if (prob>1) {
			let=f2;
		}
		char o1=Character.toLowerCase(let);
		char o2=Character.toLowerCase(let);
		if (o1b) {
			o1=Character.toUpperCase(let);
		}
		if (o2b) {
			o2=Character.toUpperCase(let);
		}
		String offspring=""+o1+o2;
		System.out.println("\""+offspring+"\"\t"+print2+" "+print3);
	}
	public static boolean letCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("a");
		l.add("b");
		l.add("c");
		l.add("d");
		l.add("e");
		l.add("f");
		l.add("g");
		l.add("h");
		l.add("i");
		l.add("j");
		l.add("k");
		l.add("l");
		l.add("m");
		l.add("n");
		l.add("o");
		l.add("p");
		l.add("q");
		l.add("r");
		l.add("s");
		l.add("t");
		l.add("u");
		l.add("v");
		l.add("w");
		l.add("x");
		l.add("y");
		l.add("z");
		return checkListFor(l,s,true);
	}
	public static String alc(String s) { // alc stands for "auto-lower-case"
		String res="";
		for (int i=0; i<s.length();i++) {
			res=res+(Character.toLowerCase(s.charAt(i)));
		}
		return res;
	}
	public static boolean checkListFor(ArrayList l, String find, boolean pos) {
		boolean res=false;
		for (int i=0; i<l.size();i++) {
			boolean resOn=(alc(find).equals(alc(String.valueOf(l.get(i)))));
			res=res||resOn;
		}
		if (!pos) {
			res=!(res);
		}
		return res;
	}
}