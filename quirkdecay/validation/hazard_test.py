"""P0-A proper-time hazard test of the charged-quirk decay.
usage: hazard_test.py <ctau_mm> <M_GeV> <file.root> [more.root ...]

The quirksim ntuple stores, for every quirk, the proper time accumulated while it is charged (q_tauT: sum of dt/gamma with the
trapezoid of the step end points; q_tauH: exact for a constant force within each step; q_tauG: sum of ds/(beta gamma c) with beta gamma at the pre-step point, as Geant4 accumulates its
interaction lengths), in mm (c*tau), and q_dec = 1 if the charged quirk decayed.  Right-censored quirks (q_dec = 0: time limit, exit,
envelope, stopped) enter with their exposure.  For an exponential law with the stated c*tau0 the exposure-based estimator
c*tau_hat = sum(exposure)/D (D = decays) must equal c*tau0 within its error c*tau_hat/sqrt(D), and the Kaplan-Meier survival S(u) in
u = (accumulated proper time)/(c*tau0) must follow exp(-u)."""
import sys
import numpy as np
import uproot

ct0 = float(sys.argv[1])
cols = ['q_dec', 'q_pdg', 'q_tauT', 'q_tauG', 'q_reason', 'q_td', 'q_e0', 'q_tauH']
M_MEV = float(sys.argv[2]) * 1e3  # quirk mass in MeV (second argument), for the naive initial-gamma comparison
tau = {'T': [], 'G': [], 'N': [], 'H': []}; dec = []; reason = []
for f in sys.argv[3:]:
    a = uproot.open(f)['events'].arrays(cols, library='np')
    for i in range(len(a['q_dec'])):
        for j in range(len(a['q_dec'][i])):
            if abs(int(a['q_pdg'][i][j])) != 17:  # charged species only (the neutral partner has pdg 18)
                continue
            dec.append(int(a['q_dec'][i][j])); reason.append(int(a['q_reason'][i][j]))
            tau['T'].append(a['q_tauT'][i][j]); tau['G'].append(a['q_tauG'][i][j]); tau['H'].append(a['q_tauH'][i][j])
            # naive law: lab time over the initial gamma, c*t_lab/gamma0 (for decayed quirks; censored ones have no q_td)
            tau['N'].append(a['q_td'][i][j] * 299.792458 / (a['q_e0'][i][j] / M_MEV) if a['q_dec'][i][j] else a['q_tauT'][i][j])
dec = np.array(dec); reason = np.array(reason)
print(f'c*tau0 = {ct0} mm, {len(dec)} charged quirks, {dec.sum()} decayed, {(1 - dec).sum()} censored; censor reasons {dict(zip(*np.unique(reason[dec == 0], return_counts=True)))}')
for k, lab in (('T', 'dt/gamma trapezoid'), ('G', 'ds/(bg c) pre-step (Geant4 bookkeeping)'), ('H', 'exact constant-force step'), ('N', 'naive t_lab/gamma_initial')):
    t = np.array(tau[k]); D = dec.sum()
    est = t.sum() / D
    print(f'  [{k}] {lab}: c*tau_hat = {est:.3f} +- {est / np.sqrt(D):.3f} mm, ratio to c*tau0 = {est / ct0:.4f} +- {1 / np.sqrt(D):.4f};'
          f' pull {(est / ct0 - 1) * np.sqrt(D):+.2f} sigma')
    # Kaplan-Meier in u = tau/ctau0
    u = t / ct0; o = np.argsort(u); u, d = u[o], dec[o]
    n = len(u); S = 1.0; var = 0.0; at = {}
    grid = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0]; gi = 0
    for i in range(n):
        atrisk = n - i
        if d[i]:
            S *= 1 - 1 / atrisk
            if atrisk > 1:
                var += 1 / (atrisk * (atrisk - d[i]))
        while gi < len(grid) and (i + 1 == n or u[i + 1] > grid[gi]) and u[i] <= grid[gi] < (u[i + 1] if i + 1 < n else 1e99):
            at[grid[gi]] = (S, S * np.sqrt(var)); gi += 1
    line = '  KM S(u) - exp(-u): ' + '  '.join(f'u={g}: {at[g][0] - np.exp(-g):+.4f}+-{at[g][1]:.4f}' for g in grid if g in at)
    print(line)
