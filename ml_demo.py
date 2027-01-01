import numpy as np
from sklearn.ensemble import IsolationForest

rng = np.random.default_rng(42)


def make_logins(n, hour, new_ip, new_device, fails):
    return np.column_stack([
        rng.normal(hour, 3, n) % 24,   # login hour
        rng.random(n) < new_ip,        # new IP address?
        rng.random(n) < new_device,    # new device?
        rng.poisson(fails, n),         # failed tries before login
    ])


train = make_logins(2000, 14, 0.10, 0.05, 0.2)

groups = {
    "Normal users": make_logins(500, 14, 0.10, 0.05, 0.2),
    "VPN users": make_logins(500, 14, 0.90, 0.05, 0.2),
    "Attackers": make_logins(500, 3, 0.95, 0.80, 3),
}

model = IsolationForest(contamination=0.05, random_state=42)
model.fit(train)

for name, data in groups.items():
    flagged = (model.predict(data) == -1).mean()
    print(f"{name}: {flagged:.1%} flagged as suspicious")