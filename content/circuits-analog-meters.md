@title: How analog circuit meters work
@subtitle: Optional reading on galvanometers, ammeter shunts, and voltmeter resistors.

# How analog circuit meters work

## 1 Galvanometer
### Turn a small current into a pointer reading
This optional companion covers pages 14–15 of the handout. Start with the ideas of current, voltage, resistance, and series and parallel connections from Circuits Notes. The main notes cover everything you need to connect and use the meters in a Physics 11 circuit.

A **galvanometer** detects small currents. Current through a coil makes the coil an electromagnet. Its magnetic field interacts with the field of a permanent magnet, so the coil turns. A pointer attached to the coil moves across a scale. The instrument maker calibrates the scale so the pointer position represents current, or voltage when the coil is part of a voltmeter.

CIRCUIT_FIGURE_GALVANOMETER

## 2 Ammeter
### Give most of the current a path around the coil
An analog **ammeter** combines a galvanometer with a very low resistance **shunt** connected in parallel with the coil. Both branches have the same voltage across them. The shunt’s lower resistance means it carries most of the current and the coil carries only a small portion. This lets the pointer indicate the larger total current without going beyond its range.

Connect the complete ammeter in series with the circuit branch whose current you want to measure. The complete meter has low resistance, which keeps its effect on the measured current small.

CIRCUIT_FIGURE_SHUNT

## 3 Voltmeter
### Limit the current through the coil
An analog **voltmeter** puts a high resistance in series with the galvanometer. For a given voltage across the complete meter, the large total resistance limits the coil current. The pointer scale is calibrated in volts.

Connect the complete voltmeter in parallel across the points you want to compare. Its high resistance means little current diverts through the meter. Most current stays in the original circuit path.

CIRCUIT_FIGURE_MULTIPLIER
