import java.util.concurrent.TimeUnit;
public class Timekepper {
	public static void main(String args[]) {
		int time=0;
		while (1==1) {
			try {
				TimeUnit.MILLISECONDS.sleep(2456);
			} catch (InterruptedException e) {
				// TODO Auto-generated catch block
				e.printStackTrace();
			}
			time+=1;
			System.out.println(time);
		}
	}
}