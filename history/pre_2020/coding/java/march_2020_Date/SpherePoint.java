public class SpherePoint {
	private double lat;
	private double lon;
	private double radius=3185.504;
	public SpherePoint(double latInput, double lonInput) {
		lat=latInput;
		lon=lonInput;
	}
	public SpherePoint(double latInput, double lonInput, double radiusInput) {
		lat=latInput;
		lon=lonInput;
		radius=radiusInput;
	}
	public SpherePoint(double[] input) {
		lat=input[0];
		lon=input[1];
		if (input.length>=3) {
			radius=input[2];
		}
	}
	public SpherePoint() {
		lat=Math.PI/2.0;
		lon=0;
	}
	
	
	
	public void setCoor(double latSet, double lonSet) {
		lat=latSet;
		lon=lonSet;
	}
	public void setCoor(double[] set) {
		lat=set[0];
		lon=set[1];
	}
	public void setCoor(SpherePoint point) {
		lat=point.getLat();
		lon=point.getLon();
		radius=point.getRadius();
	}
	public void setRadius(double rad) {
		radius=rad;
	}
	public void setLat(double newLat) {
		lat=newLat;
	}
	public void setLon(double newLon) {
		lon=newLon;
	}
	public double getLat() {
		return lat;
	}
	public double getLon() {
		return lon;
	}
	public double[] getCoor() {
		double[] res= {lat,lon};
		return res;
	}
	public double getRadius() {
		return radius;
	}
	public double[] getMidpoint(double lat2, double lon2) {
		double x1=Math.cos(lon)*Math.cos(lat);
		double y1=Math.sin(lon)*Math.cos(lat);
		double z1=Math.sin(lat);
		
		double x2=Math.cos(lon2)*Math.cos(lat2);
		double y2=Math.sin(lon2)*Math.cos(lat2);
		double z2=Math.sin(lat2);
		
		double x3=(x1+x2)/2.0;
		double y3=(y1+y2)/2.0;
		double z3=(z1+z2)/2.0;
		double l=Math.sqrt(x3*x3 + y3*y3 + z3*z3);
		
		double x4=x3/l;
		double y4=y3/l;
		double z4=z3/l;
		
		double latM=Math.asin(z4);
		double lonM=Math.atan2(y4,x4);
		
		double[] res= {latM,lonM};
		return res;
	}
	public double[] getMidpoint(double[] point2) {
		return getMidpoint(point2[0],point2[1]);
	}
	public SpherePoint getMidpoint(SpherePoint point2) {
		double[] arr = getMidpoint(point2.getLat(),point2.getLon());
		SpherePoint pM = new SpherePoint(arr);
		return pM;
	}
	/*public double[] getMidpointRhumb(double lat2, double lon2) {
		double lon1=lon;
		if (Math.abs(lon2-lon1) > Math.PI) lon1 += 2*Math.PI; // crossing anti-meridian

		double latR = (lat+lat2)/2;
		double f1 = Math.tan(Math.PI/4 + lat/2);
		double f2 = Math.tan(Math.PI/4 + lat2/2);
		double f3 = Math.tan(Math.PI/4 + latR/2);
		double lonR = ( (lat2-lon1)*Math.log(f3) + lon1*Math.log(f2) - lon2*Math.log(f1) ) / Math.log(f2/f1);

		if (!Double.isFinite(lonR)) lonR = (lon1+lon2)/2; // parallel of latitude
		double[] res = {latR,lonR};
		return res;
	}
	public double[] getMidpointRhumb(double[] point2) {
		return getMidpointRhumb(point2[0],point2[1]);
	}*/
	private double hav(double theta) {
		return (1-Math.cos(theta))/2;
	}
	public double getDistance(double lat2, double lon2) {
		return getDistance(lat,lon,lat2,lon2);
	}
	public double getDistance(double lat1, double lon1, double lat2, double lon2) {
		double a = Math.sin((lat2-lat1)/2) * Math.sin((lat2-lat1)/2) +
		        Math.cos(lat1) * Math.cos(lat2) *
		        Math.sin((lon2-lon1)/2) * Math.sin((lon2-lon1)/2);
		double c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));

		double d = radius * c;
		return d;
	}
	public double getDistance(double[] point2) {
		return getDistance(point2[0],point2[1]);
	}
	public double getDistance(SpherePoint point2) {
		return getDistance(point2.getLat(),point2.getLon());
	}
	public String azimToString(double azim) {
		double bearD = toDeg(azim);
		if (bearD>180) {
			bearD-=360;
		}
		String direc = "";
		if (Math.abs(bearD)<22.5) {
			direc="North";
		}else if (Math.abs(bearD-45)<22.5) {
			direc="Northeast";
		}else if (Math.abs(bearD-90)<22.5) {
			direc="East";
		}else if (Math.abs(bearD-135)<22.5) {
			direc="Southeast";
		}else if (Math.abs(bearD-180)<22.5) {
			direc="South";
		}else if (Math.abs(bearD+135)<22.5) {
			direc="Southwest";
		}else if (Math.abs(bearD+90)<22.5) {
			direc="West";
		}else {
			direc="Northwest";
		}
		return direc;
	}
	private double toRad(double deg) {
		return deg*Math.PI/180;
	}
	private double toDeg(double rad) {
		return rad/(Math.PI/180);
	}
	public void imgToCoor(double x, double y) {
		double xn=558.853;
		double yn=578.931;
		
		double laRad2=(Math.sqrt(Math.pow(x-xn, 2)+Math.pow(y-yn, 2)));
		double lat2=90-(laRad2/(6.6835916431058364273644565252263));
		
		double loAngRot2=Math.atan(0-(yn-y)/(xn-x));
		if (x-xn<0) {
			loAngRot2-=Math.PI;
		}else if (x==xn) {
			loAngRot2=Math.PI/2;
		}
		if (loAngRot2<0) {
			loAngRot2+=2*Math.PI;
		}
		loAngRot2+=2.9147780230525227740777756120043-Math.PI;
		double lon2=Math.toDegrees(loAngRot2);
		
		lon2=0-lon2;
		if (lon2<=-180) {
			lon2+=360;
		}
		
		lat=toRad(lat2);
		lon=toRad(lon2);
	}
	public void imgToCoor(double[] img) {
		imgToCoor(img[0],img[1]);
	}
	public void imgToCoor(double[] img, Holder mapType) {
		if (mapType.get()==0) {
			imgToCoor(img);
		}else if (mapType.get()==1) {
			double x = img[0];
			double y = img[1];
			lon = 0-((x/984-0.5)*2*Math.PI);
			lat = ((0.5-y/(984/2.0))*Math.PI);
		}
	}
	public void imgToCoor(double x, double y, Holder mapType) {
		double[] coor = {x,y};
		imgToCoor(coor,mapType);
	}
	public double[] coorToImg() {
		double lonRot=lon+(2.9147780230525227740777756120043-Math.PI);
		double capRad=(90-toDeg(lat))*6.6835916431058364273644565252263;
		
		double x=capRad*Math.cos(lonRot);
		x+=558.853;
		double y=capRad*Math.sin(lonRot);
		y+=578.931;
		
		double[] res= {x,y};
		return res;
	}
	public double[] coorToImg(Holder mapType) {
		if (mapType.get()==0) {
			return coorToImg();
		}else if (mapType.get()==1) {
			double x = (0.5-(lon/(2*Math.PI)))*984;
			double y = (0.5-lat/(Math.PI))*(984/2.0);
			double[] xy = {x,y};
			return xy;
		}
		return new double[2];
	}
	public double getTriArea(double lat2, double lon2, double lat3, double lon3) {
		double a=(getDistance(lat2,lon2,lat3,lon3))/(radius);
		double b=(getDistance(lat3,lon3))/(radius);
		double c=(getDistance(lat2,lon2))/(radius);
		double cosA=(Math.cos(a)-Math.cos(c)*Math.cos(b))/(Math.sin(c)*Math.sin(b));
		double cosB=(Math.cos(b)-Math.cos(a)*Math.cos(c))/(Math.sin(a)*Math.sin(c));
		double cosC=(Math.cos(c)-Math.cos(a)*Math.cos(b))/(Math.sin(a)*Math.sin(b));
		double area=(Math.acos(cosA)+Math.acos(cosB)+Math.acos(cosC)-Math.PI)*radius*radius;
		
		return area;
	}
	public double getTriArea(double[] p2, double[] p3) {
		return getTriArea(p2[0],p2[1],p3[0],p3[1]);
	}
	public double getTriArea(SpherePoint p2, SpherePoint p3) {
		return getTriArea(p2.getLat(),p2.getLon(),p3.getLat(),p3.getLon());
	}
	public SpherePoint getBearingPlace(double bear, double dist) {
		double lat2 = Math.asin( Math.sin(lat)*Math.cos(dist/radius) +
                Math.cos(lat)*Math.sin(dist/radius)*Math.cos(bear) );
		double lon2 = lon + Math.atan2(Math.sin(bear)*Math.sin(dist/radius)*Math.cos(lat),
                     Math.cos(dist/radius)-Math.sin(lat)*Math.sin(lat2));
		SpherePoint place = new SpherePoint(lat2,lon2,radius);
		return place;
	}
	public double getForwardAzimuth(SpherePoint p2) {
		double y = Math.sin(p2.getLon()-getLon()) * Math.cos(p2.getLat());
		double x = Math.cos(getLat())*Math.sin(p2.getLat()) -
		        Math.sin(getLat())*Math.cos(p2.getLat())*Math.cos(p2.getLon()-getLon());
		double brng = 0-Math.atan2(y, x);
		return brng;
	}
}
