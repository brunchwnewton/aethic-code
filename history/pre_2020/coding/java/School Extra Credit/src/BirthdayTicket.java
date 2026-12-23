import java.util.Scanner;
public class BirthdayTicket {
	public static void main(String args[]) {
		Scanner kybd=new Scanner(System.in);
		System.out.println("Enter your speed below:");
		double speed=kybd.nextDouble();
		System.out.println("Is it your birthday?");
		String Sbday=kybd.nextLine();
		boolean bday=(Sbday.equals("Yes"))||(Sbday.equals("yes"))||(Sbday.equals("True"))||(Sbday.equals("true"))||(Sbday.equals("Yep"))||(Sbday.equals("yep"))||(Sbday.equals("Yup"))||(Sbday.equals("yup"))||(Sbday.equals("Totes"))||(Sbday.equals("totes"))||(Sbday.equals("Totally"))||(Sbday.equals("totally"))||(Sbday.equals("Y"))||(Sbday.equals("y"));
		
	}
}