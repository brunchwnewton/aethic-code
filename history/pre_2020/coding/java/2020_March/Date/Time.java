public class Time {
	private int hour=1;
	private int minute=0;
	private double second=0;
	
	public Time() {}
	public Time(int newHour, int newMinute, double newSecond) {
		hour=newHour;
		minute=newMinute;
		second=newSecond;
	}
	public Time(int newHour, int newMinute, double newSecond, boolean isAM) {
		minute=newMinute;
		second=newSecond;
		
		if (isAM) {
			if (newHour!=12) {
				hour=newHour;
			}else {
				hour=24;
			}
		}else {
			if (newHour!=12) {
				hour=newHour+12;
			}else {
				hour=newHour;
			}
		}
	}
	
	public int getHour() {
		return hour;
	}
	public int getMinute() {
		return minute;
	}
	public double getSecond() {
		return second;
	}
	public boolean isAM() {
		return (hour<12)||(hour==24);
	}
	
	@Override
	public String toString() {
		int useHour = hour;
		boolean isAMv=isAM();
		if (hour>12) {
			useHour-=12;
		}
		
		String str = useHour + ":" + minute + ":" + Math.round(second) + " ";
		if (isAMv) {
			str+="AM";
		}else {
			str+="PM";
		}
		
		return str;
	}
}
