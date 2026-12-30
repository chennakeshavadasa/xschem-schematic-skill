# Runs that are long, difficult or easy to misread

What cost days on a real chip, in the order in which it hurts. The statements about ngspice were measured with version 47; `tests/test_simulation.py` of the repository looks at them again. What is marked "practice" is advice, not a
measurement.

## Values that look right and are not

| You read | It is wrong because | Do this |
|---|---|---|
| a power at rest of some nW that hardly changes with the corner | ngspice puts `gmin`, 1e-12 S, across every junction: one reverse-biased diode at 1 V takes 1 pA, a thousand of them 1 nA | `option gmin=1e-15 abstol=1e-16` before the `op`, back to `1e-12` after it. The same diode then takes 1 fA |
| a power at rest far too large | an input of the bench floats and its gate stands in the middle | every input of a cell gets a source, also the ones that "do not matter" |
| the working point of a source given as `dc 0.7 pwl(0 0 ...)` | `op` uses the dc value, `tran` begins with the first point of the pwl: two different starts in one bench | give the dc value only when the two must differ. Without it both take the first point |
| a latch that is neither high nor low | `op` finds the middle, the point where both inverters balance. It is a solution, but no chip stays there | begin with the block off and reset it, as the chip does |
| a net called `gnd` inside a cell | `gnd` is node 0 everywhere, also as a pin of a `.subckt`: whatever is joined there from outside stays without current | call the pin `vss`, `low` or `sub`, never `gnd` |
| a noise total that is missing | after `noise` the current plot holds the totals (`onoise_total`), the plot before it the spectrum | `setplot previous`, then `onoise_spectrum`, `inoise_spectrum` |
| a trim code that is one too low at some conditions | the bench makes its bits with `floor(v(k)/4)`, and the solver finds 6.999999 for 7. It happens when the first way to the operating point fails and ngspice starts again from 0 V | `floor((v(k)+0.5)/4)`: a whole number plus a half never stands on a border. Let the program read the bits back and compare them with the code it asked for |
| a block without current, no error | the bench holds a self-biased core (constant gm, bandgap) without its start-up circuit, and the solver took the state without current. `.nodeset` does not always help: the fallback of the solver forgets it | a small start current into the core's line, or its lines held at solved values for the first nanosecond. The program looks at the bias current before it measures anything |
| a test that passes | it did not find the simulator, compared nothing and found no difference | a test that ran nothing fails. Try every new test once on the broken version: it has to say so |
| a peak current out of one time step | it depends on the step the solver chose | the mean over a stated time; the charge |
| a worst value that is the best one | a table of the largest values hides a quantity for which small is bad | write for every quantity whether large or small is bad, and keep both ends |

Inner values: `i(v.x1.vm)` is the current of the source `Vm` inside `X1`, `e.x1.e1#branch` that of a controlled source, `v(x1.k)` the voltage of an inner net. `alter v.x1.vk dc = 1.5` changes a source inside a cell.

## A run that does not start or stops (practice)

Change one thing at a time, in this order, and let the record say which try gave the number. Never take a looser one in silence.

1. The same again with `.nodeset` values from a neighbouring condition. A `.nodeset` helps the solver; an `.ic` forces a state and hides a circuit that never starts.
2. `gshunt=1e-14`, then `1e-12`: a tiny conductance from every node to ground. Compare one condition that works with and without it.
3. A smaller largest step; `itl4=40`.
4. A time limit for every try. A solver that hangs is a failure, too, and the next setting often needs a second.

Repair with the values that the program really uses: a setting that rescues the middle code of a converter can fail at the code that was searched.

## A circuit that measures time

A delay line or a ring is read at a crossing between two steps of the solver, so its error is a part of the step. Where picoseconds count, limit the step to a hundredth of what you measure, at least while the timer runs, and halve it once: the
number must stay. The first and the last turn of a ring are not normal ones.

## Runs that take hours (practice)

- **Keep every finished condition at once**, in a file named after the text that made it: netlist, bench, models' version, and the program's code that measures. A broken run goes on where it stopped, and results can be moved between machines. No
  folder names in this text. `xsch.py simulate` does so in `simulations/cache`.
- A program that writes only at its end loses everything when the machine restarts. Write after each condition.
- What runs in parallel must not write the same file. Two runs that build the same helper file at the same moment break each other: give the temporary file a name of its own, then rename it.
- One short run of each kind before the long one: the first and the last line of the program, the table, the file it writes. Most long runs that are lost die in the last line.
- Ending a program leaves its simulators running. Look for them.
- "It was started" is not "it runs": look at the running processes and at the first line of the log.

## Slow nodes

A bias line with a large capacitor moves in microseconds, a clock edge in picoseconds. A solver that skips quiet devices, or loose tolerances, can freeze such a line, and nothing complains. Run the bias part alone with ten times finer tolerances,
compare the line at the end, and only then believe the long run.

## Starting up

- Ramp the supply at several speeds, from every rest point you can force. A bias circuit has a second one without current; an operating point alone may land there or not.
- To find rest points, force the node with a source, sweep it, and read the current: every place where it crosses zero with the right slope is one.
- Every corner, and random devices.

## Limits

- Every limit holds at every corner. A miss is repaired in the circuit; a limit is not moved to fit it.
- A miss of a percent of the limit is a question for the owner of the specification, not a reason for a new circuit: show it, and ask.
- The load of a cell in its bench is the next real cell, and its source the one before.
