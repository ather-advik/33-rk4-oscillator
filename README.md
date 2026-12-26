# rk4-oscillator

One classical fourth-order Runge–Kutta step for the undamped harmonic oscillator x″ + ω²x = 0.

## How it works

The state is position x and velocity v. Four derivative evaluations advance the state by dt; the function returns the new (x, v) pair.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m rk4_oscillator "{"x":1,"v":0,"dt":0.1,"omega":1}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This performs a single fixed step and does not estimate local error or choose a stable step size. Long simulations need convergence checks and a suitable integration method.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
