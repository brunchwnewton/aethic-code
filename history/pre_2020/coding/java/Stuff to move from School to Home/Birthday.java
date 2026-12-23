import java.util.Scanner;
public class Birthday {
	public static void main(String [] args) {
		askBday();
	}
	public static boolean isLeapYear(int year) {
		boolean res=false;
		if (year%4==0) {
			res=true;
		}
		if (year%100==0) {
			res=false;
		}
		if (year%400==0) {
			res=true;
		}
		return res;
	}
	public static int absDay(int day, int month, int year) {
		int res=0;
		for (int i=1; i<month; i++) {
			res+=daysInMonth(i,year);
		}
		res+=day;
		return res;
	}
	public static int daysInMonth(int month, int year) {
		int res=31;
		if (month==1) {
			res=31;
		}else if (month==2) {
			res=28;
			if (isLeapYear(year)) {
				res++;
			}
		}else if (month==3) {
			res=31;
		}else if (month==4) {
			res=30;
		}else if (month==5) {
			res=31;
		}else if (month==6) {
			res=30;
		}else if (month==7) {
			res=31;
		}else if (month==8) {
			res=31;
		}else if (month==9) {
			res=30;
		}else if (month==10) {
			res=31;
		}else if (month==11) {
			res=30;
		}
		return res;
	}
	public static boolean isDateBefore(int d1, int m1, int d2, int m2) {//We'll use d1 and m1 for the birthday values - TRUE will be returned as long as the d1 and m1 comes BEFORE and not during the d2 and m2
		if (m1<m2) {
			return true;
		} else if (m1>m2) {
			return false;
		}else {
			return d1<d2;
		}
	}
	public static int daysToBday(int bday, int bmonth, int day, int month, int year) {
		int res;
		if (isDateBefore(bday,bmonth,day,month)) {
			res=365-absDay(day,month,year);
			if (isLeapYear(year)) {
				res++;
			}
			res+=absDay(bday,bmonth,year+1);
			return res;
		}else {
			return absDay(bday,bmonth,year)-absDay(day,month,year);
		}
	}
	public static void askBday() {
		Scanner console = new Scanner(System.in);
		System.out.print("This program tells you how many days it will be until your next birthday.\nPlease enter today's date:\nWhat is the month (1-12)? ");
		int month = console.nextInt();
		System.out.print("What is the day	(1-30)? ");
		int day = console.nextInt();
		System.out.print("What is the year? ");
		int year = console.nextInt();
		int daysInYearV=365;
		if (isLeapYear(year)) {
			daysInYearV++;
		}
		int abDate=absDay(day, month, year);
		System.out.print(month+"/"+day+" is day #"+abDate+" of "+daysInYearV+".\n\n");
		System.out.print("Please enter your birthday: \nWhat is the month (1-12)? ");
		int bmonth = console.nextInt();
		System.out.print("What is the day	(1-30)? ");
		int bday = console.nextInt();
		int abDateB=absDay(bday, bmonth, year);
		if (isDateBefore(bday,bmonth,day,month)) {
			abDateB=absDay(day, month, year+1);
			if (isLeapYear(year+1)) {
				daysInYearV++;
			}
		}
		System.out.print(bmonth+"/"+bday+" is day #"+abDateB+" of "+daysInYearV+".\n\n");
		System.out.print("Your next birthday is in "+daysToBday(bday,bmonth,day,month,year)+" days.");
	}
}
