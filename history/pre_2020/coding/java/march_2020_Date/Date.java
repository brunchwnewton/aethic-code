import java.util.ArrayList;
public class Date {
	private int year=2000;
	private int month=1;
	private int day=1;
	private Time time=new Time();
	private boolean isCE=true;
	
	private boolean isPrintFormal=false;
	
	public Date() {}
	public Date(OlympianDate oly) {
		setDate(oly);
	}
	public Date(int newDay, int newMonth, int newYear, boolean newIsCE) {
		setDate(newDay,newMonth,newYear,newIsCE);
	}
	public Date(int newDay, int newMonth, int newYear) {
		setDate(newDay,newMonth,newYear);
	}
	public Date(Time newTime, int newDay, int newMonth, int newYear) {
		setDate(newTime,newDay,newMonth,newYear);
	}
	public Date(Time newTime, int newDay, int newMonth, int newYear, boolean newIsCE) {
		setDate(newTime,newDay,newMonth,newYear,newIsCE);
	}
	
	public Date(int newDay, String newMonth, int newYear, boolean newIsCE) {
		setDate(newDay,monthConvert(newMonth),newYear,newIsCE);
	}
	public Date(int newDay, String newMonth, int newYear) {
		setDate(newDay,monthConvert(newMonth),newYear);
	}
	public Date(Time newTime, int newDay, String newMonth, int newYear) {
		setDate(newTime,newDay,monthConvert(newMonth),newYear);
	}
	public Date(Time newTime, int newDay, String newMonth, int newYear, boolean newIsCE) {
		setDate(newTime,newDay,monthConvert(newMonth),newYear,newIsCE);
	}
	
	
	
	public void setDate(OlympianDate oly) {
		double olSecsFS=(((((((((oly.getYear()*12)+(oly.getSection()))*5 + oly.getDay())*32)+oly.getHour())*144)+oly.getMinute())*144)+oly.getSecond());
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
		unSumDays(daySum);
		isCE=true;
		if (year<1) {
			isCE=false;
			year=1-year;
		}
		time = new Time(hr,min,sec);
	}
	public void setDate(int newDay, int newMonth, int newYear, boolean newIsCE) {
		day=newDay;
		month=newMonth;
		year=newYear;
		isCE=newIsCE;
	}
	public void setDate(int newDay, int newMonth, int newYear) {
		setDate(newDay,newMonth,newYear,true);
	}
	public void setDate(Time newTime, int newDay, int newMonth, int newYear) {
		setDate(newDay,newMonth,newYear);
		setTime(newTime);
	}
	public void setDate(Time newTime, int newDay, int newMonth, int newYear, boolean newIsCE) {
		setDate(newDay,newMonth,newYear,newIsCE);
		setTime(newTime);
	}
	public void setTime(Time newTime) {
		time=newTime;
	}
	public void setTime(int newHour, int newMinute, double newSecond) {
		time=new Time(newHour,newMinute,newSecond);
	}
	public void setFormality(boolean newFormality) {
		isPrintFormal=newFormality;
	}
	
	
	
	public Time getTime() {
		return time;
	}
	public int getDay() {
		return day;
	}
	public int getMonth() {
		return month;
	}
	public String getMonthString() {
		return monthName();
	}
	public int getYear() {
		return year;
	}
	public boolean getEra() {
		return isCE;
	}
	public String getEraString() {
		if (isCE) {
			return "CE";
		}
		return "BCE";
	}
	private int getDayOfWeekNum() {
		int index;
		int cenLoop=modEx((year-1900),400);
		if (cenLoop<100) {
			index=3;
		}else if (cenLoop<200) {
			index=2;
		}else if (cenLoop<300) {
			index=0;
		}else {
			index=5;
		}
		
		int middle = modEx(year,100)/12;
		int ring = modEx(year,100)%12;
		int pinky = ring/4;
		
		int dd;
		if (month==1) {
			if (isLeapYear()) {
				dd=4;
			}else {
				dd=3;
			}
		}else if (month==2) {
			if (isLeapYear()) {
				dd=29;
			}else {
				dd=28;
			}
		}else if (month==3) {
			dd=14;
		}else if (month%2==0) {
			dd=month;
		}else if (month==5) {
			dd=9;
		}else if (month==7) {
			dd=11;
		}else if (month==9) {
			dd=5;
		}else {
			dd=7;
		}
		
		int thumb = modEx(day-dd,7);
		
		int sum=thumb+index+middle+ring+pinky;
		int dow=sum%7;
		
		return dow;
	}
	public String getDayOfWeek() {
		return dayOfWeekName(getDayOfWeekNum());
	}
	
	
	
	@Override
	public String toString() {
		String str=time.toString() + "\t";
		if (!isPrintFormal) {
			str += month+"/"+day+"/"+year;
		}else {
			str+=getDayOfWeek()+", ";
			str+=monthName();
			str+=" "+day+getOrdinal(day)+", ";
			str+=year;
		}
		if (!isCE) {
			str+=" "+getEraString();
		}
		return str;
	}
	
	
	
	
	public void unSumDays(int ds) {
		int newYear=1;
		int newMonth=1;
		int newDay=1;
		int dsf=0;// Stands for: "newDays-so-far"
		int ph1=dsf;
		if (ds>=0) {
			while (dsf<ds) {
				dsf+=365;
				if (isLeapYear()) {
					dsf++;
				}
				if (dsf<ds) {
					ph1=dsf;
					newYear++;
				}
			}
			dsf=ph1;
			
			while (dsf<ds) {
				dsf+=daysInMonth(newMonth,newYear);
				if (dsf<ds) {
					ph1=dsf;
					newMonth++;
				}
			}
			dsf=ph1;
			newDay=1+(ds-dsf);
		}else {
			newYear=0;
			dsf=0;
			while (dsf>ds) {
				dsf-=365;
				if (isLeapYear(newYear)) {
					dsf--;
				}
				if (dsf>ds) {
					newYear--;
				}
			}
			ph1=dsf;
			while (dsf<ds) {
				dsf+=daysInMonth(newMonth,newYear);
				if (dsf<ds) {
					ph1=dsf;
					newMonth++;
				}
			}
			dsf=ph1;
			newDay=1+(ds-dsf);
		}
		year=newYear;
		month=newMonth;
		day=newDay;
	}
	private static String getOrdinal(int num) {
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
	public static boolean isLeapYear(int newYear) {
		boolean res=false;
		if (newYear%4==0) {
			res=true;
		}
		if (newYear%100==0) {
			res=false;
		} 
		if (newYear%400==0) {
			res=true;
		}
		return res;
	}
	public boolean isLeapYear() {
		return isLeapYear(year);
	}
	public static String monthName(int mon) {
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
	public String monthName() {
		return monthName(month);
	}
	public static String dayOfWeekName(int day) {
		if (day==0) {
			return "Sunday";
		}else if (day==1) {
			return "Monday";
		}else if (day==2) {
			return "Tuesday";
		}else if (day==3) {
			return "Wednesday";
		}else if (day==4) {
			return "Thursday";
		}else if (day==5) {
			return "Friday";
		}else {
			return "Saturday";
		}
	}
	private int daysInMonth(int newMonth, int newYear) {
		int res;
		if (newMonth==1) {
			res=31;
		} else if (newMonth==2) {
			res=28;
			if (isLeapYear(newYear)) {
				res+=1;
			}
		} else if (newMonth==3) {
			res=31;
		} else if (newMonth==4) {
			res=30;
		} else if (newMonth==5) {
			res=31;
		} else if (newMonth==6) {
			res=30;
		} else if (newMonth==7) {
			res=31;
		} else if (newMonth==8) {
			res=31;
		} else if (newMonth==9) {
			res=30;
		} else if (newMonth==10) {
			res=31;
		} else if (newMonth==11) {
			res=30;
		} else if (newMonth==12) {
			res=31;
		} else {
			res=0;
		}
		return res;
	}
	public int daysInMonth() {
		 return daysInMonth(month,year);
	 }
	private int sumDays(int newDay,int newMonth,int newYear) {
		int on=1;
		int sum=0;
		if (newYear>=1) {
			for (on=1; on<newYear; on++) {
				sum+=365;
				if (isLeapYear(on)) {
					sum+=1;
				}
			}
			for (on=1; on<newMonth; on++) {
				sum+=daysInMonth(on,newYear);
			}
			sum+=newDay;
		}else {
			for (on=0; on>newYear; on--) {
				sum-=365;
				if (isLeapYear(on)) {
					sum-=1;
				}
			}
			for (on=12; on>newMonth; on--) {
				sum-=daysInMonth(on,newYear);
			}
			sum-=daysInMonth(newMonth,newYear)-newDay;
		}
		sum--;
		return sum;
	}
	public int sumDays() {
		return sumDays(day,month,year);
	}
	public double sumSeconds() {
		int daySum=sumDays();
		double res = (((((daySum*24.0)+time.getHour())*60)+time.getMinute())*60)+time.getSecond();
		return res;
	}
	public boolean before(Date date) {
		return sumSeconds()<date.sumSeconds();
	}
	public boolean after(Date date) {
		return sumSeconds()>date.sumSeconds();
	}
	public double secondsTo(Date date) {
		return date.sumSeconds()-sumSeconds();
	}
	
	
	
	
	
	
	
	
	
	
	
	private boolean alcEq(String a, String b) {// alcEq stands for "auto-lower-case Equal"
		return (a.toLowerCase()).equals(b.toLowerCase());
	}
	private int monthConvert(String s) {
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
	private boolean isNumeric(String s) {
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
	private boolean checkListFor(ArrayList l, String find, boolean pos) {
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
	private boolean calTypCheck(String s) {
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
	private boolean amCheck(String s) {
		ArrayList l=new ArrayList();
		l.add("PM");
		l.add("Afternoon");
		l.add("In the Afternoon");
		l.add("post meridiem");
		l.add("past midday");
		return checkListFor(l,s,false);
	}
	private boolean ceCheck(String s) {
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
	
	public static int modEx(int a, int b) {
		int res = a%b;
		if (a<0) {
			res+=b;
		}
		return res;
	}
}
