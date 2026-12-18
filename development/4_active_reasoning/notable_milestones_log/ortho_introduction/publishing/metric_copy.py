"""TeX clipboard panel for the P1 metric. The displayed source comes from Markdown."""
import html
import re

def copy_panel(s):
    formulas=re.findall(r'\$\$\n(.*?)\n\$\$',s.split('## 4.')[0],flags=re.S)
    assert len(formulas)==5,len(formulas)
    intro=r"""% Projective Gravity P1.0: one chamber-wise lift, S,T>0, U nonzero.
% Requires amsmath and amssymb. Use positive ell, lambda=cosh^2(xi/2), ell^2=A ell_star^2.
\[
X=\sigma+iy,\quad Y=\alpha+i\eta,\quad
k=d\tau+h\,d\varphi,\quad\tilde k=d\tilde\tau+j\,d\tilde\varphi.
\]
"""
    middle=r"""
\[
D=\begin{cases}
 D_+(\sigma,\alpha), & U>0,\\
 D_+(\alpha,\sigma), & U<0,
\end{cases}
\qquad N=D+h,\quad V=D+j.
\]
% Analytic P1 example. For the second option below, H=1 near x=1.
\[
P(\chi)=\sin\chi\cos(2\chi).
\]
% Two-cap alternative:
% x=\sin\chi,\quad P(\chi)=x[(1-H(x))|\cos\chi|+H(x)\cos(2\chi)].
"""
    def tex(i):
        return '\\[\n'+formulas[i]+'\n\\]\n'
    equation=intro+tex(0)+tex(4)+middle+tex(1)+tex(2)+tex(3)

    signed=s.split('## 7.')[1].split('## 8.')[0]
    equation+=r"""% Fixed coordinates and profile settings. Exchange angles for U<0.
\[
C_P=\sin(2\alpha)P(\sigma)\quad(U>0),\qquad \lambda=\cosh^2(\xi/2),\qquad
|\pm x\rangle=(1,\pm1)^T/\sqrt2.
\]
"""
    for expr in re.findall(r'\$\$\n(.*?)\n\$\$',signed,flags=re.S):
        equation+='\\[\n'+expr+'\n\\]\n' 

    return '''<details class="latex" id="drawer"><summary>Show or copy the P1 metric in LaTeX</summary><button type="button" id="copy">Copy LaTeX</button><span id="notice" role="status"></span><pre id="tex" tabindex="0">'''+html.escape(equation)+'''</pre></details>
<script>
document.getElementById("copy").addEventListener("click", async function(){
 const target=document.getElementById("tex"), msg=document.getElementById("notice");
 try {await navigator.clipboard.writeText(target.textContent);msg.textContent="Copied the metric and both profile options."}
 catch(e){const r=document.createRange();r.selectNodeContents(target);const sel=window.getSelection();sel.removeAllRanges();sel.addRange(r);msg.textContent="Text selected. Use your device’s copy command."}
});
</script>'''
