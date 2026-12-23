import java.util.ArrayList;
import java.util.Scanner;

public class RunnerGregToOlympian {
	public static final Scanner CONSOLE = new Scanner(System.in);
	public static final Scanner CONSOLE_S = new Scanner(System.in);
	public static void main(String[] args) {
		System.out.println("Second");
		double sec=CONSOLE.nextDouble();
		System.out.println("Minute");
		int min=CONSOLE.nextInt();
		System.out.println("Hour");
		int hrIn=CONSOLE.nextInt();
		int hr=hrIn;
		System.out.println("AM/PM");
		String mnS=CONSOLE_S.nextLine();
		boolean isAM=amCheck(mnS);
		
		System.out.println("Day");
		int day=CONSOLE.nextInt();
		System.out.println("Month");
		String monS=CONSOLE_S.nextLine();
		System.out.println("Year");
		int yrIn=CONSOLE.nextInt();
		int yr=yrIn;
		System.out.println("BCE/CE (Optional)");
		String eraS=CONSOLE_S.nextLine();
		boolean isCE=ceCheck(eraS);
		if (!(isCE)) {
			yr=1-yrIn;
		}
		if ((!(isAM))&&(hr!=12)) {
			hr+=12;
		}
		if (isAM&&(hr==12)) {
			hr=0;
		}
		
		Time time = new Time(hr,min,sec,isAM);
		Date date = new Date(time,day,monS,yr,isCE);
		
		OlympianDate oly = new OlympianDate(date);
		
		oly.setFormality(true);
		System.out.println(oly);
	}
	private static boolean checkListFor(ArrayList l, String find, boolean pos) {
		boolean res=false;
		for (int i=0; i<l.size();i++) {
			boolean resOn=((find.toLowerCase()).equals((String.valueOf(l.get(i))).toLowerCase()));
			res=res||resOn;
		}
		if (!pos) {
			res=!(res);
		}
		return res;
	}
	private static boolean calTypCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("Olympian");
		l.add("Olympia");
		l.add("Olympian Calendar");
		l.add("Calendar of Olympia");
		l.add("OC");
		l.add("OLC");
		l.add("COL");
		l.add("2");
		return checkListFor(l,s,false);
	}
	private static boolean amCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("PM");
		l.add("Afternoon");
		l.add("In the Afternoon");
		l.add("post meridiem");
		l.add("past midday");
		return checkListFor(l,s,false);
	}
	private static boolean ceCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("BCE");
		l.add("BC");
		l.add("Before Common Era");
		l.add("Before Christ");
		l.add("B.C");
		l.add("B.C.");
		l.add("B.C.E");
		l.add("B.C.E.");
		return checkListFor(l,s,false);
	}
}
