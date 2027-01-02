"""Run beside clean copy of r520_round1523.py to generate a stricter K block."""
from pathlib import Path
fn=Path('r520_round1523.py')
src=fn.read_text()
def fix(old,new):
    global src
    assert src.count(old)==1
    src=src.replace(old,new)
fix("np.exp(1j * 1.9 * l)", "np.exp(-1j * 1.9 * l)")
fix('be, ch, sne = theta_dir(la, lb); tot_ += math.atan2(-(math.cos(ch) - math.cos(be)), math.sin(be) + sne); L += -0.5 * (be ** 2 - ch ** 2) / (be + sne)', '''be, ch, sne = theta_dir(la, lb)
        step = theta(Zv(la), Zv(lb))
        predicted = math.atan2(-(math.cos(ch) - math.cos(be)), math.sin(be) + sne)
        if abs(np.exp(1j * step) - np.exp(1j * predicted)) > 1.e-9:
            raise AssertionError("pairing does not match the chosen axis")
        tot_ += step
        L += -0.5 * (be ** 2 - ch ** 2) / (be + sne)''')
fix("np.exp(1j * t_))","np.exp(-1j * t_))")
fix('Theta_12 + Theta_23 - Theta_13, up to a multiple of pi','Theta_12 + Theta_23 - Theta_13, signed modulo 2 pi')
fix("return abs((e_ + math.pi / 2) % math.pi - math.pi / 2)","return np.angle(np.exp(1j * e_))")
fix("wait < 1e-12 and off > 0.01","abs(wait) < 1e-12 and abs(off - 0.1270203481) < 1.e-9")
fix("# the form of April 22,",'''def stepamp(a,b):
    z,t=a; w,u=b
    h=pair(ev3(z,t),ev3(w,u))
    th=np.angle(-1j*h)
    A=(1-np.exp(-1j*(u-t))*np.vdot(w,z))**(-2)
    B=-np.exp(2j*(u-t+th))/abs(h)**2
    if abs(A/B-1)>1e-11: raise AssertionError("amplitude phase")
    return A
def ratio(z):
    a,b,c=(z1,0),(z,0.5),(z1,1.3)
    r=stepamp(a,b)*stepamp(b,c)/stepamp(a,c)
    return r/abs(r)
check("K5 splitting a wait with fixed endpoints flips the step-product phase",abs(ratio(z1)+1)<1e-12)
# the form of April 22,''')
Path("r520_round1523_strict.py").write_text(src)

