import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Integrate a harmonic oscillator state with one classical RK4 step.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
