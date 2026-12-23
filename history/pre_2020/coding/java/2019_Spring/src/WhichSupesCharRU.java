import java.util.Scanner;
import java.util.ArrayList;
import java.util.List;
public class WhichSupesCharRU {
	public static void main(String args[]) {
		double where=0;
		List Quest=new ArrayList();
		Quest=GenList();
		String sh1 = " Enter \"y\" for YES, \"p\" for PROBABLY, \"idk\" for DON'T KNOW, \"pn\" for probably not, and \"n\" for no.";
		while (Quest.size()>0) {
			where+=AskW((Quest.get(0))+sh1);
			Quest.remove(0);
		}
		System.out.println(where);
	}
	public static List GenList() {
		List list=new ArrayList();
		list.add((int) (Math.random()*(list.size()-1)), "Has your character ever been a part of the Underworld Empire?");
		list.add((int) (Math.random()*(list.size()-1)), "Does your character fight with a sword?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character a female?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character a human?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character a titan?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character related to Phoenix?");
		list.add((int) (Math.random()*(list.size()-1)), "Was your character around for the War of the Gods and the Titans?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character intelligent?");
		list.add((int) (Math.random()*(list.size()-1)), "Can your character use dark magic?");
		list.add((int) (Math.random()*(list.size()-1)), "Has your character ever fought in battle?");
		list.add((int) (Math.random()*(list.size()-1)), "Was your character born on the Underworld?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character a B God?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character primordial?");
		list.add((int) (Math.random()*(list.size()-1)), "Is your character a demigod?");
		return list;
		
	}
	public static double AskW(String ques) {
		String have=AskS(ques);
		if (have.equals("y")) {
			return 1;
		}else if (have.equals("p")) {
			return 0.75;
		}else if (have.equals("idk")) {
			return 0.5;
		}else if (have.equals("pn")) {
			return 0.25;
		}else {
			return 0;
		}
	}
	public static double AskD(String ques) {
		Scanner kybd = new Scanner(System.in);
		System.out.println(ques);
		return kybd.nextDouble();
	}
	public static String AskS(String ques) {
		Scanner kybd = new Scanner(System.in);
		System.out.println(ques);
		return kybd.nextLine();
	}
}