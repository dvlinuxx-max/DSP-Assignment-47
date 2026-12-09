import numpy as np
import matplotlib.pyplot as plt

x = [2, 1, 3, 1]
h = [1, 1, 0]

N = 4
X = np.fft.fft(x, N)
H = np.fft.fft(h, N)
y_c = np.real(np.fft.ifft(X * H))

y_L = np.convolve(x, h)

y_c6 = np.real(np.fft.ifft(np.fft.fft(x, 6) * np.fft.fft(h, 6)))

print("X[k]      =", np.round(X, 2))
print("H[k]      =", np.round(H, 2))
print("Circular  =", np.round(y_c, 2))
print("Linear    =", y_L)
print("N = 6     =", np.round(y_c6, 2))

signals = [x, h, y_L, y_c, y_c6]
titles = ["x[n]", "h[n]", "Linear", "Circular N=4", "Circular N=6"]
plt.figure(figsize=(14, 3))
for i in range(5):
    plt.subplot(1, 5, i + 1)
    plt.stem(signals[i])
    plt.title(titles[i])
    plt.xlabel("n")
plt.tight_layout()
plt.savefig("plots.png")
plt.show()
