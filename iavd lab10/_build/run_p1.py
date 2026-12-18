import json, sys, time
sys.stdout.reconfigure(encoding='utf-8')
import matplotlib; matplotlib.use('Agg')
nb = json.load(open('ЛР10_завдання_студенту.ipynb', encoding='utf-8'))
src = lambda i: ''.join(nb['cells'][i]['source'])
g = {}
exec(src(2), g); exec(src(4), g)
exec(open('_build/p1_funcs.py', encoding='utf-8').read(), g)
exec(src(10), g)
exec(open('_build/p1_hurst.py', encoding='utf-8').read(), g)
exec(src(15), g)
g['STUDENT_NAME'] = 'x'; g['LIST_NUMBER'] = 10
exec(src(7), g)
exec(src(12), g)
exec(src(17), g)
exec("""
rng_sh = np.random.default_rng(V1['зерно'] + 1)
ALPHA_SHUF = [dfa_alpha(rng_sh.permutation(X))[0] for _ in range(20)]
""", g)
exec(src(20), g)
exec("""
ALPHA_SMALL = slope(NS, Fv, 8, 32)
ALPHA_LARGE = slope(NS, Fv, 256, 2048)
ACF_LAG, ACF_PEAK = acf_peak(X)
print('NS', NS); print('F', np.round(Fv,4)); print('RS', np.round(RSv,3))
for lo,hi in [(8,16),(16,32),(32,64),(64,128),(128,256),(256,512),(512,1024),(1024,2048),(8,64),(64,256),(128,2048)]:
    print(lo,hi, round(slope(NS,Fv,lo,hi),3), 'RS', round(slope(NS,RSv,lo,hi),3))
print('rs large', slope(NS,RSv,256,2048), 'rs small', slope(NS,RSv,8,32))
print('rho mean', rho.mean(), rho.min(), rho.max(), 'B mean', Bseries.mean(), 'max', Bseries.max(), 'fires', (Bseries>0).sum())
""", g)
exec(src(23).replace('plot_loglog', '(lambda *a, **k: None)'), g)
