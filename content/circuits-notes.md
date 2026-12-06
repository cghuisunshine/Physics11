@title: Circuits Notes
@subtitle: Follow current through a circuit, calculate voltage drops, and check your answers with conservation of charge and energy.

# Circuits Notes

## 1 Voltage and current
### Follow the charge and the energy
**Voltage** is a difference in electric potential between two points. It tells you how much electric potential energy changes per unit charge. A battery raises the electric potential of conventional positive charge as it passes internally from the negative to the positive terminal. A resistor transfers electric energy to its surroundings, usually as thermal energy.

**Current** is the rate at which charge passes a point. In a steady circuit, charge that enters a component also leaves it at the same rate.

```
V = ΔE / q       1 V = 1 J/C
I = Δq / Δt     1 A = 1 C/s
```

Here V is potential difference, ΔE is the change in electric potential energy for charge q, and Δq is the charge passing a point in time Δt. Use joules (J), coulombs (C), and seconds (s).

In the external circuit, **conventional current** follows the direction a positive charge would move, from the positive terminal toward the negative terminal. Electrons in metal wires drift in the opposite direction. An open switch breaks the path, so steady current stops.

## 2 Resistance and Ohm’s law
### Predict the current through a resistor
For an **ohmic** resistor at constant temperature, doubling the voltage doubles the current. Its resistance R in ohms (Ω) is the slope of a voltage-versus-current graph. Put V on the vertical axis and I on the horizontal axis.

```
V = IR          R = V / I          1 Ω = 1 V/A
```

For a uniform wire, R = ρℓ/A. The material’s resistivity ρ has units Ω·m, the wire length ℓ is in metres, and the cross-sectional area A is in m². A longer wire has more resistance. A wider wire of the same material and length has less resistance.

### Example · Current through a 5.0 Ω resistor
A 5.0 Ω resistor has 1.5 V across it. Find the current through the resistor.

**Worked answer**

Use Ohm’s law for the resistor itself. I = V/R = (1.5 V)/(5.0 Ω) = **0.30 A**. Check that (0.30 A)(5.0 Ω) gives 1.5 V.

## 3 Electric power
### Compare rates of energy transfer
Electric power P measures energy transferred each second in watts (W). Each coulomb transfers energy according to V, and I tells you how many coulombs pass each second.

```
P = IV                        1 W = 1 J/s
For a resistor: P = I²R = V²/R
At constant power: E = PΔt
```

Use the voltage across and current through the **same component**. For identical bulbs treated as resistive loads, more power generally means a brighter bulb.

### Quick check · Compare two power expressions
Use both current and voltage to find the power dissipated by the 5.0 Ω resistor in the previous example.

**Worked answer**

P = IV = (0.30 A)(1.5 V) = **0.45 W**. Using P = I²R gives (0.30 A)²(5.0 Ω) = 0.45 W as well. In 10 s at this steady power it transfers 4.5 J.

## 4 Circuit symbols and instruments
### Read a schematic by following the connections
A cell’s long line is its positive terminal. A zigzag represents a resistor, a circle with a filament represents a bulb, and a gap with a lever represents a switch. Lines represent wires. A filled dot marks a junction where wires connect. The shape of a circuit on paper can change while its connections stay the same.

CIRCUIT_FIGURE_SYMBOLS

### Choose the right meter connection
An **ammeter** reads the current through a path, so insert it **in series** by opening that path and placing the meter in the gap. Its low resistance minimizes the change to the current. A **voltmeter** reads the potential difference between two points, so connect it **in parallel** across those points. Its high resistance keeps its own current small. Use teacher-approved low-voltage circuits for measurements.

CIRCUIT_FIGURE_METERS

## 5 Series and parallel circuits
### Look for shared current or shared endpoints
Components are in **series** when the same current must pass through them along one unbranched path. The voltage drops add. Components are in **parallel** when both ends connect to the same pair of junctions. They share a voltage, and the branch currents add.

```
Series:     I = I₁ = I₂           V = V₁ + V₂     R_eq = R₁ + R₂
Parallel:   I = I₁ + I₂           V = V₁ = V₂     1/R_eq = 1/R₁ + 1/R₂
```

R_eq is the resistance of a single resistor that draws the same total current at the same voltage. Two positive resistances in parallel give an equivalent resistance below either individual resistance. Adding another parallel branch lowers that resistance. At fixed source voltage, the total current increases.

### Example · Current in one parallel branch
A 10 V ideal source feeds a 3 Ω resistor and a 5 Ω resistor in parallel. Find the current through the 5 Ω resistor.

CIRCUIT_FIGURE_PARALLEL

**Worked answer**

The 5 Ω branch connects across the source, so its voltage is 10 V. I₅ = (10 V)/(5 Ω) = **2 A**. The 3 Ω branch draws its own current separately.

### Example · A missing series resistance
An ideal 12 V source drives 0.30 A through three resistors in series. Two are 12 Ω and 18 Ω. Find R₃.

**Worked answer**

The full loop has R_eq = (12 V)/(0.30 A) = 40 Ω. So R₃ = 40 Ω − 12 Ω − 18 Ω = **10 Ω**. The three resistances add to 40 Ω and carry the same 0.30 A.

## 6 Combination circuits
### Simplify, solve, then expand
1. Trace the nodes and identify resistors in series or parallel.
2. Replace one group at a time with its equivalent resistance and find the total current.
3. Undo the replacements. A series group shares its current. A parallel group shares its voltage. Use V = IR to find the other quantities.

### Example · The 20 V circuit
An ideal 20 V source feeds an 8 Ω resistor in series with a parallel pair of 6 Ω and 18 Ω. Find the current through each resistor.

CIRCUIT_FIGURE_MIXED

**Worked answer**

The 6 Ω and 18 Ω resistors share both endpoints. Reduce them first, then add the 8 Ω series resistor.

```
R_parallel = 1 / (1/(6 Ω) + 1/(18 Ω)) = 4.5 Ω
R_eq = 8 Ω + 4.5 Ω = 12.5 Ω
I₈ = I_total = (20 V)/(12.5 Ω) = 1.6 A
V_parallel = (1.6 A)(4.5 Ω) = 7.2 V
I₆ = (7.2 V)/(6 Ω) = 1.2 A
I₁₈ = (7.2 V)/(18 Ω) = 0.40 A
```

Check the split: 1.2 A + 0.40 A = 1.6 A. Check the loop: the 8 Ω resistor drops 12.8 V, and the parallel group drops 7.2 V. Together they account for 20 V.

## 7 Kirchhoff’s junction and loop rules
### Write one equation for each independent constraint
The **junction rule** follows from charge conservation. For steady currents, the sum entering a junction equals the sum leaving. The **loop rule** follows from energy conservation. Add the signed voltage changes around a closed loop and the result is zero.

```
ΣI_in = ΣI_out
ΣΔV = 0 around a closed loop
```

Choose current arrows and a direction around each loop. Crossing a source from − to + gives +ε. Crossing a resistor along the assumed current gives −IR. Reverse either traversal to reverse its sign. A negative solved current means its actual direction is opposite your initial arrow.

### Example · Solve the same 20 V circuit with Kirchhoff’s rules
Use the 8 Ω resistor and the 6 Ω and 18 Ω branches in the preceding diagram. Let I₈ enter the junction and I₆ and I₁₈ leave it. Traverse each loop from the source’s negative terminal through the source, then along the 8 Ω resistor and one branch.

**Worked answer**

The junction gives I₈ = I₆ + I₁₈. The loops give 20 V − (8 Ω)I₈ − (6 Ω)I₆ = 0 and 20 V − (8 Ω)I₈ − (18 Ω)I₁₈ = 0. Since both branch drops equal 20 V − (8 Ω)I₈, (6 Ω)I₆ = (18 Ω)I₁₈ and I₆ = 3I₁₈.

Then I₈ = 4I₁₈. Substituting into the 18 Ω loop gives 20 V = (32 Ω + 18 Ω)I₁₈. So **I₁₈ = 0.40 A, I₆ = 1.2 A, and I₈ = 1.6 A**, agreeing with the equivalent-resistance method.

## 8 EMF and terminal voltage
### Include the resistance inside the battery
Model a real battery as an ideal source of **emf** ε in series with an internal resistance r. The emf is energy supplied per coulomb, measured in volts. As the battery delivers current, some energy per coulomb is transferred inside the battery. The voltage available across its external terminals is lower by Ir.

```
Discharging battery: V_terminal = ε − Ir
With external resistance R_load: I = ε / (R_load + r)
```

Here ε and V_terminal are in volts, I in amperes, and both resistances in ohms. With the circuit open, I = 0 and V_terminal equals ε in this model.

### Example · Find the voltage available to the load
A battery has ε = 6.0 V and r = 0.50 Ω. It supplies two series loads of 2.0 Ω and 6.0 Ω. Find the terminal voltage.

CIRCUIT_FIGURE_BATTERY

**Worked answer**

The current passes through the internal resistance and both loads. The whole loop has R_eq = 0.50 Ω + 2.0 Ω + 6.0 Ω = 8.5 Ω. Use the emf for the whole loop and subtract the internal voltage drop.

```
I = (6.0 V)/(8.5 Ω) ≈ 0.706 A
V_terminal = 6.0 V − (0.706 A)(0.50 Ω)
           ≈ 5.647 V ≈ 5.6 V (two significant figures)
```

Check using the external load: (0.706 A)(8.0 Ω) ≈ 5.65 V. The handout’s page 13 shows 1.23 A and 5.4 V. Dividing the given emf by the stated 8.5 Ω total gives the corrected values above.
