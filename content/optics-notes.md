@chapter: Physics 11 · Chapter 7
@title: Light and Geometric Optics
@subtitle: The electromagnetic spectrum, reflection, curved mirrors, refraction, lenses, and optical instruments.

# Light and Geometric Optics

## 1 Light and the electromagnetic spectrum
### The electromagnetic spectrum
Visible light occupies a small part of the electromagnetic spectrum. From long to short wavelengths, the main bands are **radio, microwave, infrared, visible, ultraviolet, X-ray, and gamma ray**. In the textbook the visible range is about 380–760 nm, from violet to red. The boundaries are approximate.

All electromagnetic waves travel at the same speed c in vacuum. Higher frequency means shorter vacuum wavelength and higher energy per photon. A beam’s total energy also depends on how many photons it carries.
```
c = fλ ≈ 3.00 × 10⁸ m/s in vacuum
1 nm = 10⁻⁹ m
```

### Example · Wavelength of orange light
Find the vacuum frequency of light with wavelength 600 nm.

**Worked answer**

Convert 600 nm to 6.00 × 10⁻⁷ m. Divide c by λ to get **5.00 × 10¹⁴ Hz**. A longer vacuum wavelength would give a lower frequency.

ORANGE_FREQUENCY_GRAPH_FIGURE

Read from 600 nm on the horizontal axis to the curve, then left to the frequency axis. The axis numbers are multiples of 10¹⁴ Hz. The downward curve shows that increasing wavelength decreases frequency in vacuum.

### Chapter scope
These notes follow BC Science Physics 11 Chapter 7, printed pp. 199–258. Sections 7.1 and 7.2 study reflection from flat and curved mirrors. Section 7.3 studies refraction, total internal reflection, dispersion, and polarization. Section 7.4 applies the ray model to lenses, vision, and optical instruments.

## 2 Rays, reflection, and plane-mirror images
### Draw a normal before measuring angles
A light ray represents the direction of light propagation. At the point of incidence, draw the **normal** perpendicular to the reflecting surface. The incident ray, normal, and reflected ray lie in one plane.
```
θᵢ = θᵣ
Measure both angles from the normal.
```
A smooth surface produces specular reflection. A rough surface reflects rays in many directions because different points have different local normals.

### A virtual image behind a plane mirror
Reflected rays diverge in front of the mirror. Trace them backward in straight lines to find the **virtual image**. It is upright and the same size as the object, at the same perpendicular distance behind the mirror as the object is in front. A screen placed at the apparent image would receive no converging light there.

### Investigation 7-1A · Locating an image
Place a lit object in front of a clear sheet and line up an identical unlit marker behind it. If the object is 20.0 cm in front of the sheet, where should the marker go? Why might you see a faint second image?

PLANE_IMAGE_QUESTION_FIGURE

**Worked answer**

For a plane reflecting surface, the virtual image lies the **same perpendicular distance behind** the surface as the object is in front. In the thin-sheet approximation, place the identical unlit marker **20.0 cm behind** the sheet, at the same height as the lit object.

PLANE_IMAGE_ANSWER_FIGURE

The solid rays carry light from the lit object to the sheet and then toward the observer. Their dashed backward extensions meet at the **virtual image**; these dashed lines are not paths travelled by the reflected light. You see the real marker through the clear sheet. Adjust its position until it overlaps the reflected image. Move your head sideways: the marker and image should stay aligned, with **no relative sideways shift (no parallax)**.

PLANE_IMAGE_DOUBLE_REFLECTION_FIGURE

A faint second image can come from reflection at the **back surface** as well as the front surface of the sheet. Some light enters the sheet, reflects at the back, and returns to the observer along a slightly different path. The thin-sheet approximation ignores this small separation; the sheet thickness is not given, so the second image's displacement cannot be calculated here.

## 3 Pinhole cameras and multiple reflections
### A pinhole produces a real image
Rays from the top and bottom of a scene cross at the hole and reach opposite parts of the screen. The image is inverted and real. Its size depends on the screen-to-hole distance compared with the object-to-hole distance.

### Small pinhole versus large pinhole
In the picture, light travels from the tree on the right through the opening to the screen on the left. Compare the two openings with the object and screen distances kept the same. Use the straight-line ray model: the hole lets light through but does not bend or focus it.

- **Small pinhole:** only a narrow bundle of rays from each point on the tree can pass through. That bundle reaches a small patch on the screen, so neighbouring object points produce little overlap. The image is sharper but dimmer because less light enters.
- **Large pinhole:** rays from the same point on the tree can pass through different parts of the opening. They continue along different straight paths and reach a larger patch on the screen. Patches from neighbouring points overlap, so edges and details merge into a fuzzy image. More light enters, making the image brighter.

Trace the two rays from the treetop in the lower drawing: they pass through different parts of the large hole and reach different places near the bottom of the screen. The same spreading into patches happens for every point on the tree. Both images remain inverted: light from the top reaches the lower screen and light from the bottom reaches the upper screen.

The picture calls the large-hole image “out of focus”; here the blur comes from overlapping patches of light, with no lens to bring each bundle to a point. Making an ordinary pinhole smaller reduces this overlap, but an extremely small hole can also blur the image by diffraction.

### Investigation 7-1B · Two mirrors and a periscope
Two angled mirrors can reflect each other’s images. With a centred object and an angle that divides 360° evenly, the ideal number of images is 360°/θ − 1. The object is counted separately. Parallel facing mirrors give a chain of repeated reflections. A periscope instead uses two parallel reflective faces at 45° to the tube to turn the light twice.

In diagram A, the solid dot is the object and the five dashed circles are its **virtual images**, not extra objects. In B, repeated images appear behind both mirrors and become fainter in real mirrors. In C, follow the arrows: each reflection turns the light through 90°, so the outgoing ray is parallel to the incoming ray. The dashed lines are normals; the angles of incidence and reflection are both 45° at each mirror.

### Example · Mirror height and image count
A student is 1.76 m tall. What is the minimum correctly positioned plane-mirror height to see their full body? How many images does a symmetric 60° mirror pair produce?

Use panel A for the full-body view and panel B for the two-mirror arrangement. The object in panel B lies on the angle bisector.

**Worked answer**

For a student standing upright in front of a vertical plane mirror, the law of reflection makes the limiting reflection points lie halfway in **vertical height** between the eye and the top of the head, and between the eye and the feet. Let H = 1.76 m be the student's height and hₑ their eye height above the floor. The minimum mirror extends from hₑ/2 above the floor to (H + hₑ)/2 above the floor.

MINIMUM_MIRROR_HEIGHT_SOLUTION_FIGURE

Follow the solid arrows from the head top A and feet B to the mirror, then back to the eye E. The dashed lines extend the reflected rays backward to the virtual image. The image is the same distance behind the mirror as the student is in front, so the mirror is halfway horizontally along each straight sightline from E to an image point. The similar triangles on either side of the mirror therefore have equal vertical changes: U and L are also halfway in height. A shorter mirror would miss the head-top ray or the foot ray.
```
Minimum mirror height = (H + hₑ)/2 − hₑ/2
                      = H/2 = 1.76 m / 2 = 0.880 m
```
The eye height cancels, so its numerical value is not needed to calculate the mirror's height. It is needed to set the mirror's position. The minimum height is independent of the student's distance from the mirror in this ideal ray model.

For the symmetric mirror pair, the object lies on the 60° angle bisector. In the ideal model, 360°/60° = 6 counts the object together with its images. Subtract the object to obtain **6 − 1 = 5 images**.

## 4 Concave and convex mirrors
### Start with the reflecting surface
A curved mirror is like part of a shiny spoon. Look at the side that reflects light:

- A **concave mirror curves inward**, like the inside of a spoon or a small cave.
- A **convex mirror bulges outward**, like the back of a spoon. Security mirrors are convex so they can show a wide view.

In the diagrams below, light arrives from the **left**. The left side is **in front of the mirror**, where light arrives and reflects. The shaded right side is **behind the mirror**. “Front” does not mean the right side of the page.

### Vertex, focus, and centre of curvature
Imagine cutting a small curved patch from a hollow sphere to make a **spherical mirror**. Its labels describe different things:

- **C — centre of curvature:** the centre of that imaginary sphere. C is a point in space, not a mark on the mirror.
- **V — vertex:** the middle point of the mirror's curved surface.
- **Principal axis:** the straight reference line through C and V.
- **F — principal focus:** the point where rays initially parallel to the axis meet after reflection, or appear to come from. The next two diagrams show the difference.

The **radius of curvature R** is the distance from V to C. The **focal length f** describes how far F is from V. For a spherical mirror, using rays close to the principal axis:
```
distance VF = |f| ≈ R/2
```
The bars in |f| mean the **positive distance**, without a sign. For example, if R = 40 cm, F is about 20 cm from V, halfway between V and C. Topic 6 introduces signed focal lengths.

### Concave: parallel rays come together
Follow the arrows: two parallel incoming rays strike different parts of the inward-curving mirror, then reflect back toward the left. The reflected rays **converge**, meaning they come together at F, in front of the mirror.

CONCAVE_FOCUS_FIGURE

This is a **real focus** because actual light passes through it. A screen placed there can receive a small bright spot from a distant point source. Here the order along the axis is **C — F — V**: C is the sphere's centre; F is the light's meeting point. They are different points.

### Convex: parallel rays spread apart
The outward-curving mirror makes the reflected rays **diverge**, meaning they spread apart as they return toward the left. They never actually meet in front of the mirror.

CONVEX_FOCUS_FIGURE

Extend the reflected rays backward using the **dashed lines**. Those extensions meet at F behind the mirror, so the light **appears to have come from F**. This is a **virtual focus**: the dashed lines are a drawing aid; light does not travel through the mirror along them. A screen placed at that F cannot catch a focused spot. Here the order is **V — F — C**, behind the mirror.

**Remember:** concave brings parallel rays together; convex spreads them apart. These statements are about rays arriving parallel to the principal axis. A nearby object's image need not be at F; Topic 5 shows its position.

### How well does the spherical model work?
For a spherical mirror, rays far from the axis can miss the common focus, blurring the spot. This is called **spherical aberration**. We use rays near the axis so that F is approximately halfway to C. A **parabolic mirror** has a different curve that brings rays parallel to its axis to the same focus in the ideal model.

### Investigation 7-2A · Measuring focal length
Why use a distant lamp when finding the focal length of a concave mirror? What is f if the sharp image of a very distant lamp is 18 cm from the vertex?

**Worked answer**

1. A very distant lamp sends rays to the mirror that are almost parallel. A concave mirror brings those rays together near F.
2. Move a screen in front of the mirror until the lamp's image is sharp. The screen is now approximately at F.
3. Measure from **V to the screen**, not from C. Here VF = 18 cm, so **f ≈ +18 cm** for this concave mirror.

DISTANT_LAMP_FOCUS_FIGURE

The length unit is cm, as expected. As a model check, R ≈ 2f ≈ 36 cm, placing C twice as far from V as F. A closer lamp outside F forms its sharp image farther from the mirror than F, so using that screen distance as f would overestimate the focal length.

## 5 Drawing ray diagrams for mirrors
### Trace two rays from the tip
For a concave mirror, a ray parallel to the principal axis reflects through F. A ray through F reflects parallel to the axis. A ray directed through C hits the mirror along its local normal and retraces its path. A ray striking the vertex reflects at equal angles to the principal axis.

Where reflected rays cross, they form a **real image**. Where only their backward extensions cross, they form a **virtual image**. Draw extensions as dashed lines. For a convex mirror, a parallel incident ray reflects as if it came from the focus behind the mirror.

### Investigation 7-2B · Image positions
Put an object beyond C, at C, between C and F, at F, and inside F. Predict the image in each case before moving a screen. Then explain why a convex security mirror gives a reduced image.

MIRROR_IMAGE_POSITIONS_QUESTION_FIGURE

For each setup, predict the image's location, orientation, relative size, and whether it can be received on a screen. C is the centre of curvature, F the principal focus, and V the mirror vertex. The object positions are illustrative.

**Worked answer**

- **Beyond C** gives a real, inverted, reduced image between C and F.
- **At C** gives a real, inverted, same-size image at C.
- **Between C and F** gives a real, inverted, enlarged image beyond C.
- **At F** gives parallel reflected rays from each object point. There is no finite image.
- **Inside F** gives an upright, enlarged virtual image behind the mirror.
- A **convex mirror** gives an upright, reduced virtual image for a real object. Its backward extensions cross between the vertex and the virtual focus.

Compare the two rays from the tip of each object below. Solid arrows show actual light. Dashed rays extend reflected rays backward; light does not travel through the mirror along them. The magenta arrow marks the image. A screen receives an image only where actual reflected rays converge.

MIRROR_IMAGE_POSITIONS_ANSWER_FIGURES

The outward-curving face of a convex security mirror makes reflected rays diverge. Their backward extensions meet behind the mirror between V and F, closer to the mirror than the object is in front. The ray geometry therefore gives an upright image with a smaller height. This reduced view lets a security mirror show a wider scene.

## 6 Mirror equation and magnification
### Two questions, two equations
A ray diagram shows roughly where an image forms. The **mirror equation** calculates its position. **Magnification** tells you whether the image is upright or inverted and how its height compares with the object's height.

Use the ideal spherical-mirror model with rays close to the principal axis. The objects in this section are real objects placed in front of the reflecting surface.

### Use signed distances
Start every distance measurement at **V, the mirror vertex**, and measure along the principal axis. The subscripts o and i mean **object** and **image**:

- **dₒ — object distance:** from V to the object. For a real object in front of the mirror, dₒ is positive.
- **dᵢ — image distance:** from V to the image. A real image in front has positive dᵢ; a virtual image behind has negative dᵢ.
- **f — focal length:** from V to F, with a sign. A concave mirror has positive f; a convex mirror has negative f.

These are **optics sign rules**, not a left/right coordinate rule. If you draw the mirror facing the other way, a real image in front still has positive dᵢ. For a concave mirror, the object position determines whether its image is real or virtual; the mirror type alone does not settle that.

### Calculate image position first
**One mirror equation works for both concave and convex mirrors:**
```
1/f = 1/dₒ + 1/dᵢ
```
Use **f > 0 for concave** and **f < 0 for convex**. Keep the equation the same; the sign of f accounts for the mirror's shape. All three distances must use the **same unit**, such as cm. To find dᵢ, subtract 1/dₒ from both sides, then take the reciprocal:
```
1/dᵢ = 1/f − 1/dₒ
     = (dₒ − f)/(f × dₒ)

dᵢ = (f × dₒ)/(dₒ − f)
```
This rearranged form also works for **both mirror types**, provided dₒ ≠ f.

Further reading: [Why does one mirror equation work for both shapes?](mirror-equation-derivation.html)

**The reciprocal step matters:** if 1/dᵢ = 0.0400 cm⁻¹, then dᵢ = 1/0.0400 = 25.0 cm. The number 0.0400 is not the image distance. If the right side is zero, the reflected rays are parallel and there is no finite image distance; do not divide by zero.

Read the sign of your result: **positive dᵢ → real image in front**, which can be received on a screen; **negative dᵢ → virtual image behind**, located by backward ray extensions.

### Read the equation on a graph
Compare mirrors with the **same focal-length magnitude, 20.0 cm**. The solid curve uses **f = +20.0 cm for concave**; the dashed curve uses **f = −20.0 cm for convex**. Both are calculated from **dᵢ = (f × dₒ)/(dₒ − f)**. These are model curves, not measured data.

MIRROR_DISTANCE_GRAPH

Read **dₒ on the horizontal axis**, then go to the curve and read **dᵢ on the vertical axis**:

- **Concave, dₒ = 100 cm:** dᵢ = (+20.0 × 100)/(100 − 20.0) = **+25.0 cm**, a real image in front.
- **Convex, the same dₒ = 100 cm:** dᵢ = (−20.0 × 100)/(100 − (−20.0)) = **−16.7 cm**, a virtual image behind. Notice that subtracting negative f makes the denominator 120 cm.
- **Concave, dₒ = 10.0 cm:** dᵢ = **−20.0 cm**, a virtual image behind. This object is inside F.
- **Concave, dₒ = 20.0 cm = f:** there is **no finite image distance**, so its two curve branches do not join. The grey vertical line marks this object position. The convex curve remains continuous there: its f is −20.0 cm, so dₒ − f is not zero.

For a convex mirror with a real object, f × dₒ is negative and dₒ − f is positive. Therefore **dᵢ is always negative**: the image is virtual. For a concave mirror, dᵢ can be positive or negative depending on whether the object is outside or inside F.

This graph plots two **distances**. It is not a picture of a light ray or the mirror's shape. Large concave-mirror image distances near dₒ = f extend beyond the plotted range.

### Then describe the image with magnification
Let **hₒ** be the object's height and **hᵢ** the image's signed height, both measured perpendicular to the axis. Take an upright object as positive: an image above the axis has positive height and an inverted image below has negative height.
```
m = hᵢ/hₒ = −dᵢ/dₒ
hᵢ = m × hₒ
```
Magnification m has **no units**, because it is a ratio of two lengths. Read its sign and size separately:

- **Sign gives orientation:** m > 0 means upright; m < 0 means inverted.
- **Magnitude gives relative height:** |m| < 1 means smaller; |m| = 1 means the same height; |m| > 1 means larger.

For example, **m = −0.250** means *inverted and one quarter as tall*. **m = +2.0** means *upright and twice as tall*. A minus sign describes orientation, not a physically negative size. Do not confuse the sign of dᵢ (image location) with the sign of m (image orientation).

The **same magnification equation also works for both mirrors**. For the convex case on the graph, m = −(−16.7)/100 ≈ **+0.167**: the image is upright and about one sixth as tall. For the concave case at the same object distance, m = −(+25.0)/100 = **−0.250**: inverted and one quarter as tall.

MIRROR_EQUATION_SOLUTION_FIGURE

In this **ray diagram**, the upright object is 100 cm from V and the inverted image is 25.0 cm from V. The two reflected rays cross at the image tip. Compare the arrow heights: the image is one quarter as tall, matching m = −25.0/100 = −0.250. Every horizontal distance starts at V.

### Sample 7.2.1 · Where does the image form?
A concave mirror of focal length 20.0 cm is 1.00 m from an object. Find image distance and magnification.

Use the ray diagram immediately above: it shows this same 100 cm object distance and 20.0 cm focal length. Its image position and arrow heights illustrate the results below.

**Worked answer**

**1. Choose the principle and assign signs.** The mirror equation applies to this concave mirror in the small-angle model. Its focal length is positive, and the real object distance is positive. Convert to a common unit before calculating:
```
f = +20.0 cm
dₒ = 1.00 m = 1.00 × 10² cm
```
**2. Solve for image distance.** Subtract reciprocals, then invert the result:
```
1/dᵢ = 1/f − 1/dₒ
     = 1/(20.0 cm) − 1/(100 cm)
     = 0.0500 cm⁻¹ − 0.0100 cm⁻¹
     = 0.0400 cm⁻¹

dᵢ = 1/(0.0400 cm⁻¹) = +25.0 cm
```
The positive sign places a **real image 25.0 cm in front of V**. Both the object and this image are on the reflecting side of the mirror.

**3. Calculate magnification.** Keep the minus sign in the formula:
```
m = −dᵢ/dₒ
  = −(+25.0 cm)/(100 cm)
  = −0.250
```
The image is **inverted** because m is negative, and its height is **0.250 times the object's height**. No object height was supplied, so an image height in centimetres cannot be calculated.

**4. Check the answer.** Substitution gives 1/20.0 = 1/100 + 1/25.0, with every term in cm⁻¹. Also, C is 2f = 40.0 cm in front of V. The object is beyond C, so Topic 5 predicts a real, inverted, smaller image between F and C. The calculated 20.0 cm < 25.0 cm < 40.0 cm agrees.

## 7 Refractive index and Snell’s law
### Refractive index tells you the speed
Light travels at **c ≈ 3.00 × 10⁸ m/s in vacuum**. In a transparent material it travels at speed v. The **refractive index n** compares these speeds:
```
n = c/v          so          v = c/n
```
The units cancel, so **n has no units**. A larger n means a smaller speed. Air has n ≈ 1.00; the glass in our example has n = 1.50, so its light speed is approximately (3.00 × 10⁸)/1.50 = **2.00 × 10⁸ m/s**. An index of 1.50 means the speed is c/1.50.

### What changes when light enters another medium?
At a **stationary boundary**, transmitted light keeps the **same frequency f**, measured in hertz (Hz). Here f means frequency, not the mirror focal length used in Topic 6. Speed v and wavelength λ can change:
```
v = fλ          so          λ = v/f
```
If the speed decreases while frequency stays constant, the wavelength becomes shorter. If the speed increases, the wavelength becomes longer. At an oblique angle, the ray can also change direction: this is **refraction**.

### Draw the normal before measuring angles
The **boundary** is the surface separating the materials. The **normal** is an imaginary line perpendicular to that surface at the point where the ray crosses it.

- **Medium 1** is where the light starts: index n₁ and incident angle θ₁.
- **Medium 2** is where the light enters: index n₂ and refracted angle θ₂.
- Measure **both angles from the normal**, not from the surface. A ray along the normal has angle 0°.

REFRACTION_DIRECTIONS_FIGURE

In the left panel, light slows down in glass and bends **toward the normal**: θ₂ is smaller. In the right panel, the same path is reversed: light speeds up in air and bends **away from the normal**. The medium numbers follow the direction of travel; glass becomes medium 1 on the return trip.

### One Snell’s law works in both directions
For refraction between two transparent media:
```
n₁ sin θ₁ = n₂ sin θ₂

sin θ₂ = (n₁/n₂) sin θ₁
θ₂ = sin⁻¹[(n₁/n₂) sin θ₁]
```
Use **degree mode** when your angles are in degrees. The calculator's **sin⁻¹** means inverse sine (arcsine), not 1/sin.

At oblique incidence, **higher n → slower → toward the normal**; **lower n → faster → away from the normal**, provided a refracted ray exists. At normal incidence, θ₁ = 0° gives θ₂ = 0°: speed and wavelength can change without bending the ray. If the calculated sine exceeds 1, no real refracted angle exists; Topic 9 explains total internal reflection.

### Read the angle change on a graph
Keep air at n₁ = 1.00 and glass at n₂ = 1.50. Read the incident angle horizontally and the refracted angle vertically. The curve is calculated from Snell’s law, not measured data.

SNELL_ANGLE_GRAPH

The curve lies below the dashed equal-angle line: **θ₂ < θ₁**, so this air-to-glass ray bends toward the normal. At θ₁ = 35.0°, the graph gives θ₂ ≈ 22.5°. This graph compares angles; it does not show the ray's path. Swapping the materials changes the curve.

### Example · Air into glass
A ray enters glass of index 1.50 from air at 35.0° to the normal. Find its angle in glass.

Use the air-to-glass panel and angle graph above: the incident angle is 35.0°, and the glass angle is measured from the same normal.

**Worked answer**

**1. Identify the media and predict the bend.** The ray starts in air, so n₁ ≈ 1.00, and enters glass, so n₂ = 1.50. Because n₂ > n₁, predict θ₂ < 35.0°. The given 35.0° is already measured from the normal.

**2. Apply Snell’s law and isolate the unknown sine.**
```
n₁ sin θ₁ = n₂ sin θ₂
sin θ₂ = (n₁/n₂) sin θ₁
       = (1.00/1.50) sin 35.0°
       ≈ 0.3824
```
**3. Take inverse sine to find the angle.**
```
θ₂ = sin⁻¹(0.3824)
θ₂ ≈ 22.5°
```
The refracted ray travels in the glass at **22.5° to the normal**. The intermediate value 0.3824 is a sine ratio, not an angle.

**4. Check.** The angle decreased, as predicted. Substitution gives n₁ sin θ₁ ≈ 0.574 and n₂ sin θ₂ ≈ 0.574 using the unrounded angle. The refractive indices and sines are unitless; the final angle is in degrees. The diagram and graph show the same result.

## 8 Reversibility, apparent depth, and measuring n
### Why a submerged object appears shallower
Light from a submerged object travels through water, then enters air on its way to your eye. Because water has a higher refractive index than air, the emerging rays bend **away from the normal**.

APPARENT_DEPTH_FIGURE

Follow the solid rays from the actual object to the surface and into the air. Your eye receives only the final directions of those rays. Trace them **backward in straight lines**, as though they had never bent: the dashed lines meet at a point closer to the surface. That is the **apparent position**, a virtual image. The object itself has not moved.

The dashed lines are a viewing construction; actual light in the water followed the solid paths. This diagram uses two nearby rays for one viewing direction. Apparent depth can depend on viewing angle; do not assume one exact apparent depth for every observer.

### Reversibility: light can retrace the path
For the same stationary materials, **reversing a transmitted ray reverses its route**. Snell’s law supports this directly: swap medium 1 with medium 2 and swap the two angles; the equation still holds.
```
Water → air:    n(water) sin θ(water) = n(air) sin θ(air)
Air → water:    n(air) sin θ(air) = n(water) sin θ(water)
```
For a fish viewed through a flat water surface, a light beam sent back from your eye position **along your line of sight** bends toward the normal when entering the water and reaches the actual fish. A straight-moving object does not refract like light: its path must instead be directed toward the actual, deeper position. This comparison assumes the object follows a straight path.

### A parallel-sided glass block shifts the ray
At the first face, an oblique air-to-glass ray bends toward the normal. At the second face, glass-to-air light bends away. With **parallel faces and the same medium on both sides**, the normals are parallel and the two bends restore the original direction.

PARALLEL_BLOCK_FIGURE

The emerging ray is **parallel to the incoming ray**, but usually lies on a different line. The diagram's dashed line shows where the incoming ray would have continued without the block; the gap between the parallel lines is the sideways displacement. At normal incidence there is no sideways displacement. Nonparallel faces, such as a prism, do not generally restore the original direction.

### Measure n by plotting sines, not raw angles
Measure the angles from the normal in air and in a transparent material. Write Snell’s law, then isolate the air-angle sine:
```
n(air) sin θ(air) = n(material) sin θ(material)

sin θ(air) = [n(material)/n(air)] sin θ(material)
```
This has the straight-line form **y = mx**:

- Horizontal axis **x = sin θ(material)**.
- Vertical axis **y = sin θ(air)**.
- Slope **m = Δy/Δx = n(material)/n(air)**. Here m means graph slope, not the magnification from Topic 6.

With n(air) ≈ 1.00, **the slope is approximately the material's refractive index**. Each sine is unitless, so the slope and n are also unitless. Use degree mode to calculate the sines of angles measured in degrees; the plotted coordinates are sine values, not degrees.

### Investigation 7-3A · Find n from a graph
Measure angles in air and in the material. Why graph sin θ(air) vertically against sin θ(material) horizontally? If the graph passes through (0.200, 0.300), estimate the material’s index.

REFRACTIVE_INDEX_GRAPH

**Worked answer**

**1. Identify what the coordinates mean.** The point (0.200, 0.300) means sin θ(material) = 0.200 and sin θ(air) = 0.300. These numbers are not the angles themselves.

**2. Find the slope.** The ideal Snell-law line passes through (0, 0), because normal incidence gives zero angle in both media. Use the supplied point and that origin:
```
m = Δy/Δx
  = (0.300 − 0)/(0.200 − 0)
  = 1.50
```
**3. Convert slope to index.**
```
m = n(material)/n(air)
n(material) = m × n(air)
            ≈ 1.50 × 1.00
            ≈ 1.50
```
**4. Check the physics.** At the supplied point, 1.00 × 0.300 = 1.50 × 0.200, so Snell’s law is satisfied. The index exceeds air's index, consistent with slower light in the material. In an experiment, use several measured points and the slope of a best-fit line, rather than relying on one point. An ideal line goes through the origin; a sizeable experimental offset can flag an angle-zero error.

Use **sin θ(air)/sin θ(material)**, not θ(air)/θ(material), to find the index ratio. The raw-angle ratio is only an approximation at small angles. Reversing the graph axes gives the reciprocal slope, so label them before calculating.

## 9 Critical angle and total internal reflection
### A ray can remain inside the higher-index material
Total internal reflection requires travel from a **higher index** n₁ to a **lower index** n₂ and an incidence angle larger than the critical angle θc. At θc the ideal refracted ray is along the boundary.
```
sin θc = n₂/n₁     when n₁ > n₂
```
At smaller incidence angles, some light usually transmits and some reflects. Optical fibres guide light in a higher-index core surrounded by lower-index cladding. Right-angle prisms can turn a ray by total internal reflection.

### Investigation 7-3B · Water to air
Estimate θc for water with n = 1.33. A ray in water hits the surface at 55° to the normal. Does any refracted ray propagate into air in the ideal model?

**Worked answer**

θc = sin⁻¹(1.00/1.33) ≈ **48.8°**. The ray at 55° is above the critical angle, so it undergoes total internal reflection.

WATER_CRITICAL_ANGLE_FIGURE

## 10 Dispersion and rainbows
### Why a prism separates colours
White light contains a continuous range of visible colours. In ordinary glass, the **refractive index depends on colour**: violet light generally has a slightly larger n than red light. This wavelength dependence is called **dispersion**.

When white light enters a prism, its colours refract by different amounts. The colours refract again on leaving through a second, nonparallel face. For the ordinary glass prism shown, **violet is deflected more than red**, spreading the light into a spectrum.

PRISM_DISPERSION_FIGURE

Follow the incoming white beam, then the two coloured paths. Red and violet are shown as the edges of the spectrum; colours between them are omitted to keep the drawing clear. **The prism separates colours already present in the beam.** A single-colour red laser does not turn into a rainbow of colours merely by crossing the prism.

Compare this with Topic 8: a **parallel-sided slab** with the same outside medium on both sides restores the original direction for each colour. Different colours can have different sideways shifts, but they emerge parallel. The prism's nonparallel faces allow different outgoing directions.

### Rainbows in raindrops
To see a rainbow, look toward rain with the **Sun behind you**. Each droplet acts as a small optical system:

1. **Enter:** sunlight refracts and disperses as it enters water.
2. **Reflect:** some of the light reflects from the inside surface.
3. **Exit:** it refracts again as it leaves, sending different colours in different directions.

RAINBOW_PATHS_FIGURE

The **primary rainbow** uses one internal reflection: **red is on the outer edge and violet on the inner edge**. A fainter **secondary rainbow** uses two internal reflections, appears outside the primary bow, and reverses the order: **violet outside, red inside**. Some light escapes at each encounter with the surface, so less remains in the two-reflection path. The rainbow path involves partial internal reflection; it does not require total internal reflection.

You see the different colours from drops in different directions. The coloured arc comes from **many droplets**, rather than every colour from one drop all reaching the same eye. These ray drawings show the sequence of bends and reflections; they are not a map of the rainbow's position in the sky.

### A shorter wavelength in water does not make red light blue-green
At a stationary boundary, frequency f stays unchanged. Speed v and wavelength λ are linked by v = fλ, so slower light has a shorter wavelength at the same frequency. Here f is frequency in Hz.
```
v = fλ
λ(water)/λ(air) = v(water)/v(air)

For air with n ≈ 1.00:
λ(water) ≈ λ(air)/n(water)
```
Colour charts normally associate colours with wavelengths in air or vacuum. A wavelength measured **inside water** must be interpreted using the speed in water. For this single-colour beam, the frequency stays the same, and the light remains red.

WAVELENGTH_MEDIUM_GRAPH

### Example · Colour when light enters water
A red laser has wavelength 650 nm in air. Find its wavelength in water of index 1.33. Does the light become blue-green?

Compare the two red bars above. They represent the same beam in different media, with frequency held constant.

**Worked answer**

**1. Identify what stays fixed.** The air-water boundary is stationary, so the frequency is unchanged. Take n(air) ≈ 1.00; the light travels more slowly in water with n = 1.33.

**2. Use the speed and wavelength ratios.** Because λ = v/f and f is constant:
```
λ(water) ≈ λ(air)/n(water)
         = 650 nm / 1.33
         ≈ 489 nm
```
The refractive index has no units, so the wavelength remains in nm. Its decrease agrees with the decrease in speed.

**3. Answer the colour question.** The beam **remains red**. Its frequency is approximately (3.00 × 10⁸ m/s)/(650 × 10⁻⁹ m) = **4.62 × 10¹⁴ Hz** on both sides. A different beam with wavelength 489 nm **in air** would have a higher frequency, about 6.13 × 10¹⁴ Hz. The two wavelengths refer to different media and cannot be compared as though both were measured in air.

## 11 Polarization and glare
### A direction for the electric field
Light is transverse. A linear polarizer transmits the electric-field component along its transmission axis. Two ideal polarizers with axes at right angles block a beam after the first has selected one linear polarization. A calcite crystal can split light into two rays with different polarizations.

### Investigation 7-3C · Rotate the filter
Why can sunglasses with a vertical transmission axis reduce glare from a road? How would you test a camera polarizer at the edge of a pond?

**Worked answer**

Reflections from horizontal surfaces can be strongly **horizontally polarized**. A vertical transmission axis suppresses much of that glare. Rotate the camera filter while watching the surface. At the angle that dims the reflection, detail beneath the surface may become clearer.

GLARE_POLARIZER_FIGURE

## 12 Thin lenses and principal rays
### Converging and diverging lenses
For ordinary glass in air, a lens thicker in the centre is typically **converging**, and one thinner in the centre is typically **diverging**. A thin lens has a focus on each side. To draw a ray diagram, treat the ray as changing direction at the centre plane. The actual refraction occurs at both surfaces.

- For a converging lens, an incoming ray parallel to the axis passes through the far focus. A ray through the near focus leaves parallel.
- For a diverging lens, a parallel incoming ray leaves as if it came from the near focus. A ray aimed at the far focus leaves parallel.
- A ray through the optical centre of a thin lens travels approximately straight.

### Investigation 7-4A · Comparing lens shapes
A ray box sends parallel rays through a convex cylindrical lens and then through a concave cylindrical lens in separate trials. What happens in each trial? What can happen if the two lenses are placed together?

**Worked answer**

The convex lens converges rays in the curved cross-section. The concave lens diverges them. In contact, lens powers add. If the powers are equal and opposite, the combination has approximately zero net power. Separating the lenses changes the bundle entering the second one.

LENS_SHAPE_TRIALS_FIGURE

## 13 Thin-lens equation and image size
### Same algebra, different image side
The thin-lens equation uses the same signed form as the mirror equation.
```
1/f = 1/dₒ + 1/dᵢ         m = −dᵢ/dₒ
Converging lens: f > 0   Diverging lens: f < 0
```
For a lens and a real object, a positive dᵢ places the real image on the **opposite side**. Negative dᵢ places the virtual image on the **object side**. For a converging lens, moving a real object from beyond 2f to f moves the real image farther away. At 2f the image is life-size. Inside f it is virtual, upright, and enlarged. A diverging lens with a real object makes an upright, reduced virtual image.

### Example · Image on a screen
A 4.0 cm object is 30.0 cm from a converging lens of focal length 20.0 cm. Find where to put the screen and predict the image height.

**Worked answer**
```
1/dᵢ = 1/20.0 − 1/30.0 = 1/60.0 cm⁻¹
dᵢ = +60.0 cm, on the opposite side
m = −60.0/30.0 = −2.00
hᵢ = −8.0 cm
```
The image is real and inverted, with a height of **8.0 cm**. The negative sign gives its orientation.

LENS_SCREEN_EXAMPLE_FIGURE

Measure both distances from the lens. The solid rays meet on the opposite side, so a screen can receive the image there. Compare the arrow heights: 8.0/4.0 = 2.0, while the inversion gives the minus sign in m = −2.00.

### Investigation 7-4B · Predict and test
Focus a distant object on a screen to estimate f. Then place a nearby object at exactly 2f and find the sharp image. What changes when the object is moved inside f?

**Worked answer**

At 2f, expect a real, inverted, life-size image at 2f on the far side. Inside f, no screen position produces the virtual image. Look through the lens toward the object to see an upright magnified view. Compare measured distances with the lens equation.

LENS_AT_TWO_F_FIGURE

LENS_INSIDE_FOCUS_FIGURE

The second diagram uses dₒ = 0.5f as an **illustrative position**, not a supplied measurement. At other positions inside f the virtual image distance and size change. In every inside-f case, the outgoing rays diverge and their backward extensions locate the image on the object side.

## 14 The eye and corrective lenses
### Accommodation and the retina
The cornea provides much of the eye’s focusing power. The eye lens adjusts its shape to bring near or far objects into focus on the retina. The iris changes the pupil size to control light entry.

- With **myopia** (nearsightedness), rays from a distant object would focus in front of the retina. A diverging corrective lens reduces their convergence.
- With **hypermetropia** (farsightedness), light from a near object may focus behind the retina. A converging lens adds focusing power.
- **Astigmatism** can arise when different directions have different curvatures. A cylindrical correction changes power by direction.

### Example · Choose the correcting lens
An uncorrected eye focuses parallel light in front of its retina. Which kind of lens helps, and how does it change the rays?

**Worked answer**

Use a **diverging lens** for the nearsighted eye. It spreads the parallel rays slightly before they enter the eye. The eye then brings them together farther back, at the retina when the correction is suitable.

MYOPIA_CORRECTION_FIGURE

## 15 Cameras, projectors, microscopes, and telescopes
### Camera
A camera forms a **real, inverted image** on its sensor. For distant objects, the sensor is near the focal plane. To focus on a closer object with a fixed focal length, increase the lens-to-sensor distance.

### Slide projector
A slide projector places the illuminated slide between f and 2f. Its lens forms an **enlarged, inverted real image** on the screen.

### Compound microscope
The objective makes a **real, enlarged intermediate image**. This image is the object for the eyepiece, which acts like a magnifying glass. A magnifying glass holds its object inside f and produces a larger, upright virtual image relative to that object. In the microscope, the final virtual image remains inverted relative to the original specimen.

### Astronomical telescope
The objective lens or mirror forms a real image of a distant object near its focal plane. The eyepiece increases the angle the image subtends at your eye, so the object appears larger. Binoculars commonly use prisms to fold the light path and orient the image.

Further reading: [Four optical devices: properties and applications](optical-devices-comparison.html).

### Example · A life-size photograph
With a simple convex lens, where must a small object and a sensor be placed to make an image the same size as the object?

**Worked answer**

For a life-size real image, |m| = 1 and dᵢ = dₒ. Then 1/f = 2/dₒ. Place the object and sensor at **2f on opposite sides** of the lens. The image on the sensor is inverted.

LIFE_SIZE_PHOTO_FIGURE
