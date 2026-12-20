# Active space, R1409: what in the galaxy material is good enough for the paper

One part is exact, and it is now in the paper as Proposition 57. The Hubble law, the Tully–Fisher powers and the angular-size mechanisms are not results of the model. They are trial readings layered on top, so they stay in your notes, and the paper points to them in one open question. The paper is now 59 pages. Everything is tagged, and the 10 new checks all pass.

## What went in

**Proposition 57, "What a move of the reference stretches."** It covers what happens to the sphere of lifts when the reference moves by a distance ρ along a direction u:

- **(a)** The phase connection is multiplied by |τ|^-2, where τ = ⟨T',Z⟩.
- **(b)** The planes along which the ray changes are the same for every reference. A move stretches them by |τ|^-1 and the total volume by |τ|^-4, which is exactly the likelihood density of Proposition 49. So that density gets two powers from the ray and two from the phase.
- **(c)** Rays do not survive a move, except the ray on the axis. This is the ray-level version of Corollary 56, which says the same for events.
- **(d)** At the two lifts of the event on the axis, the ray stretches by e^ρ and the phase by e^(2ρ) at one lift, and by e^-ρ and e^(-2ρ) at the other. These are ChatGPT's factors, and their Jacobians e^(±4ρ) are the likelihood densities.
- **(e)** On the two-sphere of lifts with a real overlap with u, the move is exactly a Lorentz boost seen on its celestial sphere:
  - the angles follow the aberration law tan(θ'/2) = e^ρ tan(θ/2), which is ChatGPT's meridian formula from the second message;
  - the stretch is the same in every direction, the factor |τ|^-1;
  - |τ| = cosh ρ − sinh ρ cos θ is the boost's Doppler factor.

  Behind this, the two references pick out a real four-dimensional Minkowski space inside C^3, and the move is a boost of that space.

**What in Proposition 57 is new.** ChatGPT's messages and the notes gave the fixed-point factors, the contact factor, the Jacobian and the meridian formula, all in one frame. The frame-free version is new, and so are part (c), the Minkowski space with its Doppler factor, and the proofs. All parts are proved analytically.

**Other changes:**
- An item in the results map.
- Open question 21, which points to the trial in your notes.
- The bibliography now cites notes v0.11.
- The statement that the profile in Section 12 was matched to 3μ is now cited to your notes (section 32.1), not only to ChatGPT's review.
- The declarations are updated.

## What didn't go in, and why

- **The Hubble law.** The linear law comes for free: any two quantities that both start out linear in ρ are proportional at small ρ. Your notes say this too. The real test is at second order, and there the answer depends on a free power w and a free rule for distance.
  - With w = 1 the curve is the empty-universe (Milne) one.
  - With w = 2 it is off by more than a magnitude at redshift 2, by the notes' own table.
  - Nothing in the model says a frequency should read |⟨T,k⟩|^w at all.
- **The catch, which matters most.** Part (e) shows that the exact structure behaves like aberration in special relativity. Where the time component goes down (a redshift, under the trial), the lifts spread apart. Where it goes up (a blueshift), they draw together. Distant galaxies are redshifted and small, so the simplest reading pairs them the wrong way round. ChatGPT's second message noticed this too. Fixing it needs a reception rule that reverses one of the two, and the open question now says so.
- **Tully–Fisher.** The fourth power comes from three prescriptions chosen together:
  - an average of two Doppler readings for the speed;
  - the conformal part of a projection for the size (the identity behind it is exact: cos²d);
  - area for the mass.

  The model selects none of them. The notes' own SPARC check also shows that one fixed disk can't account for the data.
- **Small angular sizes** (the second message). The scale L sinh ρ and the susceptibility mechanism both need a physical ruler and a rule for how an image is received. Neither comes from the model.
- **The rest of Part H** (alternate galaxies, the normal, cluster morphology, the synthetic sky). It is a research program of its own, and the notes label it as one.

If you want to push the galaxy branch, the place is a separate paper on Part H. It should start from Proposition 57(e): the boost structure there is real mathematics, and the readings on top of it are the hypothesis to test.

## One thing to think about

Proposition 65 says that one reference can't pick out a Lorentzian four-plane for the pairing B. Part (e) shows that two references pick out a Minkowski space for the Hermitian form. These live in different spaces, so there is no contradiction. Still, it is the first place in the model where a pair of references produces Lorentzian structure on its own.

## Checks

check_r1409.py runs 10 checks in seconds, all passing:
- the frame;
- the contact factor;
- the planes, the volume and the likelihood density;
- the fixed lifts;
- which phase circles survive;
- the eigenlines and densities on the axis;
- a general axis;
- the Minkowski space;
- aberration, the Doppler factor and conformality on 300 random points;
- that the sphere doesn't depend on representatives.

The one failure on the way was a bug in my test code (an unpacking error), and it was fixed. I didn't run the verification scripts that came with v0.11, because my own checks cover everything that entered the paper.

Files: active_space.tex (tagged), active_space.pdf, active_space_clean.tex, R1409 check scripts.zip.
