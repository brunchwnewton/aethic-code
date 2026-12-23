import java.util.ArrayList;
public class OlympianDate {
	private int year=0;
	private int section=1;
	private int day=1;
	private OlympianTime time=new OlympianTime();
	
	private boolean isPrintFormal=false;
	
	
	public OlympianDate() {}
	public OlympianDate(Date date) {
		setDate(date);
	}
	public OlympianDate(int newDay, int newSection, int newYear) {
		setDate(newDay,newSection,newYear);
	}
	public OlympianDate(OlympianTime newTime, int newDay, int newSection, int newYear) {
		setDate(newTime,newDay,newSection,newYear);
	}
	
	
	public void setDate(int newDay, int newSection, int newYear) {
		day=newDay;
		section=newSection;
		year=newYear;
	}
	public void setDate(OlympianTime newTime, int newDay, int newSection, int newYear) {
		setDate(newDay,newSection,newYear);
		setTime(newTime);
	}
	public void setTime(OlympianTime newTime) {
		time=newTime;
	}
	public void setTime(int newHour, int newMinute, double newSecond) {
		time=new OlympianTime(newHour,newMinute,newSecond);
	}
	public void setFormality(boolean newFormality) {
		isPrintFormal=newFormality;
	}
	public void setYear(int newYear) {
		year=newYear;
	}
	
	
	public int getYear() {
		return year;
	}
	public int getSection() {
		return section;
	}
	public int getDay() {
		return day;
	}
	public int getDayOfYear() {
		return (section-1)*5 + day;
	}
	public int getHour() {
		return time.getHour();
	}
	public int getMinute() {
		return time.getMinute();
	}
	public double getSecond() {
		return time.getSecond();
	}
	public OlympianTime getTime() {
		return time;
	}
	
	public void setDate(Date date) {
		double secsToCE=date.sumSeconds();
		double num=secsToCE-(-3.978081732E10);//Meaning "seconds from start", where start is the start of the New Olympian Calendar
		double sio=10794240;//Seconds in Olympian
		int olyear = (int) (Math.floor(num/sio));
		num-=(olyear*sio);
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
		
		year=olyear;
		section=1+((int) (Math.floor(olDay/5)));//Month number
		
		int monLen=5;
		int setDay=((1+olDay)%monLen);//Day of month
		if (setDay==0) {
			setDay=monLen;
		}
		day=setDay;
		
		time=new OlympianTime(olHr,olMin,olSec);
	}
	
	
	public OlympianDate add(int days) {
		OlympianDate oly;
		int newDay=day;
		int newSect=section;
		int newYear=year;
		if (days>0) {
			for (; days>0; days--) {
				newDay++;
				if (newDay>5) {
					newDay=1;
					newSect++;
				}
				if (newSect>12) {
					newSect=1;
					newYear++;
				}
			}
		}else if (days<0) {
			days=0-days;
			for (; days>0; days--) {
				newDay--;
				if (newDay<1) {
					newDay=5;
					newSect--;
				}
				if (newSect<1) {
					newSect=12;
					newYear--;
				}
			}
		}
		oly = new OlympianDate(time,newDay,newSect,newYear);
		return oly;
	}
	public boolean before(OlympianDate date2) {
		if (year<date2.getYear()) {
			return true;
		}else if (year>date2.getYear()) {
			return false;
		}else if (section<date2.getSection()) {
			return true;
		}else if (section>date2.getSection()) {
			return false;
		}else if (day<date2.getDay()) {
			return true;
		}else if (day>date2.getDay()) {
			return false;
		}else {
			return (time.before(date2.getTime()));
		}
	}
	public int difference(OlympianDate date2) {
		int diff=0;
		OlympianDate start = new OlympianDate(day,section,year);
		if (!before(date2)) {
			OlympianDate oly = start.add(diff);
			for (; oly.getYear()!=date2.getYear()||oly.getSection()!=date2.getSection()||oly.getDay()!=date2.getDay(); diff--) {
				oly = start.add(diff);
			}
			diff++;
		}else {
			OlympianDate oly = start.add(diff);
			for (; oly.getYear()!=date2.getYear()||oly.getSection()!=date2.getSection()||oly.getDay()!=date2.getDay(); diff++) {
				oly = start.add(diff);
			}
			diff--;
		}
		return 0-diff;
	}
	public double differenceT(OlympianDate date2) {
		double diff = difference(date2);
		double dDivS=144*144*32;
		if (time.before(date2.getTime())) {
			diff-=(date2.getTime()).difference(time)/dDivS;
		}else {
			diff+=time.difference(date2.getTime())/dDivS;
		}
		return diff;
	}
	
	
	@Override
	public String toString() {
		time.setBase(isPrintFormal);
		String str=time + " ";
		str+=toString(false);
		return str;
	}
	public String toString(boolean isTime) {
		String str="";
		if (!isPrintFormal) {
			str += day+"/"+section+"/"+year;
		}else {
			IntBase12 b12 = new IntBase12(year);
			str+=getDayName() + ", " + getSectionName() + ", " + b12;
		}
		return str;
	}
	
	public OlympianTime getSunsetTime(SpherePoint position) {
		double tilt=1;
		double doy=(section-1)*5+day;
		double dec = Math.cos((2*Math.PI/60)*(doy+15))*(0-tilt);
		double cosHr = (0-Math.tan(position.getLat())) * Math.tan(dec);
		double hrAng = Math.acos(cosHr);
		
		OlympianTime t = new OlympianTime(hrAng);
		
		return t;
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
	public String getSectionName() {
		if (section==1) {
			return "Kronilis";
		}else if (section==2) {
			return "Sinicaris";
		}else if (section==3) {
			return "Titana";
		}else if (section==4) {
			return "Samosa";
		}else if (section==5) {
			return "Kotrez";
		}else if (section==6) {
			return "Wespros";
		}else if (section==7) {
			return "Oseena";
		}else if (section==8) {
			return "Mulkwos";
		}else if (section==9) {
			return "Newna";
		}else if (section==10) {
			return "Jaymeer";
		}else if (section==11) {
			return "Emoda";
		}else {
			return "Bendhay";
		}
	}
	public String getDayName() {
		if (day==1) {
			return "Wergom";
		} else if (day==2) {
			return "Saywel";
		} else if (day==3) {
			return "Loukay";
		} else if (day==4) {
			return "Teros";
		} else {
			return "Jagoe";
		}
	}
}
