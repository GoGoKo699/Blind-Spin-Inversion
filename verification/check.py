"""The test constructs the window isometry explicitly and checks orthogonality to 10⁻¹⁰. Run from the repository root."""
import math
import numpy as np

def mapping(j, K):
    q = j - K
    V = np.zeros((12, int(2 * q + 1), int(2 * j + 1)))
    for m in np.arange(-j, j + 1):
        u = np.sign(m) * (np.sqrt(j) - np.sqrt(j - abs(m)))
        for a in [math.floor(u), math.floor(u) + 1]:
            w = math.cos(np.pi / 2 * (u - a))
            if abs(w) < 1e-12:
                continue
            s = 1 if a >= 0 else -1
            c = s * (j - max(0, np.sqrt(j) - abs(a)) ** 2)
            t = m + round(-2 * c) + s * (K + 4)
            assert -q <= t <= q, (t, c, m, u, a)
            V[6 * (a < 0) + a % 6, int(q + t), int(m + j)] = (-1) ** int(j + m) * w
    return V

def spin(j):
    z = np.arange(-j, j + 1)
    r = np.diag(np.sqrt((j - z[:-1]) * (j + z[:-1] + 1)), -1)
    return [(r + r.T) / 2, (r - r.T) / 2j, np.diag(z)]

def check(j, k):
    v = mapping(j, k)
    assert np.max(abs(np.einsum('abj,abk->jk', v, v) - np.eye(int(2 * j + 1)))) < 1e-10
    sums = 0
    for x, y in zip(spin(j - k), spin(j)):
        d = (x @ v + v @ y).reshape((-1, v.shape[-1]))
        sums = sums + d.conj().T @ d
    print(j, k, 'max sum D^2 / j =', np.linalg.eigvalsh(sums)[-1] / j)
if __name__ == '__main__':
    # At a square spin the pole hits exactly one window. For x polarization
    # a coherent state exercises the destructive interference in the ladder.
    v = mapping(144, 4)
    assert np.argmax(abs(v[:, :, -1]).sum(axis=0)) == 4
    coherent = np.sqrt(np.array([math.comb(288, i) / 2**288 for i in range(289)]))
    state = v @ coherent
    excess = 144 + np.sum(state * (state @ spin(140)[0]))
    assert 0 <= excess < 144
    for j in [40, 80.5, 160, 320.5]:
        check(j, 4)
