# Aerodynamics: From Airflow to Propeller Thrust

**Course**: ME136 | **Source**: Summary I - Aerodynamics | **Last modified**: 23 December 2026

To hover, a quadcopter's propellers have to push up exactly as hard as gravity pulls down. But we can't command a force. We can only command how fast each motor spins.

So how do we turn a spin speed into a force? <mark>Finding that relation is the goal of this note</mark>.

The way in is to notice that a propeller blade is just a small wing that travels in a circle. If we can find the force on a wing, we can find the force on a thin slice of a blade, then add up the slices.

This is a problem in **aerodynamics**, the study of how air moves around objects and the forces this creates. We'll start with a falling object, move on to a wing, and finish with a propeller.

Each step provides one piece of the answer:

| Piece | Section |
| --- | --- |
| The force on an object at a known air speed | Lift and drag |
| Which simplifications we're allowed to make | Flow regimes |
| Why a wing is pushed up | Bernoulli's principle and lift |
| How much lift a given shape and angle produce | Lift and angle of attack |
| What changes at the tips of a real wing | Finite wings |
| The force of a spinning propeller, and what it costs | Propeller thrust, drag moment, and power |

## Lift and drag

Hold your hand flat out of a moving car's window, and the air pushes it backward. Tilt it slightly, and the air pushes it upward as well.

These are the two forces that this entire note is about:

- **Drag** ($F_D$) acts along the airflow, opposing the motion.
- **Lift** ($F_L$) acts perpendicular to the airflow. In level flight, that's upward.

Moving air carries $\frac12\rho v^2$ of energy per unit volume. This has units of pressure, so multiplying it by an area gives a force.

<mark>Everything else, such as shape and angle, is collected into one number called a coefficient</mark>.

> [!key] Lift and drag equations
>
> $$
> \color{red}
> F_L=\frac12\rho v_\infty^2A_WC_L,\qquad F_D=\frac12\rho v_\infty^2A_FC_D
> $$
>
> where:
>
> - $\rho$: air density (kg/m³), ~1.225 kg/m³ at sea level
> - $v_\infty$: **free-stream velocity**, the object's speed relative to the undisturbed air (m/s)
> - $A_W$: wing area (m²)
> - $A_F$: frontal area, the side facing the airflow (m²)
> - $C_L,C_D$: **lift coefficient** and **drag coefficient** (no units)

Speed matters the most because it's squared: <mark>flying twice as fast gives four times the lift</mark>.

The two areas are different on purpose. Lift uses the wing seen from above, and drag uses the side that faces the airflow.

For now, treat $C_L$ and $C_D$ as known. Most of this note is about where $C_L$ comes from.

### Falling objects and terminal velocity

Let's start with drag alone. Suppose a quadcopter's motors stop in mid-air:

1. It's barely moving at first, so there's almost no drag and it accelerates downward.
2. As it speeds up, drag grows with $v_\infty^2$.
3. Eventually, <mark>**drag equals the weight $mg$**</mark>. The net force is zero, so it stops accelerating.

The constant speed it settles at is called the **terminal velocity**, $v_T$. To find it, set drag equal to weight and solve for the speed.

> [!key] Terminal velocity
>
> $$
> \frac12\rho v_T^2A_FC_D=mg
> \quad\Rightarrow\quad
> v_T=\sqrt{\frac{2mg}{\rho A_FC_D}}
> $$

> [!example] A falling quadcopter
>
> For a 1.5 kg quadcopter with $A_F=0.05$ m² and $C_D=1.0$:
>
> $$
> v_T=\sqrt{\frac{2(1.5)(9.81)}{(1.225)(0.05)(1.0)}}\approx21.9\text{ m/s}
> $$
>
> That's ~79 km/h.

Figure 1 shows how long this quadcopter takes to get there.

- The **blue curve** is its speed after the motors stop.
- The **dashed line** is the same fall without any drag, so the gap between the two is the effect of drag.
- The **dotted line** is the terminal velocity that we just calculated.

![Falling speed against time, levelling off at the terminal velocity of 21.9 m/s](figures/aerodynamics/terminal_velocity.png)

***Figure 1.** Drag grows until it cancels the weight, so the speed levels off.*

In the first second, the two curves are close together, since there's hardly any drag yet. After about 4 s, the quadcopter has reached 95% of its terminal velocity.

## Flow regimes

Air doesn't always behave the same way. Two numbers tell us which behavior to expect, and <mark>which simplifications we can make later</mark>.

### Reynolds number

Air can move in smooth layers, called **laminar** flow, or chaotically, called **turbulent** flow.

Momentum amplifies disturbances, while **viscosity** (a fluid's internal resistance to flowing) smooths them out. The **Reynolds number** <mark>compares the two</mark>.

> [!key] Reynolds number
>
> $$
> Re=\frac{\rho v_\infty L}{\mu}
> $$
>
> where:
>
> - $L$: **characteristic length** (m), such as a pipe's diameter or a wing's front-to-back length
> - $\mu$: **dynamic viscosity** (Pa·s), ~$1.8\times10^{-5}$ Pa·s for air
>
> For flow over a wing, roughly:
>
> - $Re<10^5$: laminar
> - $Re>10^5$: turbulent

The change is gradual, and the threshold depends on the shape. Pipe flow can turn turbulent at a few thousand.

### Mach number

When air speeds up around an object, does it also get compressed? That depends on how the object's speed compares with the speed of sound.

> [!key] Mach number
>
> $$
> M=\frac{v_\infty}{v_{sound}}
> $$
>
> where $v_{sound}\approx340$ m/s at sea level.
>
> - $M<0.3$: **incompressible**. The density stays approximately constant.
> - $0.3<M<1$: **subsonic** (slower than sound), but density changes start to matter.
> - $M>1$: **supersonic** and **compressible**. The density changes significantly.

> [!example] Flow around a small drone
>
> A fixed-wing drone flies at 15 m/s, and its wing measures 0.2 m from front to back:
>
> $$
> Re=\frac{(1.225)(15)(0.2)}{1.8\times10^{-5}}\approx2\times10^5,\qquad M=\frac{15}{340}\approx0.04
> $$
>
> - $Re$ is large, so momentum dominates. Viscosity only matters in a thin layer near the wing, so we can ignore it when calculating lift.
> - $M$ is far below 0.3, so we can treat the density as constant.

> [!warning] Two different aircraft
>
> This note uses two examples that are both small drones. The **quadcopter** (1.5 kg) has propellers and no wings, and the **fixed-wing drone** (2 kg) has wings.
>
> In the sections about wings, “our drone” always means the fixed-wing one. The quadcopter returns at the end, for the propellers.

## Bernoulli's principle and lift

Why does moving air push a wing up at all?

Forces on a surface come from pressure. A net upward force means that the pressure below the wing is higher than the pressure above, so we need to find what makes them different.

We'll use the simplest setup that produces lift:

- The wing is infinitely long, so every cross-section is the same. That cross-section is called an **airfoil**.
- The flow is steady (doesn't change over time) and incompressible.
- The air is **inviscid**, meaning that it has no viscosity.

Incompressible and inviscid are what the Mach and Reynolds numbers just allowed. The infinite length isn't realistic, and we'll remove it in the section on finite wings.

We also need two terms:

- **Streamline**: the path that a small parcel of air follows through a steady flow.
- **Streamtube**: a bundle of neighboring streamlines. Air never crosses a streamline, so it acts like a pipe with invisible walls.

### Pressure and speed

The first tool connects pressure to speed. It's <mark>conservation of energy for a unit volume of air</mark>.

> [!key] Bernoulli's equation
>
> Along a streamline in a steady, incompressible, inviscid flow:
>
> $$
> \color{red}
> P+\frac12\rho v^2+\rho gh=\text{constant}
> $$
>
> where $P$ is the pressure (Pa), $v$ is the local air speed (m/s), and $h$ is the height (m).

An airfoil is so thin that $\rho gh$ barely changes from bottom to top, so we can drop it:

$$
P+\frac12\rho v^2=\text{constant}
$$

> [!intuition] Fast air has low pressure
>
> Where the air speeds up, its pressure drops. Where it slows down, its pressure rises.

So why would the air above the wing move faster?

### Speed and area

The second tool connects speed to the shape of the flow.

Air can't pile up inside a streamtube, so the same mass passes through every cross-section each second. This is the **mass flow rate**, $\rho Av$. Since $\rho$ is constant, it cancels out.

> [!key] Continuity equation
>
> Along a streamtube in a steady, incompressible flow:
>
> $$
> A\cdot v=\text{constant}
> $$
>
> where $A$ is the cross-sectional area of the streamtube (m²).

<mark>Where a streamtube narrows, the air inside moves faster</mark>, like water at the nozzle of a hose.

### The pressure difference around an airfoil

Figure 2 puts both tools together, to show where the pressure difference comes from.

- The **black lines** are streamlines.
- The **yellow band** is a single streamtube. Follow it from left to right, and watch its width.
- The **background color** is the pressure, compared with the undisturbed air far away. Blue is lower, and red is higher.

![Streamlines around an airfoil, crowded together above it and spread out below it, with low pressure above and high pressure below](figures/aerodynamics/airfoil_pressure.png)

***Figure 2.** Streamtubes narrow above the airfoil and widen below it.*

1. The airfoil's shape and tilt squeeze the streamtubes above it and spread out the ones below.
2. By continuity, the air above speeds up and the air below slows down.
3. By Bernoulli's equation, the pressure drops above and rises below.
4. The pressure below is higher than above, so <mark>the airfoil is pushed up</mark>.

> [!warning] Lift is not caused by a “longer path”
>
> The lecture says the air above moves faster because the curved top is a longer path. This is a common misconception.
>
> Nothing forces the air above and below to take the same time. In reality, the air above reaches the back first. The real reason is the narrowing streamtubes.

### The meaning of the lift coefficient

We can now turn the pressure difference into a force, and compare it with the lift equation.

> [!derivation]+ Lift from the pressure difference
>
> The air above and below comes from the same undisturbed flow, so Bernoulli's constant is the same for both:
>
> $$
> P_{top}+\frac12\rho v_{top}^2=P_{bottom}+\frac12\rho v_{bottom}^2
> $$
>
> Rearrange for the pressure difference:
>
> $$
> \Delta P=P_{bottom}-P_{top}=\frac12\rho\left(v_{top}^2-v_{bottom}^2\right)
> $$
>
> Multiply by the wing area to get a force, treating $v_{top}$ and $v_{bottom}$ as averages over the wing:
>
> $$
> F_L\approx\frac12\rho\left(v_{top}^2-v_{bottom}^2\right)A_W
> $$
>
> Set this equal to $F_L=\frac12\rho v_\infty^2A_WC_L$ and solve for $C_L$:
>
> $$
> C_L\approx\frac{v_{top}^2-v_{bottom}^2}{v_\infty^2}
> $$

> [!intuition] What $C_L$ measures
>
> $C_L$ is how strongly a wing speeds up the air above it compared to the air below.
>
> It depends on the wing's shape and angle, but not on its size or speed (within the same flow regime).

> [!example] The pressure that holds up a drone
>
> Our drone has a mass of 2 kg and a wing area of 0.3 m². In level flight, lift equals weight:
>
> $$
> \Delta P=\frac{mg}{A_W}=\frac{(2)(9.81)}{0.3}\approx65\text{ Pa}
> $$
>
> That's less than 0.1% of atmospheric pressure (~101,000 Pa).

## Lift and angle of attack

We know what $C_L$ means, but <mark>not how to find it for a given wing</mark>.

Its main input is the **angle of attack**, $\alpha$: the angle between the airflow and the **chord line**, the straight line from the front of the airfoil to the back.

Figure 3 shows a symmetric airfoil at three angles, one for each type of behavior. The red line is the chord line:

- **At $\alpha=0$ (3a, top)**: the flow is identical above and below, so there's no lift.
- **At $\alpha>0$ (3b, middle)**: <mark>the air is turned downward, so the wing is pushed up</mark>. A larger angle gives more lift.
- **If $\alpha$ is too large (3c, bottom)**: the air can't follow the upper surface anymore. The flow **separates** from the wing, and most of the lift is lost. This is called **stalling**, and has its own section below.

![Three panels showing symmetric flow at zero angle of attack, downward-turned flow at a positive angle, and separated flow at a large angle](figures/aerodynamics/angle_of_attack.png)

***Figure 3.** Lift starts at zero, grows with the angle, and collapses once the flow separates.*

The next question is how much lift each angle gives. We'll find it for a flat plate first, then add the curvature of a wing, and finally stalling.

### Flat plates

The simplest airfoil is a thin flat plate. **Thin airfoil theory** finds its lift under three assumptions:

1. The flow is attached, meaning that it follows the surface.
2. The flow is inviscid ($Re\to\infty$) and incompressible ($M\ll1$).
3. The airfoil is thin.

The trick is to replace the plate with a **point vortex**, a flow that swirls around a single point. It speeds up the air above and slows down the air below, just like a lifting wing.

Figure 4 compares the two flows. Figure 4a (left) has the real plate (red line). In Figure 4b (right), it's replaced by a vortex (red dot) in the same incoming air.

Look at how closely the streamlines match away from the center.

![Flow around a flat plate next to the flow around a point vortex, with nearly identical streamlines away from the center](figures/aerodynamics/flat_plate_vortex.png)

***Figure 4.** With the right strength, a vortex bends the air the same way that the plate does.*

For small angles, the strength of the matching vortex is proportional to $\alpha$, and <mark>so is the lift</mark>. We'll use the result without proof, since the derivation is beyond this lecture.

> [!key] Thin airfoil theory: flat plate
>
> For an attached, inviscid, incompressible flow and a small $\alpha$:
>
> $$
> \color{red}
> C_L=2\pi\alpha
> $$
>
> where $\alpha$ is in **radians**.

> [!example] A flat plate at 5°
>
> $$
> \alpha=5°=0.087\text{ rad}
> \quad\Rightarrow\quad
> C_L=2\pi(0.087)\approx0.55
> $$
>
> Forgetting to convert to radians would give an impossible 31.

In other words, each degree adds about 0.11 to $C_L$.

### Curved airfoils

Most wings are **cambered**, meaning that they curve upward in the middle. This turns the air downward even at $\alpha=0$, so there's lift before the wing is tilted.

The relationship is still a straight line, <mark>just shifted up</mark>.

> [!key] Lift curve
>
> $$
> C_L(\alpha)=C_{L_0}+\underbrace{\left(\frac{\partial C_L}{\partial\alpha}\right)}_{C_{L_\alpha}}\alpha
> $$
>
> where:
>
> - $C_{L_0}$: lift coefficient at $\alpha=0$, which is zero for a flat or symmetric airfoil
> - $C_{L_\alpha}$: slope of the **lift curve** (per radian), $\approx2\pi$ for thin airfoils

Figure 5 shows both cases, using $C_{L_0}=0.35$ as an example value for the cambered airfoil. The green triangle marks the slope, which is $2\pi$ per radian for both lines.

Compare where each line crosses $\alpha=0$.

![Lift coefficient against angle of attack for a flat plate and a cambered airfoil, shown as two parallel lines](figures/aerodynamics/lift_curve_thin.png)

***Figure 5.** Camber shifts the line up without changing its slope.*

So the flat plate isn't a separate model. It's the same line with $C_{L_0}=0$.

### Real airfoils and stall

The straight line says that we could get unlimited lift by tilting the wing further. What stops us?

The line <mark>assumes that the flow stays attached</mark>. Beyond a certain angle, the air can't turn sharply enough to follow the upper surface:

1. The flow detaches and leaves turbulent, swirling air behind.
2. Most of the low pressure above the wing is lost.
3. The lift drops, and the wing stalls.

The highest value that $C_L$ reaches before this happens is the **maximum lift coefficient**, $C_{L,max}$.

Figure 6 shows where a real airfoil (blue) leaves the straight line (dashed). The shaded areas are where it stalls. There are two of them, because a large negative angle makes the flow separate from the lower side.

![Lift curve of a real airfoil, which follows the linear model and then rounds off to a maximum before falling in the stall region](figures/aerodynamics/lift_curve_real.png)

***Figure 6.** The linear model works at moderate angles, and starts to fail before the wing stalls. The curve's shape is illustrative.*

> [!warning] The linear model has limits
>
> $C_L\approx C_{L_0}+C_{L_\alpha}\alpha$ only holds well below $C_{L,max}$. In Figure 6, which is illustrative, the two start to differ at about 7°, long before the wing stalls at 15°.

The rest of this note uses the straight line, and stays below stall.

### Stall speed

Stall also limits how slowly an aircraft can fly. In level flight, lift has to equal weight:

$$
\frac12\rho v_\infty^2A_WC_L=mg
$$

If $v_\infty$ decreases, $C_L$ has to increase to make up for it. This works until $C_L$ reaches $C_{L,max}$. <mark>Any slower, and no angle gives enough lift</mark>.

Substitute $C_L=C_{L,max}$ and solve for the speed.

> [!key] Stall speed
>
> The minimum speed for level flight is:
>
> $$
> v_{stall}=\sqrt{\frac{2mg}{\rho A_WC_{L,max}}}
> $$

A heavier aircraft has to fly faster to stay up. A larger wing lets it fly slower.

> [!example] Our drone's stall speed
>
> For $C_{L,max}=1.2$:
>
> $$
> v_{stall}=\sqrt{\frac{2(2)(9.81)}{(1.225)(0.3)(1.2)}}\approx9.4\text{ m/s}
> $$
>
> It cruises at 15 m/s, so there's a comfortable margin.

## Finite wings

So far, the wing has been infinitely long. Real wings have tips, and <mark>high-pressure air from below escapes around them</mark>.

This costs some lift, and creates a new type of drag. We don't start over, though: the flow around each cross-section is still the one from before, just at a slightly smaller angle.

### Wing geometry

The shape of a **finite wing** seen from above is called its **planform**. Figure 7 labels its dimensions:

- $b$: **wingspan** (m), from tip to tip
- $c$: **chord** (m), from the **leading edge** (front) to the **trailing edge** (back)
- $S$: **planform area** (m²). This is the same area as $A_W$ in the lift equation. $S$ is the usual symbol in wing geometry, so you'll see both.

![Planform of a wing with the wingspan b, chord c, and planform area S labeled](figures/aerodynamics/planform.png)

***Figure 7.** The chord can vary along the wing, so we often use its average.*

The average is the **mean chord length** $\bar c$ (m). It makes the area simple to calculate: $S=b\cdot\bar c$.

What matters most is <mark>whether the wing is long and slender or short and stubby</mark>. This is measured by the **aspect ratio**, the number of chords that fit along the wingspan:

$$
\text{AR}=\frac{b^2}{S}=\frac{b}{\bar c}
$$

> [!example] Our drone's aspect ratio
>
> For $b=1.5$ m and $\bar c=0.2$ m:
>
> $$
> \text{AR}=\frac{1.5}{0.2}=7.5
> $$

### Wingtip vortices and downwash

Here's what happens to the escaping air:

1. Air below the wing spills around the tip to the low-pressure side.
2. This makes it swirl, forming **wingtip vortices** that trail behind the wing.
3. <mark>Between the two vortices, the air moves down</mark>. This is called **downwash**.

Figure 8 shows this from two sides. The view from above (8a, top) compares the air that passes over the wing (solid) and under it (dashed). In the view from behind (8b, bottom), start at a wingtip and follow the small arrows from high to low pressure.

![Air flowing outward below the wing and inward above it, forming two counter-rotating wingtip vortices with downwash between them](figures/aerodynamics/wingtip_vortices.png)

***Figure 8.** Air spills around both tips. Between them, it's pushed down.*

These vortices aren't the point vortex from the flat plate. That one was a mathematical trick to calculate lift, and spins around an axis along the wingspan. Wingtip vortices are real swirling air, and spin around the direction of flight.

### Induced angle of attack

Downwash means that the wing no longer meets the free stream head-on. It meets a **local airflow** that's tilted down.

So there are now three angles:

- $\alpha$: **geometric angle of attack**, between the chord line and the free stream
- $\alpha_i$: **induced angle of attack**, by which downwash tilts the airflow
- $\alpha_e=\alpha-\alpha_i$: **effective angle of attack**, which the wing actually experiences

This has two consequences:

1. **Less lift**, because <mark>**$\alpha_e$ is smaller than $\alpha$**</mark>.
2. **More drag**, because <mark>the lift leans backward</mark>.

<span style="color:green">**Recall** that lift is perpendicular to the airflow.</span> The airflow is now tilted by $\alpha_i$, so the **effective lift** $F_\ell$ is too. It splits into two components:

$$
F_L=F_\ell\cos\alpha_i,\qquad F_{D_i}=F_\ell\sin\alpha_i
$$

$F_L$ holds the aircraft up. $F_{D_i}$ points backward, and is called **induced drag**.

Figure 9 puts the angles and forces together. Figure 9a (left) shows them on the wing, and Figure 9b (right) has the same three forces, enlarged. Notice that the lift tilts back by the same angle as the airflow, $\alpha_i$.

![Diagram of the geometric, effective, and induced angles of attack, with the effective lift tilted backward and split into vertical lift and induced drag](figures/aerodynamics/induced_angle.png)

***Figure 9.** The local airflow is roughly halfway between the free stream and the deflected air far behind. Angles are exaggerated.*

> [!intuition] The price of lift
>
> A finite wing can't produce lift without induced drag. It can be reduced, but never removed, even in air with no viscosity.

### Lift and drag of a finite wing

<mark>How large are these two effects?</mark> We need one more result, which we'll use without proof. For $\text{AR}>5$:

$$
\alpha_i\approx\frac{C_L}{\pi\text{AR}}
$$

More lift means stronger vortices, so more tilt. A longer wing keeps the vortices away from most of its area, so less tilt.

> [!aside] Not in the lecture
>
> This formula comes from *lifting-line theory*. It's added here because it lets us derive the two results that the lecture only states.

The derivation below compares two lift coefficients: $C_L$ for the finite wing, and $C_\ell$ for an infinite wing with the same airfoil, at the same geometric angle $\alpha$.

> [!warning] $C_\ell$ doesn't belong to $F_\ell$
>
> Both have the small $\ell$, but they describe different wings:
>
> - $F_\ell$ is a force on the *finite* wing, which experiences the smaller angle $\alpha_e$.
> - $C_\ell$ belongs to the *infinite* wing, which experiences the entire angle $\alpha$.
>
> So don't insert $C_\ell$ into the lift equation to get $F_\ell$. The result would be too large.

> [!derivation]+ Lift of a finite wing
>
> For a thin symmetric airfoil, the infinite wing has $C_\ell=2\pi\alpha$.
>
> A finite wing follows the same rule, but with the effective angle. Substitute $\alpha_i$:
>
> $$
> \begin{aligned}
> C_L&\approx2\pi(\alpha-\alpha_i)\\
> &\approx\underbrace{2\pi\alpha}_{C_\ell}-\frac{2C_L}{\text{AR}}
> \end{aligned}
> $$
>
> $C_L$ is on both sides, so collect it on the left and solve:
>
> $$
> C_L\left(\frac{\text{AR}+2}{\text{AR}}\right)\approx C_\ell
> \quad\Rightarrow\quad
> C_L\approx\left(\frac{\text{AR}}{\text{AR}+2}\right)C_\ell
> $$
>
> **Check**: $\text{AR}\to\infty$ gives $C_L=C_\ell$, the infinite wing we started with.

> [!derivation]+ Induced drag
>
> Divide the two force components to get $F_{D_i}=F_L\tan\alpha_i$. Since $\alpha_i$ is small, $\tan\alpha_i\approx\alpha_i$:
>
> $$
> F_{D_i}\approx F_L\,\alpha_i=\frac12\rho v_\infty^2A_W\underbrace{C_L\alpha_i}_{C_{D_i}}
> $$
>
> Substitute $\alpha_i$ to get the **induced drag coefficient**:
>
> $$
> C_{D_i}\approx\frac{C_L^2}{\pi\text{AR}}
> $$

> [!key] Finite wing corrections
>
> For $\text{AR}>5$ and attached flow:
>
> $$
> C_L\approx\left(\frac{\text{AR}}{\text{AR}+2}\right)C_\ell,\qquad
> C_{D_i}\approx\frac{C_L^2}{\pi\text{AR}}
> $$
>
> where $C_\ell$ is the lift coefficient of an infinite wing with the same airfoil and angle. The force is $F_{D_i}=\frac12\rho v_\infty^2A_WC_{D_i}$.

- Both corrections shrink as the aspect ratio grows. With $\text{AR}=7.5$, the wing keeps 79% of the infinite wing's lift, and with $\text{AR}=20$, it keeps 91%. This is why gliders have long, slender wings.
- Induced drag grows with $C_L^2$, so it's worst when flying slowly at a high angle.

> [!warning] Don't add $C_{D_i}$ and $C_D$ directly
>
> $C_{D_i}$ goes with the wing area $A_W$, while $C_D$ goes with the frontal area $A_F$. Add the forces instead.

> [!example] Our drone in level flight
>
> At what angle does it fly, and how much induced drag does it have? Assume a thin symmetric airfoil.
>
> **Known**: $m=2$ kg, $A_W=0.3$ m², $\text{AR}=7.5$, $v_\infty=15$ m/s
>
> 1. **Lift coefficient**, from lift equals weight:
>
>     $$
>     C_L=\frac{2mg}{\rho v_\infty^2A_W}=\frac{2(2)(9.81)}{(1.225)(15)^2(0.3)}\approx0.475
>     $$
>
> 2. **Effective angle**, which an infinite wing would need:
>
>     $$
>     \alpha_e=\frac{C_L}{2\pi}=\frac{0.475}{2\pi}\approx0.0755\text{ rad}\approx4.3°
>     $$
>
> 3. **Induced angle**:
>
>     $$
>     \alpha_i=\frac{C_L}{\pi\text{AR}}=\frac{0.475}{\pi(7.5)}\approx0.0201\text{ rad}\approx1.2°
>     $$
>
> 4. **Geometric angle**:
>
>     $$
>     \alpha=\alpha_e+\alpha_i\approx5.5°
>     $$
>
> 5. **Induced drag**:
>
>     $$
>     F_{D_i}\approx F_L\,\alpha_i=(2)(9.81)(0.0201)\approx0.39\text{ N}
>     $$
>
> Downwash costs the drone an extra 1.2° of tilt and a drag of ~2% of its weight.

## Propeller thrust

Back to the original question: how does spin speed turn into force?

A blade is a wing, so the lift equation still applies. The difference is that <mark>every part of the blade moves at its own speed</mark>.

Assume that:

- The propeller has two identical blades and is hovering, so the air each blade meets comes only from its own rotation.
- It spins at a constant rate.
- The tip vortices and the air pulled down through the propeller are ignored.

The last assumption means that we go back to the simple airfoil, and don't use the finite wing corrections. Blades do have tips, so those losses exist. We'll see at the end what ignoring them costs.

### The blade element model

A point at a distance $r$ from the hub travels in a circle, so its speed is:

$$
v_\infty(r)=\Omega r
$$

where $\Omega$ is the rotational speed (rad/s). It's still called $v_\infty$ because it plays the same role as before: the speed of the wing relative to undisturbed air. But it's zero at the hub and highest at the tip, so there's no single value to use.

The solution is to <mark>cut the blade into slices so thin that the speed is constant across each one</mark>. This is called the **blade element model**.

A slice of width $dr$ has an area of $c(r)\,dr$, where $c(r)$ is the chord at that radius. Its lift is:

$$
dF_L=\frac12\rho\,v_\infty(r)^2\,C_L(r)\,c(r)\,dr
$$

It also has a drag $dF_D$, which we'll need for the torque later.

Figure 10 shows where this slice is on the propeller (10a, top), and its cross-section (10b, bottom). $R$ is the length of a blade, and $F_T$ is the total force that we're looking for.

![Propeller seen from above with a thin blade element at radius r, and the cross-section of that element with lift and drag](figures/aerodynamics/propeller_blade_element.png)

***Figure 10.** Each slice is a small airfoil with its own speed, chord, lift, and drag.*

### Adding up the slices

The **total thrust force** $F_T$ is <mark>the lift from every slice of both blades</mark>.

> [!derivation]+ Total thrust
>
> Integrate along one blade, from the hub ($r=0$) to the tip ($r=R$), and double it:
>
> $$
> F_T=2\int_0^R dF_L
> $$
>
> Substitute $dF_L$ and $v_\infty(r)=\Omega r$:
>
> $$
> F_T=2\int_0^R\frac12\rho\,(\Omega r)^2\,C_L(r)\,c(r)\,dr
> $$
>
> Move everything that doesn't depend on $r$ out of the integral:
>
> $$
> F_T=\frac12\rho\,\Omega^2\underbrace{\left(2\int_0^R r^2c(r)\,C_L(r)\,dr\right)}_{K}
> $$
>
> $K$ only depends on the blade's shape and angle, so it's a fixed number for a given propeller. The density $\rho$ is also approximately constant, so combine them into one **thrust coefficient**, $C_T=\frac12\rho K$.

> [!key] Propeller thrust
>
> For a hovering propeller:
>
> $$
> \color{red}
> F_T=C_T\,\Omega^2
> $$
>
> where $C_T=\frac12\rho K$ is the thrust coefficient (N·s²) and $\Omega$ is the rotational speed (rad/s).

This is the link we were looking for. <mark>All of the aerodynamics is now inside one constant</mark>, and spinning twice as fast gives four times the thrust.

> [!warning] $C_T$ isn't the same kind of number as $C_L$
>
> Both are called coefficients. But $C_L$ has no units, and only describes the shape and angle. $C_T$ also contains the blade's size and the air density, so it has units (N·s²).
>
> This means that $C_T$ can't be reused for a larger propeller, or at a high altitude. Some books define a thrust coefficient without units, so check the definition before using a value from elsewhere.

> [!intuition] The tips do most of the work
>
> Thrust grows with $r^2$ along the blade. If $c$ and $C_L$ were constant, the outer half would produce $1-\left(\frac12\right)^3\approx88\%$ of it.

## Drag moment

Every slice also produces drag. The two blades move in opposite directions, so this has two effects:

- **Forces cancel**: the drag forces on the two blades point in opposite directions too. The **total drag** is $F_D=0$.
- **Torques add up**: <mark>both drag forces try to turn the propeller against its rotation</mark>.

A slice at radius $r$ contributes a torque of $d\tau=r\,dF_D$. The sum over all slices is the **total drag moment**, $\tau$. “Moment” is just another word for torque.

Figure 11 shows one slice on each blade, at the same radius. Compare the directions of the two $dF_D$ arrows, then the direction of $d\tau$ with the rotation $\Omega$.

![Two opposite blade elements with drag forces in opposite directions, which cancel as forces but both create a torque against the rotation](figures/aerodynamics/propeller_torque.png)

***Figure 11.** The drag forces cancel out, but their torques add up.*

> [!derivation]+ Total drag moment
>
> The steps are the same as for thrust, with $C_D$ instead of $C_L$ and one more factor of $r$ from the torque:
>
> $$
> \begin{aligned}
> \tau&=2\int_0^R r\,dF_D\\
> &=2\int_0^R r\cdot\frac12\rho\,(\Omega r)^2\,C_D(r)\,c(r)\,dr\\
> &=\frac12\rho\,\Omega^2\underbrace{\left(2\int_0^R r^3c(r)\,C_D(r)\,dr\right)}_{K_\tau}
> \end{aligned}
> $$
>
> <span style="color:green">**Recall** that $F_T=\frac12\rho\,\Omega^2K$.</span> Divide $\tau$ by this, and $\frac12\rho\,\Omega^2$ cancels out:
>
> $$
> \frac{\tau}{F_T}=\frac{K_\tau}{K}
> $$

> [!warning] Don't integrate from $-R$ to $R$
>
> The lecture integrates $-r^3C_D(r)c(r)$ from $-R$ to $R$. The two blades then cancel, which would mean no drag moment at all.
>
> The drag's direction also flips between blades, so the contributions have to be added, as above.

> [!key] Thrust and drag moment
>
> For a hovering propeller:
>
> $$
> \color{red}
> \tau=\gamma F_T,\qquad \gamma=\frac{K_\tau}{K}
> $$
>
> where $\gamma$ is a constant of the propeller's shape (m).

<mark>A propeller can't produce thrust without a proportional drag moment</mark>. The motor has to work against it, which brings us to the power.

## Power required for hover

At a constant spin speed, the motor's torque balances the drag moment. The mechanical power at the shaft is <mark>torque times rotational speed</mark>. We'll write it as $P_{shaft}$, because $P$ is already the pressure.

> [!derivation]+ Power from thrust
>
> Substitute $\tau=\gamma F_T$, then $F_T=C_T\Omega^2$:
>
> $$
> \begin{aligned}
> P_{shaft}&=\Omega\tau\\
> &=\Omega\,\gamma F_T\\
> &=\gamma\,C_T\,\Omega^3
> \end{aligned}
> $$
>
> When hovering, we know the thrust rather than the speed. Solve $F_T=C_T\Omega^2$ for $\Omega=\sqrt{F_T/C_T}$, and substitute it into the second line:
>
> $$
> P_{shaft}=\gamma F_T\sqrt{\frac{F_T}{C_T}}=\frac{\gamma}{\sqrt{C_T}}\,F_T^{3/2}
> $$

> [!key] Power required for hover
>
> $$
> \color{red}
> P_{shaft}=\gamma\,C_T\,\Omega^3=\frac{\gamma}{\sqrt{C_T}}\,F_T^{3/2}
> $$
>
> In other words, $P_{shaft}\propto\Omega^3\propto F_T^{3/2}$.

Power grows faster than thrust: <mark>**twice the weight takes $2^{3/2}\approx2.8$ times the power**</mark>.

> [!example] A hovering quadcopter
>
> How fast do the propellers of our 1.5 kg quadcopter spin, and how much power does it need?
>
> **Known** (each blade has the same shape along its length): $R=0.12$ m, $c=0.02$ m, $C_L=0.7$, $C_D=0.1$
>
> 1. **Propeller constants**. Only the powers of $r$ are left to integrate:
>
>     $$
>     \begin{aligned}
>     K&=2cC_L\frac{R^3}{3}=2(0.02)(0.7)\frac{(0.12)^3}{3}\approx1.61\times10^{-5}\text{ m}^4\\
>     K_\tau&=2cC_D\frac{R^4}{4}=2(0.02)(0.1)\frac{(0.12)^4}{4}\approx2.07\times10^{-7}\text{ m}^5
>     \end{aligned}
>     $$
>
>     $$
>     C_T=\frac12\rho K\approx9.88\times10^{-6}\text{ N·s}^2,\qquad
>     \gamma=\frac{K_\tau}{K}\approx0.0129\text{ m}
>     $$
>
> 2. **Thrust per propeller**, with the weight shared by four:
>
>     $$
>     F_T=\frac{mg}{4}=\frac{(1.5)(9.81)}{4}\approx3.68\text{ N}
>     $$
>
> 3. **Rotational speed**, ~5,800 RPM:
>
>     $$
>     \Omega=\sqrt{\frac{F_T}{C_T}}=\sqrt{\frac{3.68}{9.88\times10^{-6}}}\approx610\text{ rad/s}
>     $$
>
> 4. **Drag moment and power**:
>
>     $$
>     \tau=\gamma F_T\approx0.047\text{ N·m},\qquad
>     P_{shaft}=\Omega\tau\approx29\text{ W}
>     $$
>
> The four propellers need ~115 W in total. A 0.5 kg payload makes it 1.33 times heavier, but takes $1.33^{3/2}\approx1.54$ times the power.

> [!warning] Real propellers need more power
>
> We ignored the tip vortices and the air pulled through the propeller. This is why $C_T$ and $\gamma$ are usually measured experimentally.

## Summary

| Result | Equation | Holds when |
| --- | --- | --- |
| **Lift and drag** | $\color{red}F_L=\frac12\rho v_\infty^2A_WC_L,\ F_D=\frac12\rho v_\infty^2A_FC_D$ | $C_L$ and $C_D$ match the flow conditions |
| Terminal velocity | $v_T=\sqrt{2mg/(\rho A_FC_D)}$ | Drag equals weight |
| **Bernoulli's equation** | $\color{red}P+\frac12\rho v^2+\rho gh=\text{constant}$ | Steady, incompressible, inviscid flow along a streamline |
| Continuity equation | $A\cdot v=\text{constant}$ | Steady, incompressible flow along a streamtube |
| **Flat plate** | $\color{red}C_L=2\pi\alpha$ | Thin, attached, inviscid, incompressible, small $\alpha$ in radians |
| Lift curve | $C_L\approx C_{L_0}+C_{L_\alpha}\alpha$ | Well below $C_{L,max}$ |
| Stall speed | $v_{stall}=\sqrt{2mg/(\rho A_WC_{L,max})}$ | Level flight |
| Finite wing lift | $C_L\approx\left(\frac{\text{AR}}{\text{AR}+2}\right)C_\ell$ | $\text{AR}>5$, attached flow |
| Induced drag | $C_{D_i}\approx\frac{C_L^2}{\pi\text{AR}}$ | $\text{AR}>5$, attached flow |
| **Propeller thrust** | $\color{red}F_T=C_T\Omega^2$ | Hovering, constant air density |
| **Drag moment** | $\color{red}\tau=\gamma F_T$ | Hovering |
| **Hover power** | $\color{red}P_{shaft}=\gamma C_T\Omega^3\propto F_T^{3/2}$ | Hovering, constant $\Omega$ |

Back to the question from the beginning: <mark>**to get a certain force, spin the propeller at $\Omega=\sqrt{F_T/C_T}$**</mark>. This only holds while hovering.

Once the quadcopter moves, each blade meets the air at a different speed depending on whether it's moving with or against the direction of travel. $C_T$ and $\gamma$ are then no longer exactly constant.

## Differences from the lecture

| Topic | Lecture | This note |
| --- | --- | --- |
| Lift against speed | Grows “exponentially” | Grows quadratically ($v_\infty^2$) |
| Drag on a falling object | $F_D\propto v_\infty$ | $F_D\propto v_\infty^2$, from the drag equation |
| $v$ and $P$ | “Inversely proportional” | One falls as the other rises, but it's $P+\frac12\rho v^2$ that stays constant, not their product |
| Faster air above a wing | The top is a longer path | Streamtubes narrow above the wing |
| Lift from $\Delta P$ | Also multiplied by $C_L$ | No $C_L$, since $v_{top}$ and $v_{bottom}$ already include the wing's shape |
| $c(r)$ | Called the camber | It's the chord, as in the lecture's own figure |
| Thrust integral | From $-R$ to $R$ | $2\int_0^R$, which gives the same result |
| Drag moment | $d\tau=-r\,dF_D$, integrated from $-R$ to $R$ (gives zero) | $2\int_0^R r\,dF_D$. The minus sign only showed the direction, so $\tau$ is a size here. |
| $\gamma$ | $K_T/K$ (typo) | $K_\tau/K$ |
| Hover power | $P\approx\Omega^3\approx F_T^{3/2}$ | $\propto$ instead of $\approx$, and written $P_{shaft}$ since $P$ is the pressure |
