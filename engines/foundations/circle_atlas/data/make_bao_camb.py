import json, numpy as np, camb
pars = camb.set_params(H0=67.32, ombh2=0.022383, omch2=0.12011, ns=0.96605, As=2.1e-9, mnu=0.06, tau=0.0544, WantTransfer=True, kmax=5.0, redshifts=[0.0])
res = camb.get_results(pars); der = res.get_derived_params(); rd = der['rdrag']
h = pars.H0/100
kh, z, pk = res.get_matter_power_spectrum(minkh=1e-4, maxkh=3.0, npoints=20000)
k = kh*h; P = pk[0]/h**3
# xi(r) = 1/(2 pi^2) int k^2 P(k) sin(kr)/(kr) exp(-(k/kc)^2) dk ; Gaussian cutoff only removes ringing at k>>0.2/Mpc
kc = 1.0
def xi(r):
    f = k**2*P*np.sinc(k*r/np.pi)*np.exp(-(k/kc)**2)
    return np.trapezoid(f, k)/(2*np.pi**2)
r = np.arange(60, 220, 0.5)
x = np.array([xi(v) for v in r])
rr2 = r**2*x
m = (r>100)&(r<200)
i = np.argmax(rr2[m]); rpk = r[m][i]
# refine with parabola
j = np.where(m)[0][i]; a = np.polyfit(r[j-6:j+7], rr2[j-6:j+7], 2); rpk2 = -a[1]/(2*a[0])
print("rdrag", rd, "peak of r^2 xi", rpk, rpk2, "ratio", rpk2/rd)
json.dump({"camb_version": camb.__version__, "rdrag_Mpc": rd, "zdrag": der['zdrag'], "r2xi_peak_Mpc": float(rpk2), "peak_over_rdrag": float(rpk2/rd),
           "params": {"H0": 67.32, "ombh2": 0.022383, "omch2": 0.12011, "ns": 0.96605, "As": 2.1e-9, "mnu": 0.06}}, open("bao_camb.json","w"), indent=1)
