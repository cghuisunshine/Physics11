@title: Why the relativity equations work
@subtitle: Optional proofs of the equations in Special Relativity Notes, with explicit assumptions, geometry, algebra, and a separate advanced route to momentum and energy.

## 1 Read this first: assumptions and prerequisites
This is **optional further reading**, separate from the course notes and the eight-unit Physics 11 learning path. You can complete that path without this page. Sections 2–9 use signed velocity, algebra, the Pythagorean theorem, and the idea of synchronized clocks. **Sections 10–11 are advanced**: they additionally use differentiation and Lagrangian mechanics. These methods are not Physics 11 requirements.

The explanations and diagrams are AI-authored, not publisher-verified solutions. These are derivations within stated physical models. Mathematical consistency does not replace experimental tests of those models.

### What is assumed and what is proved?
We assume flat spacetime, inertial frames, identical physical laws in those frames, the same vacuum light speed c, and homogeneous space and time. Reciprocity means neither inertial frame is privileged. We use the same units in both frames. These assumptions lead to the Lorentz transformation; momentum and energy additionally need a model of dynamics, stated in Section 10.

Einstein’s two postulates are physical starting assumptions, **not equations proved from the other equations**. The exact numerical value c = 299 792 458 m/s is fixed by the SI definition of the metre. The quantity β = v/c is a definition. Likewise, proper time is what one clock measures along its path, and proper length is a rest-frame length.

### Frames, symbols, and units
Frame S′ moves at constant signed velocity +v along the x-axis of S; origins coincide at t = t′ = 0. A prime means measured in S′. An event has coordinates (x, t) or (x′, t′). Differences are event 2 minus event 1. Positions and lengths are in metres, times in seconds, v and c in m/s, invariant mass m in kg, momentum p in kg·m/s, and energy in joules. β and γ have no units. For the one-dimensional massive-particle formulas, |v| < c. When solving for a speed rather than a signed velocity, take v ≥ 0.

Each proof has a link back to the relevant notes section. [Return to Special Relativity Notes](relativity-notes.html).

## 2 Ordinary relative velocity and reversing a frame
At ordinary speeds, the Galilean model uses a shared elapsed time Δt for all frames. Positions measured along the same direction satisfy a geometric identity: A’s position from C equals A’s position from B plus B’s position from C.
```
x(A/C) = x(A/B) + x(B/C)
Δx(A/C) = Δx(A/B) + Δx(B/C)

Divide by the same nonzero Δt:
v(A/C) = v(A/B) + v(B/C)
```
The separation from B to A is the negative of the separation from A to B. Taking differences and dividing by the same Δt proves the reversal rule.
```
x(A/B) = −x(B/A)
v(A/B) = −v(B/A)
```
The position identity is geometric; the shared time is the classical assumption. Relativistic observers do not generally share that time. Section 9 shows precisely why the classical addition rule is only an approximation near light speed.

[Return to notes · Reference frames](relativity-notes.html#topic-1).

## 3 Light-clock proof of γ and time dilation
Use two mirrors separated by a perpendicular distance h. Assume this transverse separation is the same in the two inertial frames, as in the standard Lorentz model. The clock moves horizontally at constant v in S. One tick begins and ends at the bottom mirror, so its rest-frame duration Δτ is proper time. Each half-tick in that frame covers distance h at speed c.
```
cΔτ = 2h
h = cΔτ/2
```
RELATIVITY_FIGURE_PROOF_LIGHT_CLOCK

In S, the upper mirror moves sideways while light travels upward. A half-tick takes Δt/2. Its horizontal displacement is vΔt/2 and its light-path length is cΔt/2. The return leg takes the same time by the symmetry of the steadily moving clock. Apply the Pythagorean theorem to one leg.
```
(cΔt/2)² = h² + (vΔt/2)²
c²Δt² = 4h² + v²Δt²
(c² − v²)Δt² = 4h²

Substitute 4h² = c²Δτ²:
(1 − v²/c²)Δt² = Δτ²
```
Take the positive square root because both durations are positive. This gives time dilation and identifies the factor γ.
```
γ = 1/√(1 − v²/c²) = 1/√(1 − β²)
Δt = γΔτ
Δτ = Δt/γ
```
The relativity principle requires ideal clocks comoving with the light clock to agree with it; otherwise the difference could identify a preferred inertial frame. This extends the light-clock result to other ideal clocks. At v = 0, γ = 1. For nonzero sublight speed, γ > 1. The derivation compares elapsed times assigned to the **same two events**, not uncorrected visual arrival times.

[Return to notes · Light clock](relativity-notes.html#topic-4) · [Time dilation](relativity-notes.html#topic-5).

## 4 Derive the Lorentz coordinate transformation
Another version of the proof: [Lorentz transformation, step by step](lorentz-transform-proof.html), using light rays in both directions and additional diagrams.

Homogeneous space and time imply a linear transformation between inertial coordinates. Because the moving origin obeys x = vt, the spatial equation has the form x′ = a(x − vt), with a depending on v. Reciprocity and the symmetry of reversing the motion give the inverse spatial equation x = a(x′ + vt′), with the same factor a.

Consider a light pulse travelling along +x from the shared origin. The light-speed postulate gives x = ct and x′ = ct′. Substituting these into the forward and inverse spatial equations determines a without assuming the answer.
```
ct′ = a(c − v)t
ct  = a(c + v)t′

Multiply and cancel c²tt′ for a later pulse event:
1 = a²(1 − v²/c²)
a = 1/√(1 − v²/c²) = γ
```
The positive root preserves orientation and tends to 1 at zero relative speed. Now solve the inverse spatial equation for t′ and substitute x′ = γ(x − vt).
```
x/γ = x′ + vt′
vt′ = x/γ − γ(x − vt)
     = (1/γ − γ)x + γvt

Since 1/γ − γ = −γv²/c²:
vt′ = γv(t − vx/c²)
t′ = γ(t − vx/c²)
```
The algebra above divides by v when v ≠ 0. At v = 0 the continuous limit is simply x′ = x and t′ = t.

For a transverse coordinate, spatial symmetry permits only a scale change y′ = b(v)y. Reversing the x direction cannot change that transverse scale, so b(v) = b(−v). Applying the transformation and then its inverse must restore y, giving b(v)b(−v) = 1. The positive, orientation-preserving solution is b = 1. The same argument applies to z. This justifies the unchanged transverse mirror spacing used in Section 3.

The forward and inverse transformations are therefore:
```
x′ = γ(x − vt)              t′ = γ(t − vx/c²)
x  = γ(x′ + vt′)            t  = γ(t′ + vx′/c²)
```
Subtracting the equation for event 1 from the equation for event 2 gives the same equations for Δx, Δt, Δx′, and Δt′. The inverse has +v because it describes the same pair of frames in the reverse direction.

[Return to notes · Events and clocks](relativity-notes.html#topic-3).

## 5 Simultaneity and the proper-time condition
Apply the time transformation from Section 4 to two events.
```
Δt′ = γ(Δt − vΔx/c²)
```
If S assigns simultaneous events, Δt = 0. Their time separation in S′ is then:
```
Δt′ = −γvΔx/c²
```
For B minus A in the train question, v > 0 and Δx > 0, so Δt′ < 0: B’s emission is assigned the earlier time in S′. If Δx = 0 as well as Δt = 0, the two events coincide and every frame agrees.

For two ticks of one clock fixed in S′, **Δx′ = 0**. Its clock reading is Δt′ = Δτ. Use the inverse time transformation:
```
Δt = γ(Δt′ + vΔx′/c²)
   = γ(Δτ + 0)
   = γΔτ
```
This is a second proof of time dilation and states its condition explicitly. If two events occur at different locations in the supposed clock’s rest frame, you cannot simply treat their coordinate interval as that clock’s proper time.

[Return to notes · Simultaneity](relativity-notes.html#topic-3) · [Proper time](relativity-notes.html#topic-5).

## 6 Length contraction and its rearrangements
Let a rod rest in S′, with endpoint coordinates x′A and x′B. Its proper length is L₀ = x′B − x′A. To measure its moving length in S, record both endpoint positions **at the same S time**, so Δt = 0 and L = xB − xA. These are events at different endpoints, not two events on one clock.

RELATIVITY_FIGURE_PROOF_LENGTH

Use the spatial Lorentz transformation for the two endpoint measurements.
```
Δx′ = γ(Δx − vΔt)
L₀ = γ(L − v × 0) = γL

L = L₀/γ = L₀√(1 − β²)
L₀ = γL
```
The simultaneous measurements in S need not be simultaneous in S′, but the rod is stationary there, so each endpoint’s fixed coordinate is well defined. Transverse coordinates do not change under this boost, explaining why only the component along motion contracts.

To infer speed from a length ratio, assume 0 < L/L₀ ≤ 1 and square the positive ratio.
```
(L/L₀)² = 1 − β²
β² = 1 − (L/L₀)²
Speed fraction |v|/c = √(1 − (L/L₀)²)
```
Lengths alone do not determine which direction the rod is travelling. The notes use β ≥ 0 for this speed calculation. At rest, L = L₀; for nonzero sublight speed, L < L₀. This concerns simultaneous positions, not the appearance in a photograph.

[Return to notes · Length contraction](relativity-notes.html#topic-7) · [Mixed measurements](relativity-notes.html#topic-12).

## 7 Muon mean lifetime and travel distance
Let τ₀ be the proper **mean** lifetime of a population of muons moving with a common speed v in Earth’s frame. Time dilation multiplies each individual proper lifetime by the same γ. Therefore averaging the lifetimes multiplies their mean by that same factor.
```
Earth mean lifetime T = γτ₀
Earth mean distance d = vT = vγτ₀
```
The distance relation uses constant speed and distance = speed × elapsed time. It is a mean distance, not a fixed distance at which every muon must decay.

Let H be the Earth-frame separation between two Earth-fixed altitude levels. Its contracted length in the muon frame is H′ = H/γ. When the muon passes the upper level, use simultaneous muon-frame endpoint positions to assign the gap to the lower level. Earth’s ground moves toward the stationary muon with speed magnitude v.
```
Earth travel time between levels: t = H/v
Muon proper travel time: τ = t/γ = H/(γv)
Muon-frame ground approach time: H′/v = (H/γ)/v = H/(γv)
```
Both frames give the same muon-clock duration for reaching the ground. No survival fraction or exponential decay law is needed for the mean-lifetime example in the notes.

[Return to notes · Muons](relativity-notes.html#topic-6).

## 8 Round-trip ageing: add proper times by leg
For cruise leg i, let Δti be its Earth-frame duration and vi its speed. The traveller’s proper time on that inertial leg is Δτi = Δti/γi. Clock readings add along consecutive parts of the trip.
```
Traveller total proper time = Σi Δτi
                           = Σi Δti/γi
```
The symbol Σ means add the contributions of the individual legs. If both speed magnitudes are the same, their γ values are equal even though their velocity directions differ.
```
Traveller cruise time = (Δt_out + Δt_back)/γ
                     = Earth cruise time/γ
```
This proves the shortcut used for the notes’ brief-turnaround model. A finite turnaround contributes its own proper time and cannot automatically be ignored. Earth and the traveller follow different paths and can compare accumulated clock readings directly at reunion. The traveller switches cruising frames, so one traveller inertial frame does not cover the whole trip.

[Return to notes · Round trips](relativity-notes.html#topic-8).

## 9 Relativistic addition of signed velocities
An object moves at constant velocity u′ = Δx′/Δt′ along x′. Use the **inverse** Lorentz transformation because the notes give the object’s ship-frame motion and ask for its Earth-frame motion. Divide its displacement by its elapsed time in S.

RELATIVITY_FIGURE_PROOF_VELOCITY

```
u = Δx/Δt
  = γ(Δx′ + vΔt′) / [γ(Δt′ + vΔx′/c²)]

Divide numerator and denominator by γΔt′:
u = (u′ + v)/(1 + u′v/c²)
```
The denominator changes because the time interval changes between frames. A backward launch has negative u′. If |u′v|/c² is very small, the denominator is close to 1, giving u ≈ u′ + v as the ordinary-speed limit.

For a forward light pulse, substitute u′ = c.
```
u = (c + v)/(1 + v/c) = c
```
For u′ = −c, the same algebra gives u = −c. For two sublight inputs, a direct expansion gives an additional check:
```
1 − u²/c² = [(1 − u′²/c²)(1 − v²/c²)] / (1 + u′v/c²)² > 0
```
Each numerator factor is positive and the denominator is nonzero, so |u| < c. Adding two sublight collinear velocities cannot produce a light-speed or faster massive object.

[Return to notes · Velocity addition](relativity-notes.html#topic-9) · [Headlight](relativity-notes.html#topic-2).

## 10 Advanced proof of relativistic momentum
**Additional prerequisites: differentiation, the action principle, and Lagrangian mechanics.** Momentum and energy are dynamical quantities. Einstein’s two postulates alone do not supply a law of momentum conservation or a definition of mass. This proof additionally uses the standard free, structureless, massive-particle action model and matches it to Newtonian mechanics at low speed.

In this model the action is proportional to proper elapsed time: I = −a ∫dτ, where a is a positive constant with energy units. The integral means adding infinitesimal proper-time contributions along the path. This form is Lorentz invariant because proper time is the same clock reading in every frame. The action principle and this choice of free-particle model are assumptions of the derivation.

### Determine the constant from the ordinary-speed limit
Write I = ∫ℒ dt, where ℒ is the Lagrangian; the script ℒ is unrelated to the length L. Since dτ/dt = √(1 − v²/c²),
```
ℒ(v) = −a√(1 − v²/c²)

ℒ(v) − ℒ(0) = a[1 − √(1 − v²/c²)]
              = a(v²/c²) / [1 + √(1 − v²/c²)]
```
At small v/c, this tends to av²/(2c²). To recover the free Newtonian Lagrangian’s velocity-dependent term ½mv², we must choose a = mc². Thus the invariant mass m is fixed by ordinary inertial measurements, rather than assumed to increase with speed.
```
ℒ(v) = −mc²√(1 − v²/c²)
```
### Differentiate to obtain momentum
The canonical momentum in one-dimensional Lagrangian mechanics is p = ∂ℒ/∂v. For a free particle, the Euler–Lagrange equation is dp/dt = ∂ℒ/∂x = 0, so this momentum is conserved. Differentiating with the chain rule gives:
```
p = −mc² × ½(1 − v²/c²)^(−1/2) × (−2v/c²)
  = mv/√(1 − v²/c²)
  = γmv
```
This establishes the formula within the stated dynamics model. The vector version has the same factor γ multiplying each velocity component. Dividing by mc proves the dimensionless version used in the notes.
```
p/(mc) = γmv/(mc) = γ(v/c) = γβ
```
At low speed γ tends to 1, so p tends to mv. This proof applies to m > 0 and sublight speed; substituting m = 0 and v = c into γmv is not a valid derivation for photons.

[Return to notes · Momentum](relativity-notes.html#topic-10).

## 11 Advanced proof of total, rest, and kinetic energy
Continue with the same free-particle action model from Section 10. In Lagrangian mechanics the energy is E = vp − ℒ. The reason this is an energy conservation quantity is the Euler–Lagrange equation: along the motion,
```
d(vp − ℒ)/dt = v(dp/dt − ∂ℒ/∂x) − ∂ℒ/∂t
             = −∂ℒ/∂t
```
When the Lagrangian has no explicit time dependence, the last expression is zero. This is the standard time-translation conservation rule used here; it is not an additional consequence of light-clock geometry alone.

### Calculate the total energy
Substitute ℒ = −mc²/γ and p = γmv. Use 1/γ² = 1 − v²/c² to simplify.
```
E = γmv² + mc²/γ
  = γm[v² + c²/γ²]
  = γm[v² + c²(1 − v²/c²)]
  = γmc²
```
At rest v = 0 and γ = 1. Rest energy E₀ is the total energy in that rest frame, so the result is E₀ = mc². Define kinetic energy as the excess above this rest value.
```
E₀ = mc²
K = E − E₀ = (γ − 1)mc²
```
These are results of the same dynamics model, not a proof that starts by assuming E₀ = mc². Their shared normalization is the Newtonian low-speed mass matching in Section 10. A free isolated system’s invariant mass similarly corresponds to its total energy in its centre-of-momentum rest frame; internal motion and stored energy contribute to that system mass.

### Check the ordinary kinetic-energy limit
Let s = √(1 − v²/c²) = 1/γ and rationalize γ − 1. Then:
```
K = mc²(1/s − 1)
  = mc²(1 − s)/s
  = mc²(1 − s²)/[s(1 + s)]
  = mv²/[s(1 + s)]
```
As v/c tends to zero, s tends to 1, so K tends to ½mv². Also, for m > 0, E = γmc² grows without bound as |v| approaches c from below. This proves the finite-energy speed-limit statement in the notes under this model.

### Explain ΔE = Δmc² and its sign
Compare a system’s rest energies before and after a change. Use the same system boundary and include internal energy consistently.
```
ΔE_rest = E_rest,final − E_rest,initial
        = (M_final − M_initial)c²
        = ΔM c²
```
If the remaining system loses rest mass, ΔM < 0 and its rest energy decreases. The positive released energy equivalent is (M_initial − M_final)c². When products recoil or move, conservation includes their kinetic energy and any radiation. A system’s invariant mass is not generally just the sum of its constituents’ individual rest masses. The notes’ 1.00 mg example assumes complete conversion into usable energy; the formula does not establish that such conversion is feasible for an arbitrary sample.

[Return to notes · Energy](relativity-notes.html#topic-11) · [Speed limit](relativity-notes.html#topic-10).

## 12 Force, unit conversions, and a coverage guide
The average net force formula in a chosen inertial frame uses the momentum-change definition of force. Integrating F = dp/dt over an interval and dividing by its duration gives the average; for constant force it is also the instantaneous value.
```
F_average = Δp/Δt
Unit: (kg·m/s)/s = kg·m/s² = N
```
The energy conversion is a unit identity. One watt is one joule per second, kilo means 1000, and one hour is 3600 seconds.
```
1 kWh = (1000 J/s)(3600 s) = 3.6 × 10⁶ J
1 mg = 10⁻³ g = 10⁻⁶ kg
```
Dimensions provide checks: vΔx/c² is a time, γmv has momentum units, and mc² has energy units. No value of γ, β, or a length/time ratio carries units.

### Where each notes equation is justified
- **Relative-velocity addition and reversal:** Section 2, within the ordinary-speed model.
- **c and β:** Section 1 identifies the light-speed postulate, the SI value, and the definition.
- **γ, mirror spacing, the light-clock triangle, and time dilation:** Section 3; a second time proof is in Section 5.
- **Δt′ = γ(Δt − vΔx/c²) and simultaneity:** Sections 4–5.
- **Muon mean lifetime, mean distance, and contracted altitude:** Section 7, using Sections 3 and 6.
- **Length contraction, proper length, and speed from a length ratio:** Section 6.
- **Traveller time summed over cruise legs:** Section 8.
- **Relativistic velocity addition and the unchanged light speed:** Section 9.
- **p = γmv and p/(mc) = γβ:** advanced Section 10.
- **E₀, E, K, mass–energy changes, and the massive-particle speed limit:** advanced Section 11.
- **Average force and unit conversions:** this section identifies their definitions and derivations.

### Primary references
The derivations above are independently written. These references document the underlying theories and the advanced mechanics method; following them is optional and requires internet access.
- [Einstein, On the Electrodynamics of Moving Bodies (1905), English translation](https://www.fourmilab.ch/etexts/einstein/specrel/www/): original treatment of inertial coordinates, clocks, and relativistic kinematics.
- [University of Virginia, Dynamics of a Relativistic Particle](https://galileoandeinstein.phys.virginia.edu/Elec_Mag/2022_Lectures/EM_72_Particle_in_Field.html): advanced action and Lagrangian route to momentum and energy.
- [NIST, speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Value/c.html): the exact SI value of c.

[Return to Special Relativity Notes](relativity-notes.html).
