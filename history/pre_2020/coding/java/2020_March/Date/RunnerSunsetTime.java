public class RunnerSunsetTime {

	public static void main(String[] args) {
		OlympianDate oly = new OlympianDate(4,10,-23);
		OlympianTime sunset = oly.getSunsetTime(new SpherePoint(toRad(37.56369083972795),toRad(-122.07303098244175)));
		System.out.println(sunset);
	}

	private static double toRad(double deg) {
		return deg*Math.PI/180;
	}
	private static double toDeg(double rad) {
		return rad/(Math.PI/180);
	}
}
