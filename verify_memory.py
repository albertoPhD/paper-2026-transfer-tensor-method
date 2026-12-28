"""Independent check of the scalar transfer-tensor recurrence, in units g=1."""
from math import exp, sin, cos, sqrt


def coherence(t, y):
    """Underdamped resonant amplitude with c(0)=1 and c'(0)=0, y=kappa/(4g)."""
    if not 0 <= y < 1:
        raise ValueError('Underdamped case only')
    w = sqrt(1-y*y)
    return exp(-y*t)*(cos(w*t)+y*sin(w*t)/w)


def tensors(maps):
    result = []
    for n in range(1,len(maps)):
        result.append(maps[n]-sum(v*maps[n-j-1] for j,v in enumerate(result)))
    return result


def predict(weights, steps):
    c = [1.]
    for _ in range(steps):
        c.append(sum(v*c[-j-1] for j,v in enumerate(weights[:len(c)])))
    return c


if __name__ == '__main__':
    dt = .25
    for y in [.2,.5,.8]:
        truth = [coherence(i*dt,y) for i in range(161)]
        weights = tensors(truth[:81])
        for k in (1,8,32,80):
            approx = predict(weights[:k],160)
            err = max(abs(a-b) for a,b in zip(approx[81:],truth[81:]))
            print(f'y={y}  memory={k:2}  max future error={err:.4g}')
            if k == 80 and err > 1e-3:
                raise ValueError('Long-memory check failed')
