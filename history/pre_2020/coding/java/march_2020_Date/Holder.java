public class Holder {
	private boolean[] holder;
	public Holder() {
		holder=new boolean[1];
	}
	public Holder(int size) {
		if (size==0) {
			holder=new boolean[size];
		}else {
			holder=new boolean[size-1];
		}
	}
	public Holder(int size, int num) {
		if (size==0) {
			holder=new boolean[size];
		}else {
			holder=new boolean[size-1];
		}
		set(num);
	}
	public void set(int num) {
		holder=new boolean[holder.length];
		for (int i=0; i<num&&i<holder.length; i++) {
			holder[i]=true;
		}
	}
	public int get() {
		int count=0;
		for (int i=0; i<holder.length; i++) {
			if (holder[i]) {
				count++;
			}
		}
		return count;
	}
	public int getMax() {
		return holder.length;
	}
}
