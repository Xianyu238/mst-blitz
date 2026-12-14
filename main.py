import os, glob, gc

gc.disable()
inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
p = glob.glob(inp + '/*')[0]

it = map(int, open(p, 'rb').read().split())
n = next(it)
next(it)  # m

# Packed-edge Kruskal: key = w<<32 | u<<16 | v (u, v < 50000 < 2^16,
# w < 2^62), so one integer sort orders edges by weight.
edges = sorted((w << 32) | (u << 16) | v for u, v, w in zip(it, it, it) if u != v)

par = list(range(n))
sz = [1] * n
total = 0
cnt = 0
need = n - 1
for x in edges:
    u = x >> 16 & 65535
    v = x & 65535
    while par[u] != u:
        par[u] = par[par[u]]
        u = par[u]
    while par[v] != v:
        par[v] = par[par[v]]
        v = par[v]
    if u != v:
        if sz[u] < sz[v]:
            u, v = v, u
        par[v] = u
        sz[u] += sz[v]
        total += x >> 32
        cnt += 1
        if cnt == need:
            break

name = os.path.basename(p)
if name.endswith('.in'):
    name = name[:-3]
with open(os.path.join(out, name + '.out'), 'w') as f:
    f.write(str(total if cnt == need else -1) + '\n')
