public class OlympianTime {
	private int hour=1;
	private int minute=0;
	private double second=0;
	
	private boolean isBase12=true;
	
	public OlympianTime() {}
	public OlympianTime(int newHour, int newMinute, double newSecond) {
		hour=newHour;
		minute=newMinute;
		second=newSecond;
	}
	public OlympianTime(double hourAngle) {
		setFromHourAngle(hourAngle);
	}
	
	public void setBase(boolean newIsBase12) {
		isBase12=newIsBase12;
	}
	public void setFromHourAngle(double hourAngle) {
		double through = (hourAngle/(2*Math.PI))+0.5;
		double hourD = through*32;
		hour=(int) Math.floor(hourD);
		double minuteD = (hourD-hour)*144;
		minute=(int) Math.floor(minuteD);
		second = (minuteD-minute)*144;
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
	
	public boolean before(OlympianTime time2) {
		if (hour<time2.getHour()) {
			return true;
		}else if (hour>time2.getHour()) {
			return false;
		}else if (minute<time2.getMinute()) {
			return true;
		}else if (minute>time2.getMinute()) {
			return false;
		}else {
			return second<time2.getSecond();
		}
	}
	public double difference(OlympianTime time2) {
		double diff = ((hour-time2.getHour())*144 + (minute-time2.getMinute()))*144 + (second-time2.getSecond());
		if (before(time2)) {
			diff-=144*144*32;
		}
		return diff;
	}
	
	@Override
	public String toString() {
		if (isBase12) {
			IntBase12 hour12 = new IntBase12(hour);
			IntBase12 minute12 = new IntBase12(minute);
			IntBase12 second12 = new IntBase12((int) Math.round(second));
			
			String str = hour12 + ":" + minute12 + ":" + second12;
			
			return str;
		}
		return hour + ":" + minute + ":" + Math.round(second);
	}
}
