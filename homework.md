# DSP Assignment 47: Circular Convolution
**Student:** Mohammed Abdulrahman Mahmood Mohammed
**Course:** Digital Signal Processing, 3rd Year, Computer Techniques Engineering
**Task:** Compute the circular convolution of {2, 1, 3, 1} and {1, 1, 0} through the DFT and relate it to linear convolution.
## 1. Method

1. Zero-pad both sequences to length N = 4: x = {2, 1, 3, 1}, h = {1, 1, 0, 0}.
2. Compute X[k] and H[k] using the 4-point DFT (W₄ = −j).
3. Multiply them point by point: Y[k] = X[k]·H[k].
4. Take the IDFT of Y[k] to get the circular convolution y_c[n].
5. Compare the result with the linear convolution y_L[n].

## 2. Results

- Circular (N = 4): **{3, 3, 4, 4}**
- Linear: **{2, 3, 4, 4, 1, 0}**
- Circular (N = 6): **{2, 3, 4, 4, 1, 0}**, same as linear

## 3. Code

```python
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
```

## 4. Plots

![Plots](plots.png)

## 5. Explanation

- When we multiply two N-point DFTs, the result in the time domain is a **circular** convolution, not a linear one.
- The linear convolution has 6 samples, but N = 4 has room for only 4. The extra samples wrap around and add to the start of the sequence. This is called **time-domain aliasing**:
  y_c[n] = y_L[n] + y_L[n + 4], so y_c[0] = 2 + 1 = 3 and y_c[1] = 3 + 0 = 3. Samples n = 2 and n = 3 do not change.
- If we zero-pad to **N ≥ L₁ + L₂ − 1 = 6**, there is no aliasing, and the circular convolution equals the linear convolution.
- This is why FFT-based filtering (for example, overlap-add) always zero-pads before multiplying the spectra.
**Note to Dr. Al-Mustafa Ghassan:**
I have uploaded the source code and the assignment file to my GitHub account for your review:
https://github.com/dvlinuxx-max/DSP-Assignment-47

