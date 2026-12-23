import java.awt.Graphics;
import java.util.Scanner;
public class GhostLocation {
	public static void main(String[] args) {
		Scanner console = new Scanner(System.in);
		System.out.print("CYLINDER: ");
		double cylinder=console.nextDouble();
		System.out.print("MAJOR ANGLE: ");
		double major=console.nextDouble();
		System.out.print("HEIGHT: ");
		double height=console.nextDouble();;
		//Measured in kilometers - positive y values are "up" - the center of mass is at point (0,0,0) - the point (119.58243,0,0) is part of the "prime meridian"
		double cRad=((0.63439478*cylinder)+28.229582);
		double tRad=45.67642416;
		double y=height*45.676424/72;
		double x=(Math.cos(major))*cRad;
		double z=(Math.sin(major))*cRad;
		double maxH=Math.sqrt(Math.pow(tRad,2)-Math.pow(((0.63439478*cylinder)-tRad),2));
		double rotVel=54.7854*cRad;//In kilometers per hour
		double gravity=(rotVel*rotVel)/cRad;//In km/hr^2
		gravity*=125.0/15886773.0;//In earth gravities
		System.out.println("("+x+", "+y+", "+z+")");
		System.out.print("You are ");
		boolean isInside=Math.abs(y)<=maxH;
		if (isInside) {
			System.out.print("INSIDE");
		}else {
			System.out.print("OUTSIDE");
		}
		System.out.print("\t\tMax Ship y = "+maxH+" -> "+(maxH*72.0/tRad)+" H\nGravity = "+gravity+" Earth\t\tRotational Velocity = "+rotVel+" km/hr = "+(rotVel/(25146.0/15625.0))+" mph");
		int pLen=1340;
		int pHei=656;
		double gcSiRat=0.75;
		DrawingPanel panel = new DrawingPanel(pLen,pHei);
		Graphics g = panel.getGraphics();
		int gcDiam=(int) (Math.min(pLen,pHei)*(gcSiRat));
		g.drawOval((pLen-gcDiam)/2,(pHei-gcDiam)/2,gcDiam,gcDiam);
		int gDotDiam=8;
		g.fillOval(((pLen-gcDiam)/2)+((int) ((cylinder/144.0*gcDiam)-(gDotDiam/2.0))),(pHei/2)+((int) (((0-height)/144.0*gcDiam)-(gDotDiam/2.0))),gDotDiam,gDotDiam);
	}

}
