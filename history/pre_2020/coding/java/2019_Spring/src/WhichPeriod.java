import java.util.Scanner;
import java.util.ArrayList;
public class WhichPeriod {
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("How many millions of years ago?");
		double mya=kybd.nextDouble();
		System.out.println("\n"+getTimePeriod(mya,3)+"\n\n"+getTimePeriod(mya,5)+"\t\t"+getTimePeriod(mya,4)+"\t\t"+getTimePeriod(mya,3)+"\t\t"+getTimePeriod(mya,2)+"\t\t"+getTimePeriod(mya,1));
	}
	public static String getTimePeriod(double mya, int typ) {
		String stage="";
		String epoch="";
		String period="";
		String era="";
		String eon="";
		ArrayList <String> ls=listTimes(1);
		int on=0;
		if (mya<=0.0042) {
			on=0;
		}else if (mya<=0.0082) {
			on=(1);
		}else if (mya<=0.0117) {
			on=(2);
		}else if (mya<=0.126) {
			on=(3);
		}else if (mya<=	0.781) {
			on=(4);
		}else if (mya<=	1.80) {
			on=(5);
		}else if (mya<=2.58) {
			on=(6);
		}else if (mya<=3.6) {
			on=(7);
		}else if (mya<=(16.0/3.0)) {
			on=(8);
		}else if (mya<=7.246) {
			on=(9);
		}else if (mya<=11.63) {
			on=(10);
		}else if (mya<=13.82) {
			on=(11);
		}else if (mya<=15.97) {
			on=(12);
		}else if (mya<=20.44) {
			on=(13);
		}else if (mya<=23.03) {
			on=(14);
		}else if (mya<=27.82) {
			on=(15);
		}else if (mya<=33.9) {
			on=(16);
		}else if (mya<=37.8) {
			on=(17);
		}else if (mya<=	41.2) {
			on=(18);
		}else if (mya<=47.8) {
			on=(19);
		}else if (mya<=56.0) {
			on=(20);
		}else if (mya<=59.2) {
			on=(21);
		}else if (mya<=61.6) {
			on=(22);
		}else if (mya<=66.0) {
			on=(23);
		}else if (mya<=72.1) {
			on=(24);
		}else if (mya<=83.6) {
			on=(25);
		}else if (mya<=86.3) {
			on=(26);
		}else if (mya<=89.8) {
			on=(27);
		}else if (mya<=93.9) {
			on=(28);
		}else if (mya<=100.5) {
			on=(29);
		}else if (mya<=113.0) {
			on=(30);
		}else if (mya<=125.0) {
			on=(31);
		}else if (mya<=129.4) {
			on=(32);
		}else if (mya<=132.9) {
			on=(33);
		}else if (mya<=139.8) {
			on=(34);
		}else if (mya<=145.0) {
			on=(35);
		}else if (mya<=152.1) {
			on=(36);
		}else if (mya<=157.3) {
			on=(37);
		}else if (mya<=163.5) {
			on=(38);
		}else if (mya<=166.1) {
			on=(39);
		}else if (mya<=168.3) {
			on=(40);
		}else if (mya<=170.3) {
			on=(41);
		}else if (mya<=174.1) {
			on=(42);
		}else if (mya<=182.7) {
			on=(43);
		}else if (mya<=190.8) {
			on=(44);
		}else if (mya<=199.3) {
			on=(45);
		}else if (mya<=201.3) {
			on=(46);
		}else if (mya<=208.5) {
			on=(47);
		}else if (mya<=227) {
			on=(48);
		}else if (mya<=237) {
			on=(49);
		}else if (mya<=242) {
			on=(50);
		}else if (mya<=247.2) {
			on=(51);
		}else if (mya<=251.2) {
			on=(52);
		}else if (mya<=251.902) {
			on=(53);
		}else if (mya<=254.14) {
			on=(54);
		}else if (mya<=259.1) {
			on=(55);
		}else if (mya<=265.1) {
			on=(56);
		}else if (mya<=268.8) {
			on=(57);
		}else if (mya<=272.95) {
			on=(58);
		}else if (mya<=283.5) {
			on=(59);
		}else if (mya<=290.1) {
			on=(60);
		}else if (mya<=295.0) {
			on=(61);
		}else if (mya<=298.9) {//PERMIAN STARTS HERE
			on=(62);
		}else if (mya<=303.7) {
			on=(63);
		}else if (mya<=307.0) {
			on=(64);
		}else if (mya<=315.2) {
			on=(65);
		}else if (mya<=323.2) {
			on=(66);
		}else if (mya<=330.9) {
			on=(67);
		}else if (mya<=346.7) {
			on=(68);
		}else if (mya<=358.9) {
			on=(69);
		}else if (mya<=372.2) {
			on=(70);
		}else if (mya<=382.7) {
			on=(71);
		}else if (mya<=387.7) {
			on=(72);
		}else if (mya<=393.3) {
			on=(73);
		}else if (mya<=407.6) {
			on=(74);
		}else if (mya<=410.8) {
			on=(75);
		}else if (mya<=419.2) {
			on=(76);
		}else if (mya<=421) {
			on=(77);
		}else if (mya<=422.9) {
			on=(78);
		}else if (mya<=426.2) {
			on=(79);
		}else if (mya<=428.2) {
			on=(80);
		}else if (mya<=436) {
			on=(81);
		}else if (mya<=438.5) {
			on=(82);
		}else if (mya<=443.7) {
			on=(83);
		}else if (mya<=445.2) {
			on=(84);
		}else if (mya<=453) {
			on=(85);
		}else if (mya<=458.4) {
			on=(86);
		}else if (mya<=467.3) {
			on=(87);
		}else if (mya<=470) {
			on=(88);
		}else if (mya<=477.7) {
			on=(89);
		}else if (mya<=485.4) {
			on=(90);
		}else if (mya<=489.5) {
			on=(91);
		}else if (mya<=494) {
			on=(92);
		}else if (mya<=497) {
			on=(93);
		}else if (mya<=500.5) {
			on=(94);
		}else if (mya<=504.5) {
			on=(95);
		}else if (mya<=509) {
			on=(96);
		}else if (mya<=514) {
			on=(97);
		}else if (mya<=521) {
			on=(98);
		}else if (mya<=529) {
			on=(99);
		}else if (mya<=541) {
			on=(100);
		}else {
			on=(101);
		}
		stage=ls.get(on);
		
		
		
		int on2=0;
		if(on<3) {
			on2=0;
		}else if (on<7) {
			on2=1;
		}else if (on<9) {
			on2=2;
		}else if (on<15) {
			on2=3;
		}else if (on<17) {
			on2=4;
		}else if (on<21) {
			on2=5;
		}else if (on<24) {
			on2=6;
		}else if (on<30) {
			on2=7;
		}else if (on<36) {
			on2=8;
		}else if (on<39) {
			on2=9;
		}else if (on<43) {
			on2=10;
		}else if (on<47) {
			on2=11;
		}else if (on<50) {
			on2=12;
		}else if (on<52) {
			on2=13;
		}else if (on<54) {
			on2=14;
		}else if (on<56) {
			on2=15;
		}else if (on<59) {
			on2=16;
		}else if (on<63) {
			on2=17;
		}else if (on<67) {
			on2=18;
		}else if (on<70) {
			on2=19;
		}else if (on<72) {
			on2=20;
		}else if (on<74) {
			on2=21;
		}else if (on<77) {
			on2=22;
		}else if (on<79) {
			on2=23;
		}else if (on<81) {
			on2=24;
		}else if (on<84) {
			on2=25;
		}else if (on<87) {
			on2=26;
		}else if (on<89) {
			on2=27;
		}else if (on<91) {
			on2=28;
		}else if (on<94) {
			on2=29;
		}else if (on<97) {
			on2=30;
		}else if (on<99) {
			on2=31;
		}else if (on<101) {
			on2=32;
		}else {
			on2=33;
		}
		ls = listTimes(2);
		epoch=ls.get(on2);
		
		
		int on3=0;
		if (on2<2) {
			on3=0;
		}else if (on2<4) {
			on3=1;
		}else if (on2<7) {
			on3=2;
		}else if (on2<9) {
			on3=3;
		}else if (on2<12) {
			on3=4;
		}else if (on2<15) {
			on3=5;
		}else if (on2<18) {
			on3=6;
		}else if (on2<20) {
			on3=7;
		}else if (on2<23) {
			on3=8;
		}else if (on2<26) {
			on3=9;
		}else if (on2<29) {
			on3=10;
		}else if (on2<33) {
			on3=11;
		}else if (mya<=635) {
			on3=12;
		}else if (mya<=720) {
			on3=13;
		}else if (mya<=1000) {
			on3=14;
		}else if (mya<=1200) {
			on3=15;
		}else if (mya<=1400) {
			on3=16;
		}else if (mya<=1600) {
			on3=17;
		}else if (mya<=1800) {
			on3=18;
		}else if (mya<=2050) {
			on3=19;
		}else if (mya<=2300) {
			on3=20;
		}else if (mya<=2500) {
			on3=21;
		}else {
			on3=22;
		}
		ls = listTimes(3);
		period=ls.get(on3);
		
		
		
		int on4=0;
		if (on3<3) {
			on4=0;
		}else if (on3<6) {
			on4=1;
		}else if (on3<12) {
			on4=2;
		}else if (on3<15) {
			on4=3;
		}else if (on3<18) {
			on4=4;
		}else if (on3<22) {
			on4=5;
		}else if (mya<=2800) {
			on4=6;
		}else if (mya<=3200) {
			on4=7;
		}else if (mya<=3600) {
			on4=8;
		}else if (mya<=4000) {
			on4=9;
		}else {
			on4=10;
		}
		ls = listTimes(4);
		era=ls.get(on4);
		
		
		
		int on5=0;
		if (on4<3) {
			on5=0;
		}else if (on4<6) {
			on5=1;
		}else if (on4<10) {
			on5=2;
		}else if (mya<=(4.5*Math.pow(10, 3))) {
			on5=3;
		}else if (mya<=(13.7*Math.pow(10, 3))) {
			on5=4;
		}else if (mya>0) {
			on5=5;
		}else {
			on5=6;
		}
		ls = listTimes(5);
		eon=ls.get(on5);
		
		
		
		String res="";
		if (typ==1) {
			res=stage;
		}else if (typ==2) {
			res=epoch;
		}else if (typ==3) {
			res=period;
		}else if (typ==4) {
			res=era;
		}else if (typ==5) {
			res=eon;
		}
		return res;
	}
	public static ArrayList listTimes(int typ) {
		ArrayList <String> l = new ArrayList();
		if (typ==1) {
			l.add("Meghalayan");
			l.add("Northgrippian");
			l.add("Greenlandian");
			l.add("Tarantian / Late Pleistocene");
			l.add("Chibanian / Middle Pleistocene");
			l.add("Calabrian");
			l.add("Gelasian");
			l.add("Piacenzian");
			l.add("Zanclean");
			l.add("Messinian");
			l.add("Tortonian");
			l.add("Serravallian");
			l.add("Langhian");
			l.add("Burdigalian");
			l.add("Aquitanian");
			l.add("Chattian");
			l.add("Rupelian");
			l.add("Priabonian");
			l.add("Bartonian");
			l.add("Lutetian");
			l.add("Ypresian");
			l.add("Thanetian");
			l.add("Selandian");
			l.add("Danian");
			l.add("Maastrichtian");
			l.add("Campanian");
			l.add("Santonian");
			l.add("Coniacian");
			l.add("Turonian");
			l.add("Cenomanian");
			l.add("Albian");
			l.add("Aptian");
			l.add("Barremian");
			l.add("Hauterivian");
			l.add("Valanginian");
			l.add("Berriasian");
			l.add("Tithonian");
			l.add("Kimmeridgian");
			l.add("Oxfordian");
			l.add("Callovian");
			l.add("Bathonian");
			l.add("Bajocian");
			l.add("Aalenian");
			l.add("Toarcian");
			l.add("Pliensbachian");
			l.add("Sinemurian");
			l.add("Hettangian");
			l.add("Rhaetian");
			l.add("Norian");
			l.add("Carnian");
			l.add("Ladinian");
			l.add("Anisian");
			l.add("Olenekian");
			l.add("Induan");
			l.add("Changhsingian");
			l.add("Wuchiapingian");
			l.add("Capitanian");
			l.add("Wordian");
			l.add("Roadian");
			l.add("Kungurian");
			l.add("Artinskian");
			l.add("Sakmarian");
			l.add("Asselian");
			l.add("Gzhelian");
			l.add("Kasimovian");
			l.add("Moscovian");
			l.add("Bashkirian");
			l.add("Serpukhovian");
			l.add("Viséan");
			l.add("Tournaisian");
			l.add("Famennian");
			l.add("Frasnian");
			l.add("Givetian");
			l.add("Eifelian");
			l.add("Emsian");
			l.add("Pragian");
			l.add("Lochkovian");
			l.add("Ludfordian");
			l.add("Gorstian");
			l.add("Homerian");
			l.add("Sheinwoodian");
			l.add("Telychian");
			l.add("Aeronian");
			l.add("Rhuddanian");
			l.add("Hirnantian");
			l.add("Katian");
			l.add("Sandbian");
			l.add("Darriwilian");
			l.add("Dapingian");
			l.add("Floian");
			l.add("Tremadocian");
			l.add("Cambrian Stage 10");
			l.add("Jiangshanian");
			l.add("Paibian");
			l.add("Guzhangian");
			l.add("Drumian");
			l.add("Wuliuan");
			l.add("Cambrian Stage 4");
			l.add("Cambrian Stage 3");
			l.add("Cambrian Stage 2");
			l.add("Fortunian");
			l.add("");
		}else if(typ==2) {
			l.add("Holocene");
			l.add("Pleistocene");
			l.add("Pliocene");
			l.add("Miocene");
			l.add("Oligocene");
			l.add("Eocene");
			l.add("Paleocene");
			l.add("Late Cretaceous");
			l.add("Early Cretaceous");
			l.add("Late Jurassic");
			l.add("Middle Jurassic");
			l.add("Early Jurassic");
			l.add("Late Triassic");
			l.add("Middle Triassic");
			l.add("Early Triassic");
			l.add("Lopingian");
			l.add("Guadalupian");
			l.add("Cisuralian");
			l.add("Pennsylvanian");
			l.add("Mississippian");
			l.add("Late Devonian");
			l.add("Middle Devonian");
			l.add("Early Devonian");
			l.add("Ludlow");
			l.add("Wenlock");
			l.add("Llandovery");
			l.add("Late Ordovician");
			l.add("Middle Ordovician");
			l.add("Early Ordovician");
			l.add("Furongian");
			l.add("Miaolingian");
			l.add("Cambrian Series 2");
			l.add("Terreneuvian");
			l.add("");
		}else if (typ==3) {
			l.add("Quaternary");
			l.add("Neogene");
			l.add("Paleogene");
			l.add("Cretaceous");
			l.add("Jurassic");
			l.add("Triassic");
			l.add("Permian");
			l.add("Carboniferous");
			l.add("Devonian");
			l.add("Silurian");
			l.add("Ordovician");
			l.add("Cambrian");
			
			l.add("Ediacaran");
			l.add("Cryogenian");
			l.add("Tonian");
			l.add("Stenian");
			l.add("Ectasian");
			l.add("Calymmian");
			l.add("Statherian");
			l.add("Orosirian");
			l.add("Rhyacian");
			l.add("Siderian");
			l.add("");
		} else if (typ==4) {
			l.add("Cenozoic");
			l.add("Mesozoic");
			l.add("Paleozoic");
			l.add("Neoproterozoic");
			l.add("Mesoproterozoic");
			l.add("Paleoproterozoic");
			l.add("Neoarchean");
			l.add("Mesoarchean");
			l.add("Paleoarchean");
			l.add("Eoarchean");
			l.add("");
		} else {
			l.add("Phanerozoic");
			l.add("Proterozoic");
			l.add("Archean");
			l.add("Hadean");
			l.add("Pre-Hadean");
			l.add("Pre-Universe");
			l.add("Future");
		}
		
		
		
		return l;
	}
}