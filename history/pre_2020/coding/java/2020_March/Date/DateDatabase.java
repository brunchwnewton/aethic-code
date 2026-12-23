import java.util.*;
public class DateDatabase {
	ArrayList<OlympianDate> dates = new ArrayList();
	ArrayList<String> names = new ArrayList();
	
	
	public DateDatabase() {
		int order=0;
		OlympianTime midday = new OlympianTime(16,0,0);
		OlympianTime lavaT = new OlympianTime(26,72,27);
		
		dates.add(new OlympianDate(midday,4,10,-24));
		names.add("Dark Flames jumps into lava to save his brother.");
		
		order=101;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods successfully conquer the city of Dikti - their first city.");
		
		order=33+101;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The second battle of Dikti is fought as the Titans from Ideon attempt to reconquer the city. The Gods won this battle.");
		
		order=200;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The God army departs from Dikti on route to Ideon.");
		
		order=253;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The God army conquers the city of Ideon, their second city.");
		
		order=319;
		dates.add(dates.get(0).add(1).add(order));
		names.add("After a 66 day resting period in Ideon, the God army splits. Half of them depart southwest toward Erdotur, and the other half departs west toward Siloritis.");
		
		order=352;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Dark Flames' God army reaches and conquers the city of Erdotur, thus granting the Gods three cities.");
		
		order=378;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Dark Flames' army of Gods departs northwest from the city of Erdotur to meet up with Phoenix in Siloritis.");
		
		order=49+319;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Phoenix's army of Gods arrives in the city of Siloritis and conquers it.");
		
		order=413;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Dark Flames' Army of Gods arrives in Siloritis, where they meet up with Phoenix's army, who had already conquered the city forty-five days prior.");
		
		order=471;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods, having four cities under their occupation, depart northward from Silorits in the direction of Parad.");
		
		order=516;
		dates.add(dates.get(0).add(1).add(order));
		names.add("After forty-five long days of marching, the God army arrives in Parad for the first time.");
		
		order=587;
		dates.add(dates.get(0).add(1).add(order));
		names.add("With Theus as their temporary leader, the God Army departs southwest toward Sandri as Dark Flames and Phoenix head to get the Arch Weapons.");
		
		order=621;
		dates.add(dates.get(0).add(1).add(order));
		names.add("With Theus at the helm, the Gods conquer the city of Sandri decisively.");
		
		order=638;
		dates.add(dates.get(0).add(1).add(order));
		names.add("After a short stay in Sandri, Theus' God Army leaves the city and continues moving southwest, toward Otrys.");
		
		order=656;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The God army faces Six Arm's might for the first time, just outside the gates of Otrys. They are beaten badly, and what Gods remain flee northeast toward Sandri. Otos is crucified.");
		
		order=678;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Several days after their defeat by Otrys, the God Army reenters the city of Sandri where they wish to take refuge.");
		
		order=686;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Six Army sieges Sandri, where he drives the Gods out. Along with many Gods, Kayire dies in this battle.");
		
		order=687;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Six Arms commits the buirial genocide of Sandri, where he kills over a thousand innocent Gods by burying them alive.");
		
		order=720;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Having been defeated twice by Six Arms, in Otrys and Sandri, the exhausted God army arrives back in Parad.");
		
		order=726;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods are decisively beaten by Six Arms in Parad. After he takes the city, Six Arms burns down the Oracle's temple.");
		
		order=750;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The mid-battle is fought in the land between Parad and Siloitis. Six Arms is killed by Dark Flames and the Gods win their first battle in ages.");
		
		order=777;
		dates.add(dates.get(0).add(1).add(order));
		names.add("In the aftermath of having been pushed back greatly by Six Arms, the Gods reconquer Parad.");
		
		order=846;
		dates.add(dates.get(0).add(1).add(order));
		names.add("After a long stay of sixty-nine days in Parad, (to fix what they could of Six Arms' destruction), the Gods finally depart for the second time toward Sandri.");
		
		order=881;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods arrive in Sandri for the second time. They successfully reconquer the city.");

		order=938;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods depart from Sandri the second time. They head toward Otrys.");

		order=958;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Having been brutally defeated in their first attempt at taking Otrys, 302 days prior, the Gods finally manage to take the city.");

		order=1048;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods spend a large span of time in Otrys as they plan their invasion of Dadanem. Finally they depart northwest.");

		order=24+1048;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Dark Flames takes out a titan camp just inside of Dadanem, tricking the line into letting the God army through.");

		order=1102;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods conquer Kronostia.");

		order=1177;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods depart west from Kronostia on route to Adarta.");

		order=1201;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The God army arrives in Adarta. There they conquer the city.");

		order=1239;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods split up for their final time, out of Adarta. Dark Flames and half the God army departs west for Adarta, while Phoenix departs northwest.");

		order=1330;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Dark Flames arrives in Hyper after the longest march of the entire war. With the help of Amiran and his Ghosts, the Gods conquer the city.");

		order=1352;
		dates.add(dates.get(0).add(1).add(order));
		names.add("After a short rest period in Hyper, Dark Flames and his army departs northeast to meet up with Phoenix.");

		order=1381;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Dark Flames and Phoenix work together to conquer Sinicara's city. Sinicara dies in the battle.");

		order=1389;
		dates.add(dates.get(0).add(1).add(order));
		names.add("Having taken every city but the capital, Dark Flames and Phoenix depart northward out of Sinicara's city toward Olympus.");

		order=1402;
		dates.add(dates.get(0).add(1).add(order));
		names.add("The Gods face the Wikka and Dark Flames is supposedly killed. With his brother gone, Phoenix's worry exponentiates.");

		dates.add(new OlympianDate(new OlympianTime(18,1,29),4,6,0));
		names.add("The War of the Gods and the Titans ends with a victory for the Gods as Kronos falls in battle and the city of Olympus is taken.");
		
		
		dates.get(0).setTime(lavaT);
	}
	public void sort(boolean isYear) {
		int n = dates.size();
        for (int i = 0; i < n-1; i++) {
        	for (int j = 0; j < n-i-1; j++) {
        		OlympianDate j1=dates.get(j+1);
        		OlympianDate j0=dates.get(j);
        		boolean checker=(new OlympianDate(j1.getDay(),j1.getSection(),0)).before(new OlympianDate(j0.getDay(),j0.getSection(),0));
        		if (isYear) {
        			checker=j1.before(j0);
        		}
                if (checker) { 
                    OlympianDate temp = dates.get(j); 
                    dates.set(j,dates.get(j+1)); 
                    dates.set(j+1,temp);
                    
                    String temp2 = names.get(j);
                    names.set(j, names.get(j+1));
                    names.set(j+1, temp2);
                }
        	}
        }
	}
	@Override
	public String toString() {
		String str="";
		for (int i=0; i<dates.size()&&i<names.size(); i++) {
			str+=(dates.get(i).toString(false)+"\t:\t"+names.get(i)+"\n");
		}
		return str;
	}
}
