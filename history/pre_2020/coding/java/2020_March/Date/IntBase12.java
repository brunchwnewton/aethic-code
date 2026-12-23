public class IntBase12 {
	int base10=0;
	
	
	public IntBase12() {}
	public IntBase12(int newBase10) {
		setBase10(newBase10);
	}
	
	
	public void setBase10(int newBase10) {
		base10=newBase10;
	}
	
	
	@Override
	public String toString() {
		String res="";
		if (base10==0) {
			res="0";
		}
		int base=12;
		int nex=base10;
		char reme='0';
		while (nex>0) {
			if ((nex%base)>9) {
				reme=("abcdefghijklmnopqrstuvwxyz").charAt((nex%base)-10);
			}else {
				reme=(String.valueOf(nex%base)).charAt(0);
			}
			res=reme + res;
			nex=nex/base;
		}
		return res;
	}
	public String getOlymian() {
		String b12=toString();
		String res="";
		boolean isPast0=false;
		for (int i=0; i<b12.length(); i++) {
			char on = b12.charAt(i);
			isPast0=i>0;
			String suf="";
			if (on=='0') {
				suf="st";
			} else if (on=='1') {
				suf="kr";
			} else if (on=='2') {
				suf="kl";
			} else if (on=='3') {
				suf="fl";
			} else if (on=='4') {
				suf="dr";
			} else if (on=='5') {
				suf="ml";
			} else if (on=='6') {
				suf="pl";
			} else if (on=='7') {
				suf="tl";
			} else if (on=='8') {
				suf="fr";
			} else if (on=='9') {
				suf="tr";
			} else if (on=='a') {
				suf="mr";
			} else if (on=='b') {
				suf="nr";
			}
			res=res+suf+"ô";
		}
		if (isPast0) {
			res=res.substring(0,res.length()-1);
		}
		res=((res.toUpperCase()).charAt(0))+(res.substring(1));
		return res;
	}
}
