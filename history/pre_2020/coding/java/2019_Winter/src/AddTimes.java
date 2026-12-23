import java.util.Scanner;
public class AddTimes {
	public static double ConvertToHF(double hour, double minute, double second, boolean isAM, boolean isAdd) {//isAdd will be true only if the added number is being evaluated
		if (hour==12&&(!isAdd)) {
			hour=0;
		}
		if (isAdd) {
			isAM=true;
		}
		double AM = (hour+(minute/60.0)+(second/3600.0));
		double result=0;
		if (isAM) {
			result=AM;
		}else {
			result=AM+12;
		}
		result=mod24(result);
		return result;
	}
	public static double mod24(double HF) {
		return (24.0*((HF/24.0)-Double.valueOf(Math.floor(HF/24.0))));
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		//System.out.println(ConToStan(ConvertToHF(12,30,0,false,false)+ConvertToHF(256,29,60,true,true),1));
		//System.out.println(ConvertToHF(12,30,0,true));
		System.out.println("\tNow you are entering the starting time.\nEnter the hour value below:");
		double StartH = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the Internet to fix a problem I was having
		    StartH = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		System.out.println("Next, enter the minute value below:");
		double StartM = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the Internet to fix a problem I was having
		    StartM = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		System.out.println("Enter the second value, now:");
		
		double StartS = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the Internet to fix a problem I was having
		    StartS = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		
		System.out.println("Finally for the starting time, enter AM or PM:");
		String ampm=kybd.nextLine();
		boolean isAM = (ampm.equals("AM"))||((ampm.equals("Am"))||(ampm.equals("am")));
		System.out.println("\tNow you are entering the amount of time that you are adding on.\nEnter the hour value below:");
		double AddH = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the Internet to fix a problem I was having
		    AddH = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		System.out.println("Enter the added minute value below:");
		double AddM = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the Internet to fix a problem I was having
		    AddM = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		System.out.println("Finally, add the added second value below:");
		double AddS = 0;
		try {//I don't actually know how to do this "try" part yet. I got it off the Internet to fix a problem I was having
		    AddS = Double.valueOf(kybd.nextLine());
		} catch (NumberFormatException e) {
		    e.printStackTrace();
		}
		double StartHF=ConvertToHF(StartH,StartM,StartS,isAM,false);
		double AddHF=ConvertToHF(AddH,AddM,AddS,true,true);
		double EndHF=StartHF+AddHF;
		boolean EndIsAM=(ConToStan(EndHF,0))==1;
		double EndH=ConToStan(EndHF,1);
		double EndM=ConToStan(EndHF,2);
		double EndS=ConToStan(EndHF,3);
		String EndAMPM="pm";
		if (EndIsAM) {
			EndAMPM="am";
		}
		System.out.println("Your resulting time is:\n\t"+Math.round(EndH)+":"+conca0((int)Math.round(EndM))+":"+conca0((int)Math.round(EndS))+" "+EndAMPM);//This is accurate to 3.6 milliseconds
	}
	public static String conca0(int num) {
		String conca="";
		if (num<10) {
			conca="0";
		}
		return conca+num;
	}
	public static double ConToStan(double HF, int typ) {//	0=am/pm	1=hour	2=minute	3=second
		HF=mod24(HF);
		int roVa=(int)Math.pow(10, 6);
		HF=Double.valueOf(Math.round(HF*roVa))/roVa;
		boolean isAM=(HF<12);
		if (!(isAM)) {
			HF=HF-12;
		}
		int Hour=(int)(Math.floor(HF));
		double MinuteD=60*(HF-Hour);
		int Minute=(int)(Math.floor(MinuteD));
		double Second=60*(MinuteD-Minute);
		if (typ==0) {
			if (isAM) {
				return 1;
			}else {
				return 0;
			}
		}else if (typ==1) {
			if (Hour==0) {
				return 12;
			}else {
				return Hour;
			}
		}else if (typ==2) {
			return Minute;
		}else {
			return Second;
		}
	}
}