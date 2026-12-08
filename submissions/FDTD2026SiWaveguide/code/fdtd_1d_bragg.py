"""
1D Yee-Grid FDTD Simulation of a 6-Pair Si/SiO2 Distributed Bragg Reflector (DBR)
Centered at lambda_0 = 1550 nm (zero external dependencies).
"""
import csv
import math
from pathlib import Path

C0 = 299792458.0
LAMBDA0 = 1550e-9
DZ = 10e-9
SC = 0.99
DT = SC * DZ / C0

N_SI = 3.48
N_SIO2 = 1.44
D_SI = round((LAMBDA0 / (4 * N_SI)) / DZ)
D_SIO2 = round((LAMBDA0 / (4 * N_SIO2)) / DZ)

NZ = 800
NSTEPS = 4500
SRC_POS = 120
TRANS_POS = 680

eps_r = [1.0] * NZ
z_cursor = 260
for _ in range(6):
    for idx in range(z_cursor, z_cursor + D_SI):
        eps_r[idx] = N_SI ** 2
    z_cursor += D_SI
    for idx in range(z_cursor, z_cursor + D_SIO2):
        eps_r[idx] = N_SIO2 ** 2
    z_cursor += D_SIO2

def run_fdtd(permittivity):
    ex = [0.0] * NZ
    hy = [0.0] * (NZ - 1)
    ex_left_prev = 0.0
    ex_right_prev = 0.0
    mur_coeff = (SC - 1.0) / (SC + 1.0)

    t0 = 400.0
    spread = 110.0
    omega0 = 2.0 * math.pi * C0 / LAMBDA0
    transmitted_energy = 0.0

    for n in range(NSTEPS):
        for k in range(NZ - 1):
            hy[k] += SC * (ex[k + 1] - ex[k])

        ex_left_old = ex[1]
        ex_right_old = ex[NZ - 2]

        for k in range(1, NZ - 1):
            ex[k] += (SC / permittivity[k]) * (hy[k] - hy[k - 1])

        pulse = math.exp(-0.5 * ((n - t0) / spread) ** 2) * math.sin(omega0 * n * DT)
        ex[SRC_POS] += pulse

        ex[0] = ex_left_prev + mur_coeff * (ex[1] - ex[0])
        ex[NZ - 1] = ex_right_prev + mur_coeff * (ex[NZ - 2] - ex[NZ - 1])
        ex_left_prev = ex_left_old
        ex_right_prev = ex_right_old

        transmitted_energy += ex[TRANS_POS] ** 2

    return transmitted_energy

if __name__ == "__main__":
    ref_energy = run_fdtd([1.0] * NZ)
    dbr_energy = run_fdtd(eps_r)
    broadband_transmittance = dbr_energy / ref_energy
    broadband_reflectance = 1.0 - broadband_transmittance

    bench_path = Path(__file__).resolve().parent.parent / "data" / "bragg_reflectance_benchmark.csv"
    with bench_path.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    peak_row = max(rows, key=lambda r: float(r["reflectance_tmm"]))

    print(f"1D FDTD DBR Simulation Complete (dz={DZ*1e9:.0f} nm, steps={NSTEPS})")
    print(f"  FDTD pulse-integrated reflectance : {broadband_reflectance:.4f}")
    print(f"  TMM peak reflectance @ {peak_row['wavelength_nm']} nm : {float(peak_row['reflectance_tmm']):.4f}")
