#!/usr/bin/env python3
"""
Numerical check of Corollary A.1 / equation (7) in Appendix A of
"Proteronomy ... v2.0": the finite ceiling Nc for the anticipatory-feedback model

    dN/dt = k N^p P(t, tc),   P = exp(-alpha / (tc - t)),   Omega = 0,

compared with the closed form
    I_inf = T exp(-alpha/T) - alpha E1(alpha/T),
    Nc    = [ (p-1) k (T - I_inf) ]^(-1/(p-1)),
    tc    = t0 + N0^(1-p) / ((p-1) k),  T = tc - t0.

Parameters (illustrative, dimensionless; the paper's toy model is not fitted to data):
    p = 2, k = 1, N0 = 1, t0 = 0  (so T = 1), alpha = 0.3.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import exp1

p, k, N0, t0, alpha = 2.0, 1.0, 1.0, 0.0, 0.3
beta = 1.0 / (p - 1.0)
T = N0 ** (1 - p) / ((p - 1) * k)
tc = t0 + T

I_inf = T * np.exp(-alpha / T) - alpha * exp1(alpha / T)
Nc_closed = ((p - 1) * k * (T - I_inf)) ** (-beta)

def P(t):
    return 0.0 if t >= tc else np.exp(-alpha / (tc - t))

sol = solve_ivp(lambda t, N: k * N ** p * P(t), (t0, tc), [N0],
                method="DOP853", rtol=1e-13, atol=1e-14)
Nc_num = sol.y[0, -1]

print(f"T = {T}, tc = {tc}")
print(f"I_inf (closed form) = {I_inf:.12f}")
print(f"Nc closed form (7)  = {Nc_closed:.12f}")
print(f"Nc numerical ODE    = {Nc_num:.12f}")
rel = abs(Nc_num - Nc_closed) / Nc_closed
print(f"relative difference = {rel:.3e}")
assert rel < 1e-10, "numerical integration disagrees with closed form (7)"
assert abs(Nc_closed - 1.883647916513) < 1e-11, "value quoted in Corollary A.1 changed"

# Limits
for a in (1e-6, 1e6):
    I = T * np.exp(-a / T) - a * exp1(a / T)
    Nc_a = ((p-1)*k*(T-I))**(-beta)
    print(f"alpha={a:g}: Nc = {Nc_a:.6g}")
    if a < 1:
        assert Nc_a > 1e4          # alpha -> 0: classical blow-up recovered
    else:
        assert abs(Nc_a - N0) < 1e-9  # alpha -> infinity: growth suppressed
print("All checks passed")
