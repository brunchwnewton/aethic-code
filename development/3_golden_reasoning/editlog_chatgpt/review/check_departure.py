"""Checks for the three questions in The Route World and Golden Reasoning.
Python 3. No dependencies. The general proof remains in the manuscripts.

Each row of the order contains the refinements of one state, including
the state itself.  F and G use that same order for BOTH quantifiers.
Winning strategies use an action-dependent set of possible replies instead.
"""
from fractions import Fraction

def fixed_point(step,initial):
    x=initial
    while True:
        nxt=step(x)
        if nxt==x:
            return x
        x=nxt

def operators(cones,base):
    states=set(cones)
    def G(X):
        return base | {a for a in states if all(cones[b] & X for b in cones[a])}
    def F(Y):
        return {a for a in states-base if any(cones[b]<=Y for b in cones[a])}
    lost=fixed_point(G,set())
    open_route=fixed_point(F,states)
    assert lost==G(base)
    assert open_route==states-lost
    return lost, open_route

def secured(actions,base):
    # Full information, single-step replies, indefinite safety.
    states=set(actions)
    def controllable(X):
        return {a for a in states-base if any(replies<=X for replies in actions[a])}
    return fixed_point(controllable,states)

def check_small_orders():
    tests=orders=0
    for size in range(1,5):
        states=range(size)
        pairs=[(i,j) for i in states for j in states if i!=j]
        for mask in range(1<<len(pairs)):
            cone={i:{i} for i in states}
            for k,(i,j) in enumerate(pairs):
                if mask>>k & 1:
                    cone[i].add(j)
            if any(not cone[j]<=cone[i] for i in states for j in cone[i]):
                continue
            orders+=1
            for m in range(1<<size):
                base={i for i in states if m>>i & 1}
                operators(cone,base)
                tests+=1
    print("Reflexive transitive relations on 1 to 4 labelled states:",orders)
    print("Order and Base combinations checked:",tests)

def main():
    base={'b'}
    cone={'a':{'a','g','b'},'g':{'g'},'b':{'b'}}
    lost,opened=operators(cone,base)
    assert lost=={'b'} and opened=={'a','g'}
    fixed={'g':[{'g'}],'b':[{'b'}]}
    choice=dict(fixed,a=[{'g'},{'b'}])
    chance=dict(fixed,a=[{'g','b'}])
    assert secured(choice,base)=={'a','g'}
    assert secured(chance,base)=={'g'}
    print("Same order in both cases. Departed:",sorted(lost),"Route open:",sorted(opened))
    print("Secured with a choice:",sorted(secured(choice,base)))
    print("Secured with a single act and two replies:",sorted(secured(chance,base)))
    # The displayed 0.99 is a success probability for a specified law.
    # A policy can pick g with this probability, or nature can assign it.
    good=Fraction(99,100)
    print("Same terminal probabilities under the two specified laws:",good,1-good)
    repeat=dict(fixed,a=[{'a','g','b'}])
    assert secured(repeat,base)=={'g'}
    # An admissible self-loop leaves the order unchanged. It permits
    # infinite postponement; a law may assign this path zero probability.
    assert 'a' in repeat['a'][0] and 'a' in opened - secured(repeat,base)
    print("Repeat outcome leaves a live, unsecured state in the order.")
    # If probability of repeating at round j is j/(j+1), the chance
    # of still repeating after n rounds is 1/(n+1), tending to zero.
    # The history remains possible under the purely modal reading.
    # Under another law let probability of repeating be 1 - 1/(j+1)^2.
    # Its product to n is (n+2)/(2n+2), tending to one half.
    x=y=Fraction(1)
    for j in range(1,501):
        x*=Fraction(j,j+1)
        y*=1-Fraction(1,(j+1)**2)
        assert x==Fraction(1,j+1) and y==Fraction(j+2,2*j+2)
    print("Mass of indefinite postponement in the two examples: 0 and 1/2.")
    check_small_orders()

if __name__=="__main__":
    main()
