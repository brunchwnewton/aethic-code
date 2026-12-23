import java.util.Scanner;
public class RunnerOlympianToGreg {
	public static final Scanner CONSOLE = new Scanner(System.in);
	public static void main(String[] args) {
		System.out.println("\"Second\"");
		double olSec=CONSOLE.nextDouble();
		System.out.println("\"Minute\"");
		int olMin=CONSOLE.nextInt();
		System.out.println("\"Hour\"");
		int olHr=CONSOLE.nextInt();
		System.out.println("Day of Section");
		int olDay=CONSOLE.nextInt();
		olDay--;
		System.out.println("Section Number");
		int olMon= CONSOLE.nextInt();
		olMon--;
		System.out.println("Year Number");
		int olYr=CONSOLE.nextInt();
		
		OlympianTime olyTime = new OlympianTime(olHr,olMin,olSec);
		OlympianDate oly = new OlympianDate(olyTime,olDay,olMon,olYr);
		
		Date date = new Date(oly);
		date.setFormality(true);
		System.out.println(date);
	}

}
