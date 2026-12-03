"""Survival curves of the charged quirk versus accumulated proper time, with Kaplan-Meier errors, for several scenarios.
usage: hazard_plot.py out.png label:ctau_mm:file.root [...]   (quirk mass 500 GeV; q_tauH = exact constant-force proper time)"""
import sys
import numpy as np
import uproot
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def km(u, d):
    o = np.argsort(u); u, d = u[o], d[o]; n = len(u); S = 1.0; var = 0.0; S_, E_ = [], []
    for i in range(n):
        r = n - i
        if d[i]:
            S *= 1 - 1 / r
            var += 1 / (r * max(r - 1, 1))
        S_.append(S); E_.append(S * np.sqrt(var))
    return u, np.array(S_), np.array(E_)


fig, (ax, ar) = plt.subplots(2, 1, figsize=(6.4, 6.2), sharex=True, gridspec_kw={'height_ratios': [3, 1.4]})
x = np.linspace(0, 4, 200); ax.plot(x, np.exp(-x), 'k', lw=1.2, label=r'$e^{-\Delta\tau/\tau_0}$')
for k, spec in enumerate(sys.argv[2:]):
    lab, ct, f = spec.split(':'); ct = float(ct)
    a = uproot.open(f)['events'].arrays(['q_dec', 'q_pdg', 'q_tauH', 'q_tauG'], library='np')
    sel = [(int(a['q_dec'][i][j]), a['q_tauH'][i][j], a['q_tauG'][i][j]) for i in range(len(a['q_dec'])) for j in range(len(a['q_dec'][i]))
           if abs(int(a['q_pdg'][i][j])) == 17]
    d, tH, tG = (np.array(c) for c in zip(*sel))
    for tau, ls in ((tH, '-'), (tG, ':')):
        u, S, E = km(tau / ct, d)
        if ls == '-':
            ax.plot(u, S, ls, color=f'C{k}', lw=1.4, label=lab)
            ar.plot(u, S - np.exp(-u), '-', color=f'C{k}', lw=1)
            ar.fill_between(u, S - np.exp(-u) - E, S - np.exp(-u) + E, color=f'C{k}', alpha=0.15, lw=0)
        else:
            ax.plot(u, S, ls, color=f'C{k}', lw=1)
ax.set_yscale('log'); ax.set_ylim(2e-3, 1.05); ax.set_ylabel('survival probability')
ax.legend(fontsize=8, title='solid: exact proper time; dotted: Geant4 bookkeeping', title_fontsize=7)
ar.axhline(0, color='k', lw=0.8); ar.set_ylim(-0.06, 0.06); ar.set_xlim(0, 4)
ar.set_xlabel(r'accumulated proper time $\Delta\tau/\tau_0$ while charged'); ar.set_ylabel(r'$S_{\rm KM}-e^{-\Delta\tau/\tau_0}$')
fig.tight_layout(); fig.savefig(sys.argv[1], dpi=160)
