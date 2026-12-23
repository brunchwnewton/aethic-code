import java.util.ArrayList;
import java.util.List;
public class PopulationWOTGATTgenotype {
	public static void main(String args[]) {
		System.out.println((GetPop((1000)/20 + 1)*100)+"%");
	}
	public static double GetPop(int tim) {
		int startReps=20000;
		boolean isMaxPop=false;
		int MaxPop=100000;
		
		
		
		
		int TotalTitans=0;
		int TotalGods=0;
		double GodPre=0;
		List IndAl1M=new ArrayList();//This is short for, "Individual Allele 1 Male"
		List IndAl2M=new ArrayList();//This is short for, "Individual Allele 2 Male"
		List IndAl1F=new ArrayList();//This is short for, "Individual Allele 1 Female"
		List IndAl2F=new ArrayList();//This is short for, "Individual Allele 2 Female"
		for (int i=0;i<startReps;i++) {
			IndAl1M.add(true);//true meaning dominant allele
			IndAl2M.add(true);//true meaning dominant allele
			IndAl1F.add(true);//true meaning dominant allele
			IndAl2F.add(true);//true meaning dominant allele
		}
		List IndAM=new ArrayList();//This is short for, "Individual Age Male"
		List IndAF=new ArrayList();//This is short for, "Individual Age Female"
		for (int i=0;i<startReps;i++) {
			IndAM.add(0);//number of generations in age
			IndAF.add(0);//number of generations in age
		}
		
		
		int ph1=0;
		boolean al1M=true;
		boolean al2M=true;
		boolean al1F=true;
		boolean al2F=true;
		int place=0;
		List GodsAge=new ArrayList();
		for (int g=1;g<tim;g++) {
			
			
			
			
			double denMut=28;
			IndAl1M=Mutate(IndAl1M,denMut);
			IndAl2M=Mutate(IndAl2M,denMut);
			IndAl1F=Mutate(IndAl1F,denMut);
			IndAl2F=Mutate(IndAl2F,denMut);
			
			
			
			
			
			for (int i=0;(i<IndAM.size())&&(g!=1);i++) {
				ph1=1+((int) IndAM.get(i));
				IndAM.remove(i);
				IndAM.add(i,ph1);
				
				if (((ph1==0)&&(Math.random()*3>1))||((ph1==1)&&(Math.random()*4<1))||((ph1==2)&&(Math.random()*6>1))||((ph1==3)&&(Math.random()*9>1))||((ph1==4)&&(Math.random()*18>1))||(ph1>4)) {
					IndAM.remove(i);
					IndAl1M.remove(i);
					IndAl2M.remove(i);
					i--;
				}
			}
			
			
			
			for (int i=0;(i<IndAF.size())&&(g!=1);i++) {
				ph1=1+((int) IndAF.get(i));
				IndAF.remove(i);
				IndAF.add(i,ph1);

				if (((ph1==0)&&(Math.random()*3>1))||((ph1==1)&&(Math.random()*4<1))||((ph1==2)&&(Math.random()*6>1))||((ph1==3)&&(Math.random()*9>1))||((ph1==4)&&(Math.random()*18>1))||(ph1>4)) {
					IndAF.remove(i);
					IndAl1F.remove(i);
					IndAl2F.remove(i);
					i--;
				}
			}
			
			
			
			for (int i=0;i<GodsAge.size();i++) {
				ph1=1+((int) GodsAge.get(i));
				GodsAge.remove(i);
				GodsAge.add(i,ph1);

				if (((ph1==0)&&(Math.random()*14>1))||((ph1==1)&&(Math.random()*2<1))||((ph1==2)&&(Math.random()*12>1))||((ph1==3)&&(Math.random()*21>1))||((ph1==4)&&(Math.random()*42>1))||(ph1>4)) {
					GodsAge.remove(i);
					i--;
				}
			}
			
			
			int ph2=IndAl1F.size();
			for (int i=0; i<ph2;i++) {
				place=(int) (Math.random()*(IndAl1M.size()-1));
				al1M=(boolean) IndAl1M.get(i);
				al2M=(boolean) IndAl2M.get(i);
				al1F=(boolean) IndAl1M.get(place);
				al2F=(boolean) IndAl2M.get(place);
				
				
				
				ph1=(int) (Math.random()*6);
				if (ph1>6) {
					ph1=6;
				}
				
				
				
				
				
				for (int j=0;(j<ph1)&&(!(g==1));j++) {
					if (Math.random()*2<1) {
						if (Math.random()*2<1) {
							IndAl1M.add(al1M);
						}else {
							IndAl1M.add(al2M);
						}
						if (Math.random()*2<1) {
							IndAl2M.add(al1F);
						}else {
							IndAl2M.add(al2F);
						}
						IndAM.add(0);
					}else {
						if (Math.random()*2<1) {
							IndAl1F.add(al1M);
						}else {
							IndAl1F.add(al2M);
						}
						if (Math.random()*2<1) {
							IndAl2F.add(al1F);
						}else {
							IndAl2F.add(al2F);
						}
						IndAF.add(0);
					}
				}
			}
			
			
			
			for (int i=1;i<IndAM.size();i++) {
				if ((!((boolean) IndAl1M.get(i)))&&(!((boolean) IndAl2M.get(i)))) {
					GodsAge.add((int) IndAM.get(i));
					IndAl1M.remove(i);
					IndAl2M.remove(i);
					IndAM.remove(i);
					i--;
				}
			}
			for (int i=1;i<IndAF.size();i++) {
				if ((!((boolean) IndAl1F.get(i)))&&(!((boolean) IndAl2F.get(i)))) {
					GodsAge.add((int) IndAF.get(i));
					IndAl1F.remove(i);
					IndAl2F.remove(i);
					IndAF.remove(i);
					i--;
				}
			}
			
			
			
			
			
			
			if (isMaxPop&(g%2==0)) {
				while ((IndAM.size()+IndAF.size())>MaxPop) {
					
					int i=(int) (Math.random()*(IndAM.size()-1));
					IndAl1M.remove(i);
					IndAl2M.remove(i);
					IndAM.remove(i);
					i=(int) (Math.random()*(IndAF.size()-1));
					IndAl1F.remove(i);
					IndAl2F.remove(i);
					IndAF.remove(i);
				}
			}
			
			
			
			
			int tHE = findHeteroz(combList(IndAl1M,IndAl1F),combList(IndAl2M,IndAl2F));
			
			
			
			TotalTitans=IndAl1M.size()+IndAl1F.size();
			TotalGods=GodsAge.size();
			GodPre=(TotalGods*1.0)/(TotalTitans+TotalGods);
			System.out.println("AFTER "+(20*g)+" years\tHeterozygous = "+tHE+"\tHomozygous Dominant = "+(TotalTitans-tHE)+"\tTotal Titans = "+TotalTitans+"\tHeterozygous Percentage = "+(100.0*tHE/TotalTitans)+"%");
		}
		
		
		
		
		return GodPre;
		
		
		
	}
	public static List combList(List l1, List l2) {
		List res = l1;
		for (int i=0; i<l2.size(); i++) {
			res.add(l2.get(i));
		}
		return res;
	}
	public static int findHeteroz(List al1, List al2) {
		int count=0;
		//System.out.println(al1.size());
		for (int i=0; i<al1.size(); i++) {
			if (!(((boolean) al1.get(i))&&((boolean) al2.get(i)))) {
				count++;
			}
		}
		return count;
	}
	public static List Mutate(List l, double denMut) {
		for (int i=0;i<(l.size());i++) {
			if (((boolean) l.get(i))&&((Math.random()*denMut)<1)) {
				l.remove(i);
				l.add(i,false);
			}
		}
		return l;
	}
}
