import numpy as np
import math
import matplotlib.pyplot as plt

# N: 점 개수, seed: 난수 시드 (재현성)
def monte_carlo_pi_vectorized(N=1_000_000, seed=42):
    rng = np.random.default_rng(seed)
    
    # 1. 난수 점 생성
    x = rng.random(N)
    y = rng.random(N)
    
    # 2. 원 내부 여부 계산 (벡터화)
    inside = x**2 + y**2 <= 1.0
    
    # 3. π 근사값 계산
    pi_est = 4 * np.mean(inside)
    return pi_est, x, y, inside

# 실행
pi_est, x, y, inside = monte_carlo_pi_vectorized(N=500_000)

print(f"π 근사값 = {pi_est:.6f}")
print(f"실제 π = {math.pi:.6f}")
print(f"절대 오차 = {abs(pi_est - math.pi):.6f}")

# 시각화 (일부 점만 표시)
plt.figure(figsize=(6,6))
plt.scatter(x[~inside][:2000], y[~inside][:2000], s=1, label='Outside')
plt.scatter(x[inside][:2000], y[inside][:2000], s=1, label='Inside')
circle = plt.Circle((0, 0), 1, fill=False, color='r')
plt.gca().add_patch(circle)
plt.axis('equal')
plt.title('Monte Carlo π Approximation (Vectorized)')
plt.xlabel('x'); plt.ylabel('y')
plt.legend()
plt.show()