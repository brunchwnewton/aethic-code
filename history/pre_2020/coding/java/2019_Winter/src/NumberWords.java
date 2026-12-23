import java.util.Scanner;
public class NumberWords {
	public static String Convert(int NUM) {
		String working="";
		String res=working;
		boolean neg=false;
		if (NUM<0) {
			neg=true;
			NUM=0-NUM;
		}
		String num=String.valueOf(NUM);
		int length=num.length();
		int on=length-1;
		int place=0;
		if (NUM==0) {
			res="zero, ";
		}else {
			while (!(on<0)) {
				working="";
				if ((on+1)<3) {
					place=(on+1);
				}else {
					if (num.charAt(on-2)=='0') {
						if (num.charAt(on-1)=='0') {
							if (num.charAt(on)=='0') {
								place=0;
							}else {
								place=1;
							}
						}else {
							place=2;
						}
					}else {
						place=3;
					}
				}
				if (!(place==0)) {
					if (place==3) {//The hundreds place
						//System.out.println(Character.getNumericValue(num.charAt(on-2)));
						working=""+working+number(Character.getNumericValue(num.charAt(on-2)))+" hundred ";
						place=place-1;
					}
					if (place==2) {//The tens place
						if (num.charAt(on-1)=='1') {
							working=""+working+number(Integer.parseInt((String.valueOf(num.charAt(on-1)))+(String.valueOf(num.charAt(on)))))+" ";
							place=place-2;
						}else {
							if (num.charAt(on-1)=='0') {
								place=place-1;
							}else {
								working=""+working+number(Integer.parseInt((String.valueOf(num.charAt(on-1)))+("0")));
								if (num.charAt(on)=='0') {
									working=working+" ";
									place=place-2;
								}else {
									working=working+"-";
									place=place-1;
								}
							}
						}
					}
					if (place==1) {
						if (!(num.charAt(on)=='0')) {
							working=""+working+number(Character.getNumericValue(num.charAt(on)))+" ";
						}
					}
				}
				//System.out.println(res);
				if (on>2) {
					if (!((num.charAt(on)=='0')&&((num.charAt(on-1)=='0')&&(num.charAt(on-2)=='0')))) {
						working=""+working+thou(((length-(1+on))/3))+", ";
					}
				}else {
					working=""+working+thou(((length-(1+on))/3))+", ";
				}
				
				
				res=""+working+res;
				on=on-3;//LAST LINE of the loop
			}
		}
		if (neg) {
			res="Negative "+res;
		}
		int ph1=0;
		String res2=String.valueOf(Character.toUpperCase(res.charAt(ph1)));
		ph1=ph1+1;
		while (ph1<((res.length())-3)) {
			res2=res2+String.valueOf((res.charAt(ph1)));
			ph1=ph1+1;
		}
		if ((res.charAt(ph1)!=' ')) {
			res2=res2+String.valueOf((res.charAt(ph1)));
		}
		return res2;
	}
	public static String thou(int numb) {
		//System.out.println(numb);
		if (numb==0) {
			return "";
		}else if(numb==1) {
			return "thousand";
		}else if(numb==2) {
			return "million";
		}else if(numb==3) {
			return "billion";
		}else if(numb==4) {
			return "trillion";
		}else if(numb==5) {
			return "quadrillion";
		}else if(numb==6) {
			return "quintillion";
		}else if(numb==7) {
			return "sextillion";
		}else if(numb==8) {
			return "septillion";
		}else if(numb==9) {
			return "octillion";
		}else if(numb==10) {
			return "nonillion";
		}else if(numb==11) {
			return "decillion";
		}else if(numb==12) {
			return "undecillion";
		}else {
			return "TOO BIG";
		}
	}
	public static String number(int numb) {
		if (numb==1) {
			return "one";
		}else if(numb==2) {
			return "two";
		}else if(numb==3) {
			return "three";
		}else if(numb==4) {
			return "four";
		}else if(numb==5) {
			return "five";
		}else if(numb==6) {
			return "six";
		}else if(numb==7) {
			return "seven";
		}else if(numb==8) {
			return "eight";
		}else if(numb==9) {
			return "nine";
		}else if(numb==10) {
			return "ten";
		}else if(numb==11) {
			return "eleven";
		}else if(numb==12) {
			return "twelve";
		}else if(numb==13) {
			return "thirteen";
		}else if(numb==14) {
			return "fourteen";
		}else if(numb==15) {
			return "fifteen";
		}else if(numb==16) {
			return "sixteen";
		}else if(numb==17) {
			return "seventeen";
		}else if(numb==18) {
			return "eighteen";
		}else if(numb==19) {
			return "nineteen";
		}else if(numb==20) {
			return "twenty";
		}else if(numb==30) {
			return "thirty";
		}else if(numb==40) {
			return "forty";
		}else if(numb==50) {
			return "fifty";
		}else if(numb==60) {
			return "sixty";
		}else if(numb==70) {
			return "seventy";
		}else if(numb==80) {
			return "eighty";
		}else if(numb==90) {
			return "ninety";
		}else {
			return "zero";
		}
	}
	public static void main(String args[]) {
		Scanner kybd = new Scanner(System.in);
		System.out.println("Enter a number, and I will tell you that number's name!");
		int number = kybd.nextInt();
		System.out.println(Convert(number));
	}
}