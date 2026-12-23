public class LicencePlate {
	public static void main(String args[]) {
		System.out.println(GP()+"\n"+GP()+"\n"+GP()+"\n"+GP()+"\n"+GP());
	}
	public static String GP() {
		return ""+Gen(true)+Gen(true)+Gen(true)+Gen(false)+Gen(false)+Gen(false)+Gen(false);
	}
	public static char Gen(boolean isLet) {//if isLet true, return a letter. If it is false, return an integer.
		String GrabBag="0123456789";
		if (isLet) {
			GrabBag="ABCDEFGHIJKLMNOPQRSTUVWXYZ";
		}
		int rand=(int)Math.round((Math.random()*(GrabBag.length()-1)));
		return GrabBag.charAt(rand);
	}
}