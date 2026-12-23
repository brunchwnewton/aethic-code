import java.util.Scanner;

public class RunnerPrintDate {
	public static final Scanner CONSOLE = new Scanner(System.in);
	public static final Scanner CONSOLE_S = new Scanner(System.in);
	public static void main(String[] args) {
		System.out.print("Day: ");
		int day=CONSOLE.nextInt();
		System.out.print("Month: ");
		String monS=CONSOLE_S.nextLine();
		System.out.print("Year: ");
		int yrIn=CONSOLE.nextInt();
		int yr=yrIn;
		System.out.print("BCE/CE (Optional): ");
		String eraS=CONSOLE_S.nextLine();
		boolean isCE=Date.ceCheck(eraS);
		if (!(isCE)) {
			yr=1-yrIn;
		}
		
		Date date = new Date(day,monS,yr,isCE);
		date.setIsTime(false);
		date.setFormality(true);
		System.out.println();
		System.out.println(date);
	}
}
