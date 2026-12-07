# 통계학입문 과제 1 — 정규분포 (Python 학생용)
# 이름: 이재윤  학번: 2026112062

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# 문제 1
mu = 70
sigma = 10

# 문제 2
score = 85
z_score = (score - mu) / sigma

# 문제 3
p_above_80 = stats.norm.sf(80, loc=mu, scale=sigma)

# 문제 4
p_60_to_80 = stats.norm.cdf(80, loc=mu, scale=sigma) - stats.norm.cdf(60, loc=mu, scale=sigma)

# 문제 5
cutoff_top_5 = stats.norm.ppf(0.95, loc=mu, scale=sigma)

print('2. Z-score:', z_score)
print('3. P(X >= 80):', p_above_80)
print('4. P(60 <= X <= 80):', p_60_to_80)
print('5. 상위 5% 기준점:', cutoff_top_5)

# 문제 6
if mu is not None and sigma is not None:
    x = np.linspace(40, 100, 400)
    y = stats.norm.pdf(x, loc=mu, scale=sigma)
    if y is not None:
        plt.plot(x, y, label='Normal density')
        plt.axvline(mu, linestyle='--', label='Mean = 70')
        plt.title('Exam scores: Normal distribution')
        plt.xlabel('Score')
        plt.ylabel('Density')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.show()

# [서술]
# 답: 85점의 Z-score는 1.5로, 평균보다 표준편차의 1.5배 높은 점수이다.
# 80점 이상을 받을 확률은 약 15.9%이고, 60~80점 사이일 확률은 약 68.3%로
# 평균 ±1 표준편차 구간에 해당한다. 상위 5%에 들려면 약 86.4점 이상을 받아야 한다.
