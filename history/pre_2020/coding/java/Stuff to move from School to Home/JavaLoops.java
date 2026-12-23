import java.util.Scanner;
public class JavaLoops {
	public static void main(String args[]) {
		Scanner kybd= new Scanner(System.in);
		int num=0;
		while (!(num>0)) {
			System.out.println("How many numbers would you like to take the average of?");
			num=kybd.nextInt();
		}
		
		double sum=0;
		System.out.println("");
		for(int count=1; !(count>num); count+=1) {
			
			System.out.println("Enter a number("+ifLast(count,num)+"):");
			sum+=kybd.nextDouble();
		}
		System.out.println("The average of the numbers you entered is: "+(sum/(num*1.0)));
	}
	public static String ifLast(int on, int tot) {
		if (on==tot&&(!(on==1))) {
			return "Final";
		}else {
			return ""+on;
		}
	}
}