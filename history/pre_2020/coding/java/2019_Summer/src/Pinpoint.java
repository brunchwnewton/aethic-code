import java.util.ArrayList;
public class Pinpoint {
	public static void main(String[] args) {
		double cuLe=144;
		ArrayList source = new ArrayList();
		for (int i=0; i<3; i++) {
			source.add(((Math.random()*2)-1)*cuLe);
		}
		System.out.println(source);
	}

}
