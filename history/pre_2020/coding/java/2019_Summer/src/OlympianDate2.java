/*
import java.util.Scanner;
import java.util.ArrayList;
public class OlympianDate2 {
	public static void main(String args []) {
		Scanner consoleS= new Scanner(System.in);
		Scanner console = new Scanner(System.in);
		System.out.println("Enter a 1 to enter a GREGORIAN DATE, and a 2 to enter an OLYMPIAN DATE. I'll automatically convert from the one you enter, to the other one:");
		String calS=consoleS.nextLine();
		boolean isGreg=calTypCheck(calS);
		printDate(isGreg);
		
	}
	public static void printDate(boolean isGreg) {
		Scanner consoleS= new Scanner(System.in);
		Scanner console = new Scanner(System.in);
		int olFYr;
		int olFMon;
		int olFDay;
		int olFHr;
		int olFMin;
		int olFSec;
		int yr;
		int mon;
		int day;
		if (isGreg) {
			System.out.println("Second");
			double sec=console.nextDouble();
			System.out.println("Minute");
			double min=console.nextDouble();
			System.out.println("Hour");
			double hrIn=console.nextDouble();
			double hr=hrIn;
			System.out.println("AM/PM");
			String mnS=consoleS.nextLine();
			boolean isAM=amCheck(mnS);
			System.out.println("Day");
			day=console.nextInt();
			System.out.println("Month");
			String monS=consoleS.nextLine();
			mon=monConv(String.valueOf(monS));
			System.out.println("Year");
			int yrIn=console.nextInt();
			yr=yrIn;
			System.out.println("BCE/CE (Optional)");
			String eraS=consoleS.nextLine();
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
			
			int daySum=sumDays(day,mon,yr);// This is the amount of days since the very start of year 1 on the Gregorian Calendar (extrapolated), to the very START of the given day
			double secsToCE=(((((daySum*24.0)+hr)*60)+min)*60)+sec;
			double secsFS=secsToCE-(-3.978081732E10);//Meaning "seconds from start", where start is the start of the New Olympian Calendar
			int olYr=cTO(secsFS,1); // cTO standing for: "Convert to Olympian"
			int olMon=cTO(secsFS,2);
			int olDay1=cTO(secsFS,3);
			int olDay2=cTO(secsFS,4);
			int olHr=cTO(secsFS,5);
			int olMin=cTO(secsFS,6);
			int olSec=cTO(secsFS,7);
			System.out.println(olHr+":"+olMin+":"+olSec+" on the "+olDay2+(ordin(olDay2))+" day of the "+olMon+(ordin(olMon))+" section in the year "+olYr+",\tDay number "+olDay1);
			//System.out.println(secsFS);
			olFYr=olYr;
			olFMon=olMon;
			olFDay=olDay2;
			olFHr=olHr;
			olFMin=olMin;
			olFSec=olSec;
		}else {
			System.out.println("\"Second\"");
			double olSec=console.nextDouble();
			System.out.println("\"Minute\"");
			double olMin=console.nextDouble();
			System.out.println("\"Hour\"");
			double olHr=console.nextDouble();
			System.out.println("Day of Section");
			int olDay=console.nextInt();
			olDay--;
			System.out.println("Section Number");
			int olMon= console.nextInt();
			olMon--;
			System.out.println("Year Number");
			int olYr=console.nextInt();
			double olSecsFS=(((((((((olYr*12)+olMon)*5 + olDay)*32)+olHr)*144)+olMin)*144)+olSec);
			double secsFS=olSecsFS*(937.0/3456.0);
			double secsToCE=secsFS+(-3.978081732E10);
			int ph2=60;
			double ph1=Double.valueOf(Math.floor(secsToCE/ph2));
			double sec=secsToCE-(ph2*ph1);
			int secI=(int) sec;
			double ph3=ph1;
			ph1=Double.valueOf(Math.floor(ph3/ph2));
			int min=(int) (ph3-(ph2*ph1));
			ph3=ph1;
			ph2=24;
			ph1=Double.valueOf(Math.floor(ph3/ph2));
			int hr=(int) (ph3-(ph2*ph1));
			int daySum=(int) Math.round(ph1);
			yr=unSumDays(daySum,1);
			mon=unSumDays(daySum,2);
			day=unSumDays(daySum,3);
			boolean isCE=true;
			String eraS="CE";
			if (yr<1) {
				isCE=false;
				yr=1-yr;
				eraS="B"+eraS;
			}
			
			System.out.println(hr+":"+min+":"+secI+" on the "+day+(ordin(day))+" of "+monthNames(mon)+" in the year "+yr+" "+eraS);
			olFYr=olYr;
			olFMon=olMon;
			olFDay=olDay;
			olFHr=(int) Math.floor(olHr);
			olFMin=(int) Math.floor(olMin+60*(olFHr-olHr));
			olFSec=(int) Math.floor(olSec+60*(olFMin-(olMin+60*(olFHr-olHr))));
		}
		System.out.println("Type in how many units you would like to add or subtract: ");
		double addend=console.nextDouble();
		double unitRat=1;
		boolean isDoUnitMult=true;
		double addendSecs=1;
		System.out.println("What units of time does the "+addend+" have?");
		String unitS=consoleS.nextLine();
		if (alcEqPl(unitS,"second")||alcEqPl(unitS,"s")||alcEqPl(unitS,"sec")) {
			unitRat=1;
		}else if (alcEqPl(unitS,"minute")||alcEqPl(unitS,"min")) {
			unitRat=60;
		}else if (alcEqPl(unitS,"hour")||alcEqPl(unitS,"hr")) {
			unitRat=60*60;
		}else if (alcEqPl(unitS,"day")||alcEqPl(unitS,"eday")||alcEqPl(unitS,"earthday")||alcEqPl(unitS,"earth day")) {
			unitRat=60*60*24;
		}else if (alcEqPl(unitS,"month")||alcEqPl(unitS,"mon")||alcEqPl(unitS,"earthmonth")||alcEqPl(unitS,"earth month")) {
			isDoUnitMult=false;
			int daySum=sumDays(day,mon+((int) Math.floor(addend)),yr);// This is the amount of days since the very start of year 1 on the Gregorian Calendar (extrapolated), to the very START of the given day
			double secsToCE=(((((daySum*24.0)+hr)*60)+min)*60)+sec;
			double secsFS=secsToCE-(-3.978081732E10);
			//I'm going to have to write this one differently
		}else if (alcEqPl(unitS,"year")||alcEqPl(unitS,"yr")||alcEqPl(unitS,"earthyear")||alcEqPl(unitS,"earth year")) {
			isDoUnitMult=false;
			//And this one
		}else if (alcEqPl(unitS,"olDay")||alcEqPl(unitS,"olympianday")||alcEqPl(unitS,"ol day")||alcEqPl(unitS,"olympian day")) {
			unitRat=179904;
		}else if (olmonthCheck(unitS)) {
			unitRat=179904*5;
		}else if (alcEqPl(unitS,"olYear")||alcEqPl(unitS,"ol year")||alcEqPl(unitS,"olympian year")||alcEqPl(unitS,"olympianYear")||alcEqPl(unitS,"olYr")||alcEqPl(unitS,"ol yr")||alcEqPl(unitS,"olympian yr")||alcEqPl(unitS,"olympianyr")) {
			unitRat=179904*60;
		}
		
		if (isDoUnitMult) {
			addendSecs=addend*unitRat;
		}
		
	}
	public static int unSumDays(int ds, int typ) {
		int yr=1;
		int mon=1;
		int day=1;
		int dsf=1;// Stands for: "Days-so-far"
		int ph1=dsf;
		if (ds>=0) {
			while (dsf<ds) {
				dsf+=365;
				if (isLeapYear(yr)) {
					dsf++;
				}
				if (dsf<ds) {
					ph1=dsf;
					yr++;
				}
			}
			dsf=ph1;
			
			while (dsf<ds) {
				dsf+=daysInMonth(mon,yr);
				if (dsf<ds) {
					ph1=dsf;
					mon++;
				}
			}
			dsf=ph1;
			day=1+(ds-dsf);
		}else {
			yr=0;
			dsf=0;
			while (dsf>ds) {
				dsf-=365;
				if (isLeapYear(yr)) {
					dsf--;
				}
				if (dsf>ds) {
					yr--;
				}
			}
			ph1=dsf;
			while (dsf<ds) {
				dsf+=daysInMonth(mon,yr);
				if (dsf<ds) {
					ph1=dsf;
					mon++;
				}
			}
			dsf=ph1;
			day=1+(ds-dsf);
		}
		if (typ==1) {
			return yr;
		}else if (typ==2) {
			return mon;
		}else {
			return day;
		}
	}
	public static int sgnI(int n) {
		if (n==0) {
			return 0;
		}else {
			return n/((int) Math.abs(n));
		}
	}
	public static boolean sgn(int n) {
		if (n<0) {
			return false;
		}else {
			return true;
		}
	}
	public static int cTO(double num, int ord) {
		double sio=10794240;//Seconds in Olympian
		int olYr = (int) (Math.floor(num/sio));
		num-=(olYr*sio);
		sio=sio/60;
		int olDay=(int) (Math.floor(num/sio));
		num-=(olDay*sio);
		sio=sio/32;
		int olHr=(int) (Math.floor(num/sio));
		num-=(olHr*sio);
		sio=sio/144;
		int olMin=(int) (Math.floor(num/sio));
		num-=(olMin*sio);
		sio=sio/144;
		int olSec=(int) (Math.floor(num/sio));
		if (ord==1) {
			return olYr;
		}else if (ord==2) {
			return 1+((int) (Math.floor(olDay/5)));//Month number
		}else if (ord==3) {
			return 1+olDay;//Day of year
		}else if (ord==4) {
			int monLen=5;
			int res=((1+olDay)%monLen);//Day of month
			if (res==0) {
				res=monLen;
			}
			return res;
		}else if (ord==5) {
			return olHr;
		}else if (ord==6) {
			return olMin;
		}else if (ord==7) {
			return olSec;
		}else {
			return 0;
		}
		
		
	}
	public static String ordin(int num) {
		int lastDig=num%10;
		int dig2=num%100;
		String res;
		if (dig2==11||dig2==12||dig2==13) {
			res="th";
		}else {
			if (lastDig==1) {
				res="st";
			}else if (lastDig==2) {
				res="nd";
			}else if (lastDig==3) {
				res="rd";
			}else {
				res="th";
			}
		}
		return res;
	}
	public static boolean isLeapYear(int yr) {
		boolean res=false;
		if (yr%4==0) {
			res=true;
		}
		if (yr%100==0) {
			res=false;
		} 
		if (yr%400==0) {
			res=true;
		}
		return res;
	}
	public static String monthNames(int mon) {
		String res;
		if (mon==1) {
			res="January";
		}else if (mon==2) {
			res="February";
		}else if (mon==3) {
			res="March";
		}else if (mon==4) {
			res="April";
		}else if (mon==5) {
			res="May";
		}else if (mon==6) {
			res="June";
		}else if (mon==7) {
			res="July";
		}else if (mon==8) {
			res="August";
		}else if (mon==9) {
			res="September";
		}else if (mon==10) {
			res="October";
		}else if (mon==11) {
			res="November";
		}else if (mon==12) {
			res="December";
		}else {
			res="";
		}
		return res;
	}
	public static int daysInMonth(int mon, int yr) {
		int res;
		if (mon==1) {
			res=31;
		} else if (mon==2) {
			res=28;
			if (isLeapYear(yr)) {
				res+=1;
			}
		} else if (mon==3) {
			res=31;
		} else if (mon==4) {
			res=30;
		} else if (mon==5) {
			res=31;
		} else if (mon==6) {
			res=30;
		} else if (mon==7) {
			res=31;
		} else if (mon==8) {
			res=31;
		} else if (mon==9) {
			res=30;
		} else if (mon==10) {
			res=31;
		} else if (mon==11) {
			res=30;
		} else if (mon==12) {
			res=31;
		} else {
			res=0;
		}
		return res;
	}
	public static int sumDays(int day,int mon,int yr) {
		int on=1;
		int sum=0;
		if (yr>=1) {
			for (on=1; on<yr; on++) {
				sum+=365;
				if (isLeapYear(on)) {
					sum+=1;
				}
			}
			for (on=1; on<mon; on++) {
				sum+=daysInMonth(on,yr);
			}
			sum+=day;
		}else {
			for (on=0; on>yr; on--) {
				sum-=365;
				if (isLeapYear(on)) {
					sum-=1;
				}
			}
			for (on=12; on>mon; on--) {
				sum-=daysInMonth(on,yr);
			}
			sum-=daysInMonth(mon,yr)-day;
		}
		sum--;
		return sum;
	}
	public static String alc(String s) { // alc stands for "auto-lower-case"
		String res="";
		for (int i=0; i<s.length();i++) {
			res=res+(Character.toLowerCase(s.charAt(i)));
		}
		return res;
	}
	public static boolean alcEq(String a, String b) {// alcEq stands for "auto-lower-case Equal"
		return alc(a).equals(alc(b));
	}
	public static boolean alcEqPl(String a, String b) {// alcEqPl stands for "auto-lower-case Equal Plural"
		boolean res = false;
		String a2;
		String b2;
		a2=a;
		for (int i=0; i<2; i++) {
			for (int j=0; j<2-i; j++) {
				b2=b;
				res=res||(alc(a2).equals(alc(b2)));
				b2+="s";
			}
			a2+="s";
		}
		return res;
	}
	public static int monConv(String s) {
		if (alcEq(s,"January")) {
			return 1;
		}else if (alcEq(s, "February")) {
			return 2;
		}else if (alcEq(s, "March")) {
			return 3;
		}else if (alcEq(s, "April")) {
			return 4;
		}else if (alcEq(s, "May")) {
			return 5;
		}else if (alcEq(s, "June")) {
			return 6;
		}else if (alcEq(s, "July")) {
			return 7;
		}else if (alcEq(s, "August")) {
			return 8;
		}else if (alcEq(s, "September")) {
			return 9;
		}else if (alcEq(s, "October")) {
			return 10;
		}else if (alcEq(s, "November")) {
			return 11;
		}else if (alcEq(s, "December")) {
			return 12;
		}else if (alcEq(s, "Jan")) {
			return 1;
		}else if (alcEq(s, "Feb")) {
			return 2;
		}else if (alcEq(s, "Mar")) {
			return 3;
		}else if (alcEq(s, "Apr")) {
			return 4;
		}else if (alcEq(s, "Jun")) {
			return 6;
		}else if (alcEq(s, "Jul")) {
			return 7;
		}else if (alcEq(s, "Aug")) {
			return 8;
		}else if (alcEq(s, "Sep")) {
			return 9;
		}else if (alcEq(s, "Oct")) {
			return 10;
		}else if (alcEq(s, "Nov")) {
			return 11;
		}else if (alcEq(s, "Dec")) {
			return 12;
		}else if (isNumeric(s)) {
			return Integer.valueOf(s);
		}else {
			return 1;
		}
	}
	public static boolean isNumeric(String s) {
		int periNum=0;
		ArrayList l=new ArrayList();
		l.add(0);
		l.add(1);
		l.add(2);
		l.add(3);
		l.add(4);
		l.add(5);
		l.add(6);
		l.add(7);
		l.add(8);
		l.add(9);
		for (int i=0; i<s.length(); i++) {
			char chOn=s.charAt(i);
			if (chOn=='.') {
				periNum++;
			}
			if (!(((checkListFor(l,String.valueOf(chOn),true))||((chOn=='.')&&(periNum<2))))) {
				return false;
			}
		}
		return true;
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
	public static boolean checkListForPl(ArrayList l, String find, boolean pos) {
		boolean res=false;
		for (int i=0; i<l.size();i++) {
			boolean resOn=alcEqPl(alc(find),(String.valueOf(l.get(i))));
			res=res||resOn;
		}
		if (!pos) {
			res=!(res);
		}
		return res;
	}
	public static boolean calTypCheck(String s) {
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
	public static boolean amCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("PM");
		l.add("Afternoon");
		l.add("In the Afternoon");
		l.add("post meridiem");
		l.add("past midday");
		return checkListFor(l,s,false);
	}
	public static boolean olmonthCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("ol section");
		l.add("olsection");
		l.add("olympian section");
		l.add("olympiansection");
		l.add("ol month");
		l.add("olmonth");
		l.add("olympian month");
		l.add("olympianmonth");
		l.add("ol mon");
		l.add("olmon");
		l.add("olympian mon");
		l.add("olympianmon");
		return checkListForPl(l,s,false);
	}
	public static boolean ceCheck(String s) {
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
*/