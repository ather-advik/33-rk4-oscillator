from __future__ import annotations

def solve(x,v,dt,omega):
    if dt<=0 or omega<=0: raise ValueError("dt and omega must be positive")
    def f(a,b): return b,-omega*omega*a
    k1=f(x,v); k2=f(x+dt*k1[0]/2,v+dt*k1[1]/2); k3=f(x+dt*k2[0]/2,v+dt*k2[1]/2); k4=f(x+dt*k3[0],v+dt*k3[1])
    return x+dt*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6, v+dt*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6
