public class BinaryPlanetCalc {
	public static void main(String args[]) {
		double sMass=205773.5;
		double sRad=76.615;
		double o1Rad=9773.4712865;
		double o1Ecc=0.049787068367863943;
		double p1Mass=0.809;
		double p1Rad=0.9307;
		double p2Mass=0.5;
		double p2Rad=0.5;
		double pDist=((745210.0)/(63781.0));
		double poEcc=0;
		double poInc=180/Math.PI;
		double poAng1=0;
		boolean isPlanet1=false;
		double longitude=0;
		double latitude=42.3944785;//42.3944785
		double x = 0;
		double y=0;
		double z=0;
		double alt=0;
		double azi=0;
		double solarDec=0;
		double ph=0;
		double tSpan=((1874.0)/(15.0))/(365.0+(5/24.0)+(48/(60.0*24))+(46/(3600.0*24)))/(1.0);
		int mi=(int) (144/tSpan);
		double time=0;
		
		//System.out.println(tSpan);
		double alt1=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,18);
		double alt2=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,20);
		double altD=alt1-alt2;
		double aziD=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,19)-getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,21);
		double ph1=Math.pow(Math.sin(altD/2), 2)+Math.cos(alt1)*Math.cos(alt2)+Math.pow(Math.sin(aziD/2), 2);
		double skyDist=2*Math.atan2(Math.sqrt(ph1), Math.sqrt(1-ph1));
		double skyDistMin=2*Math.PI;
		for (int i=0; /* i<mi */skyDist>skyDistMin ; i++) {
			time=i*((tSpan)/(Double.valueOf(mi)));
			x=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,9);
			y=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,10);
			z=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,11);
			alt=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,4);
			azi=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,15);
			solarDec=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,16);
			ph=getOrbit(sMass,sRad,o1Rad,o1Ecc,p1Mass,p1Rad,p2Mass,p2Rad,pDist,poEcc,poInc,poAng1,time, isPlanet1, longitude, latitude,17);
			System.out.println(alt+"\t"+azi);
			
		}
		
	}
	public static double getOrbit(double sMass, double sRad, double o1Rad, double o1Ecc, double p1Mass, double p1Rad, double p2Mass, double p2Rad, double pDist, double poEcc, double poInc, double poAng1, double time, boolean isPlanet1, double longitude, double latitude, int typ) {// Values are in Earth Masses, Earth Radii, or Earth Years
		poInc=poInc/(180.0/(Math.PI));
		latitude=latitude/(180.0/(Math.PI));
		longitude=longitude/(180.0/(Math.PI));
		double o1Period=((1874.0)/(15.0))/(365.0+(5/24.0)+(48/(60.0*24))+(46/(3600.0*24)));
		double poPeriod=(2.048087431693989)/(365.0+(5/24.0)+(48/(60.0*24))+(46/(3600.0*24)));
		double planDay=(((1874.0)/(15.0))/(60.0))/(365.0+(5/24.0)+(48/(60.0*24))+(46/(3600.0*24)));
		double o1Angle=(time/o1Period)*(2*Math.PI);
		o1Angle=modD(o1Angle,Math.PI*2);
		double o1SminA=o1Rad*Math.sqrt(1-(Math.pow(o1Ecc, 2)));
		double bx=o1Rad*Math.cos(o1Angle);//Semimajor Axis of Orbit's Axis
		double by=0;//Up and Down
		double bz=(o1SminA)*Math.sin(o1Angle);//Semiminor Axis of Orbit's Axis
		double p1oRad=pDist*((p2Mass)/(p1Mass+p2Mass));//Distance from Planet 1 to the Barycenter
		double p2oRad=pDist-p1oRad;//Distance from Planet 2 to the Barycenter
		double p1Prog=(time/poPeriod)*(2*Math.PI);
		double p2Prog=modD((p1Prog+Math.PI),(2*Math.PI));
		p1Prog=modD(p1Prog,Math.PI*2);
		double p1x=bx+(((Math.cos(poInc))*(Math.cos(poAng1))*((p1oRad)*(Math.cos(p1Prog))))-(1*p1oRad*((Math.sin(poAng1))*(Math.sin(p1Prog)))));
		double p1y=by+(p1oRad*Math.sin(p1Prog)*Math.cos(poInc));
		double p1z=bz+(((Math.cos(poInc))*(Math.cos(poAng1))*((p1oRad)*(Math.cos(p1Prog))))+(1*p1oRad*((Math.sin(poAng1))*(Math.sin(p1Prog)))));
		double p2x=bx+(((Math.cos(poInc))*(Math.cos(poAng1))*((p2oRad)*(Math.cos(p2Prog))))-(1*p2oRad*((Math.sin(poAng1))*(Math.sin(p2Prog)))));
		double p2y=by+(p2oRad*Math.sin(p2Prog)*Math.cos(poInc));
		double p2z=bz+(((Math.cos(poInc))*(Math.cos(poAng1))*((p2oRad)*(Math.cos(p2Prog))))+(1*p2oRad*((Math.sin(poAng1))*(Math.sin(p2Prog)))));
		double pRoPro=(time/poPeriod)*(2*Math.PI);//Planet rotation progression
		pRoPro+=longitude+(Math.PI / 2.0);//The extra 90 degrees makes it so that the pRoPro 0 starts out facing the star, at time 0
		pRoPro=modD(pRoPro,2*Math.PI);
		double pHoPro=(time/planDay)*(2*Math.PI);//Planet hour progression
		pHoPro+=longitude;
		pHoPro=modD(pHoPro,2*Math.PI);
		if (pHoPro>=Math.PI) {
			pHoPro-=2*Math.PI;
		}
		
		
		double planRad=p2Rad;
		double planX=p2x;
		double planY=p2y;
		double planZ=p2z;
		double planTilt=poInc;
		if (isPlanet1) {
			planRad=p1Rad;
			planX=p1x;
			planY=p1y;
			planZ=p1z;
		}
		double phx=(planRad*Math.cos(latitude)*Math.sin(pRoPro));//"Place Holder x"
		double phy=(planRad*Math.sin(latitude));
		double phz=0-(planRad*Math.cos(latitude)*Math.cos(pRoPro));
		double x=planX+((phx*Math.cos(planTilt))-(phy*Math.sin(planTilt)));//Counterclockwise rotation here to account for the axial tilt
		double y=planY+((phx*Math.sin(planTilt))+(phy*Math.cos(planTilt)));
		double z=planZ+phz;
		
		
		
		
		phx=(planRad*Math.cos(Math.PI/2.0)*Math.sin(pRoPro));//"Place Holder x"
		phy=(planRad*Math.sin((Math.PI/2.0)));
		phz=0-(planRad*Math.cos((Math.PI/2.0))*Math.cos(pRoPro));
		double Nx=planX+((phx*Math.cos(planTilt))-(phy*Math.sin(planTilt)));//Counterclockwise rotation here to account for the axial tilt
		double Ny=planY+((phx*Math.sin(planTilt))+(phy*Math.cos(planTilt)));
		double Nz=planZ+phz;
		
		double d2=Math.sqrt((Math.pow(planX, 2))+(Math.pow(planY, 2))+(Math.pow(planZ, 2)));
		double d1=Math.sqrt((Math.pow(x, 2))+(Math.pow(y, 2))+(Math.pow(z, 2)));
		double ph1=(((d2*d2)-(d1*d1)-(planRad*planRad))/(2.0*d1*planRad));
		double sunSkyElevation=Math.acos(ph1)-(Math.PI/2.0);
		double precision=1000;
		phx=Nx;
		phy=Ny;
		phz=Nz;
		int ph2=6;
		int ph3=0;
		double ph4=Ny;
		while ((Math.sqrt(Math.pow(phx-x, 2)+Math.pow(phy-y, 2)+Math.pow(phz-z, 2))>0.0004095658)||(Math.sqrt(Math.pow(planX-((phx+x)/2), 2)+Math.pow(ph4-((phy+y)/2), 2)+Math.pow(planZ-((phz+z)/2), 2))-planRad>0.0004095658)) {
			ph1=planRad/Double.valueOf(ph2);
			while (Math.sqrt(Math.pow(planX-((phx+x)/2), 2)+Math.pow(ph4-((phy+y)/2), 2)+Math.pow(planZ-((phz+z)/2), 2))<planRad) {
				ph4+=ph1;//Moving the North's Y up
			}
			ph2++;
			if (Math.sqrt(Math.pow(phx-x, 2)+Math.pow(phy-y, 2)+Math.pow(phz-z, 2))>0.0004095658) {
				phx=(phx+x)/2;
				phy=(phy+y)/2;
				phz=(phz+z)/2;
			}
			ph3++;
			while (Math.sqrt(Math.pow(planX-((phx+x)/2), 2)+Math.pow(ph4-((phy+y)/2), 2)+Math.pow(planZ-((phz+z)/2), 2))-planRad>0.0004095658) {
				if (Math.sqrt(Math.pow(phx-x, 2)+Math.pow(phy-y, 2)+Math.pow(phz-z, 2))>0.0004095658) {
					ph4-=ph1;
				}else {
					ph4-=(0.0004095658)/(Math.random()*(256-64) + 64);
				}
			}
		}
		Ny=ph4;
		double d3=d1*Math.cos(sunSkyElevation);//Base Radius of the Cone at the star side
		double d4=d1*Math.sin(sunSkyElevation);//Height of the cone from the base center to the viewpoint on the planet
		ph1=d3/((Math.sqrt(Math.pow(Nx-x, 2)+Math.pow(Ny-y, 2)+Math.pow(Nz-z, 2))));//The ratio from the cone's radius to the line segment's length
		Nx=Nx+(ph1*(x-Nx));
		Ny=Ny+(ph1*(y-Ny));
		Nz=Nz+(ph1*(z-Nz));
		ph1=d4/((Math.sqrt(Math.pow(planX-x, 2)+Math.pow(planY-y, 2)+Math.pow(planZ-z, 2))));
		double Ox=planX+(ph1*(x-planX));//"Cx" meaning "Cone Center x"
		double Oy=planY+(ph1*(y-planY));
		double Oz=planZ+(ph1*(z-planZ));
		double d5=Math.sqrt(Math.pow(Nx, 2)+Math.pow(Ny, 2)+Math.pow(Nz, 2));
		double sunSkyAzimuth = (2.0 * Math.asin((d5)/(2*d1*Math.cos(sunSkyElevation))))-(Math.PI/2);
		double sunSkyElevation2 = arcsin((y)/(Math.sqrt(Math.pow(x, 2)+Math.pow(y, 2)+Math.pow(z, 2))),true);
		double sunSkyAzimuth2 = Math.atan2(x, z);
		double p1SkyElevation2 = arcsin((y-p1y)/(Math.sqrt(Math.pow(x-p1x, 2)+Math.pow(y-p1y, 2)+Math.pow(z-p1z, 2))),true);//opSkyElevation2: Other planet's elevation with same cartesian axes as other
		double p1SkyAzimuth2 = Math.atan2(x-p1x, z-p1z);
		
		double solarDec=2*Math.atan((Math.sin(latitude)-Math.sqrt(0-Math.pow(Math.sin(sunSkyElevation), 2)+(Math.pow(Math.cos(pHoPro), 2)*Math.pow(Math.cos(latitude), 2))+Math.pow(Math.sin(latitude), 2) ))/((Math.pow(Math.sin(sunSkyElevation), 2))+((Math.pow(Math.cos(pHoPro), 2))*(Math.pow(Math.cos(latitude), 2)))));
		double ph5=(((Math.sin(solarDec))*(Math.cos(latitude)))-((Math.cos(solarDec))*(Math.cos(pHoPro))*(Math.sin(latitude))))/(Math.cos(sunSkyElevation));
		double sunSkyAzimuth3=Math.sqrt(Math.pow((Math.PI/2)-arcsin(ph5,true), 2)+Math.pow(arcsin(ph5,false), 2));
		if (pHoPro>0) {
			sunSkyAzimuth3=(2.0*Math.PI)-sunSkyAzimuth3;
		}
		
		
		
		
		
		double res=x;
		if (typ==2) {
			res=y;
		}else if (typ==3) {
			res=z;
		}else if (typ==4) {
			res=sunSkyElevation;
		}else if (typ==5) {
			res=sunSkyAzimuth;
		}else if (typ==6) {
			res=planX;
		}else if (typ==7) {
			res=planY;
		}else if (typ==8) {
			res=planZ;
		}else if (typ==9) {
			res=Math.abs(x-bx);
		}else if (typ==10) {
			res=Math.abs(y-by);
		}else if (typ==11) {
			res=Math.abs(z-bz);
		}else if (typ==12) {
			res=Math.abs(planX-x);
		}else if (typ==13) {
			res=Math.abs(planY-y);
		}else if (typ==14) {
			res=Math.abs(planZ-z);
		}else if (typ==15) {
			res=sunSkyAzimuth3;
		}else if (typ==16) {
			res=solarDec;
		}else if (typ==17) {
			res=ph5;
		}else if (typ==18) {
			res=sunSkyElevation2;
		}else if (typ==19) {
			res=sunSkyAzimuth2;
		}else if (typ==20) {
			res=p1SkyElevation2;
		}else if (typ==21) {
			res=p1SkyAzimuth2;
		}
		return res;
	}
	public static double modD(double a,double b) {
		double res=a/b;
		res=res-Double.valueOf((Math.floor(res)));
		res=res*b;
		return res;
	}
	public static double arcsin(double x, boolean isRP) {
		double res=0;
		double rp=0;
		double ip=0;
		if (ABS(x)>1) {
			double px=ABS(x);
			double im1=px+Math.sqrt((px*px)-1);
			double im2=0-(Math.log(im1));
			ip=im2;
			rp=Math.PI/2;
			if (isNeg(x)) {
				ip=0-ip;
				rp=0-rp;
			}
		}else {
			rp=Math.asin(x);
			ip=0;
		}
		if (isRP) {
			res=rp;
		}else {
			res=ip;
		}
		return res;
	}
	public static double ABS(double num) {
		if (isNeg(num)) {
			return 0-num;
		}else {
			return num;
		}
	}
	public static boolean isNeg(double num) {
		if (num<0) {
			return true;
		}else {
			return false;
		}
	}
}