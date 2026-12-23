import java.util.ArrayList;
import java.util.List;
public class CarbonDatingSimulation {
	public static void main(String args[]) {
		double haLi=710;
		List<Boolean> l1=genOrigList(1000000);
		List<Boolean> l2=genDecayList(l1,250,0.5,haLi);
		System.out.println(getDate(l2, haLi));
	}
	public static List<Boolean> genOrigList(int num) {
		List<Boolean> l = new ArrayList<Boolean>();
		for (int i=0; i<num; i++) {
			l.add(true);
		}
		return l;
	}
	public static List<Boolean> genDecayList(List<Boolean> l, double time, double freq, double haLi) {//VARIABLE KEY (IN MILLIONS OF YEARS) -> Starting list, time to run, frequency of checking, half life
		for (int ph1=1; ph1*freq<=time; ph1++) {
			for (int i=0; i<l.size(); i++) {
				if (l.get(i)) {
					double chance=Math.pow(0.5, freq/haLi);//Chance of staying the same
					double rand=Math.random();
					double randCheck=Math.random();
					while (randCheck+chance>1) {
						randCheck=Math.random();
					}
					l.set(i,(rand>=randCheck)&&(rand<=randCheck+chance));
				}
			}
		}
		return l;
	}
	public static double getDate(List<Boolean> l, double haLi) {
		int ts=0;
		int fs=0;
		for (int i=0; i<l.size(); i++) {
			if (l.get(i)) {
				ts++;
			}else {
				fs++;
			}
		}
		double remaining=(Double.valueOf(ts))/(ts+fs);
		double time=haLi*((Math.log(remaining))/(Math.log(0.5)));
		return time;
	}
}