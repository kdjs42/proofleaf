from math import fsum

def moving_mean(x, m):
    if not 1 <= m <= len(x):
        raise ValueError("invalid window length")

    total = fsum(x[:m])
    out = [total / m]
    for n in range(m, len(x)):
        total -= x[n - m]  # 移出最早的样本
        total += x[n]      # 加入当前样本
        out.append(total / m)
    return out
