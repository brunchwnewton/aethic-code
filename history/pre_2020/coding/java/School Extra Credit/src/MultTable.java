import java.util.Scanner;
public class MultTable {
	public static void main(String args[]) {
		Scanner kybd=new Scanner(System.in);
		System.out.println("Enter the dimensions for your miltiplicatin table below:");
		int dim=kybd.nextInt();
		Table(dim);
	}
	public static void Table(int dim) {
		String row="";
		for (int ph1=1; !(ph1>dim); ph1++) {
			row="";
			for (int ph2=1; !(ph2>dim); ph2++) {
				row=row+(ph1*ph2)+"\t";
			}
			row=row.substring(0,row.length()-1);
			System.out.println(row);
		}
	}
}