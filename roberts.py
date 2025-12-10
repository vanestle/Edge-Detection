
import imageio.v2 as img 
import numpy as np
import matplotlib.pyplot as plt 

# Roberts kernel
robertsX = np.array([
    [1, 0],
    [0, -1]
])

robertsY = np.array([
    [0, 1],
    [-1, 0]
])

# Load image
image = img.imread(r"C:\Users\nes\Documents\PCD\IMG_1.jpg", mode='F')

# Padding
imgPad = np.pad(image, pad_width=1, mode='constant', constant_values=0)

Gx = np.zeros_like(image)
Gy = np.zeros_like(image)

# Konvolusi manual
for y in range(image.shape[0]):
    for x in range(image.shape[1]):
        area = imgPad[y:y+2, x:x+2]
        Gx[y, x] = np.sum(area * robertsX)
        Gy[y, x] = np.sum(area * robertsY)

# Magnitude
G = np.sqrt(Gx**2 + Gy**2)
G = (G / G.max()) * 255
G = np.clip(G, 0, 255)
G = G.astype(np.uint8)

# Threshold
threshold = 50
binary = (G > threshold).astype(np.uint8) * 255

# Plot
plt.figure(figsize=(10, 10))

plt.subplot(2, 2, 1)
plt.imshow(image, cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(2, 2, 2)
plt.imshow(Gx, cmap='gray')
plt.title('Roberts Gx')
plt.axis('off')

plt.subplot(2, 2, 3)
plt.imshow(Gy, cmap='gray')
plt.title('Roberts Gy')
plt.axis('off')

plt.subplot(2, 2, 4)
plt.imshow(G, cmap='gray')
plt.title('Roberts Edge Detection')
plt.axis('off')

plt.tight_layout()
plt.savefig('roberts_result.png', dpi=150)
plt.show()

# Analysis
edge_pixels = np.sum(binary > 0)
total_pixels = binary.size
edge_ratio = edge_pixels / total_pixels

print("Roberts Edge Detection Analysis:")
print(f"Edge pixels detected: {edge_pixels}")
print(f"Total pixels: {total_pixels}")
print(f"Edge ratio: {edge_ratio}")
print(f"Mean intensity: {G.mean()}")
print(f"Standard deviation: {G.std()}")