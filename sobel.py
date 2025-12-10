import imageio.v2 as img 
import numpy as np
import matplotlib.pyplot as plt 

sobelX = np.array ([
    [-1,0,1],
    [-2,0,2],
    [-1,0,1]
])

sobelY = np.array([
    [-1,-2,-1],
    [0, 0, 0],
    [1, 2, 1]
])

image = img.imread(r"C:\Users\nes\Documents\PCD\IMG_1.jpg", mode='F')

imgPad = np.pad(image, mode='constant', pad_width=1, constant_values=0)

Gx = np.zeros_like(imgPad)
Gy = np.zeros_like(imgPad) 

for y in range(1, imgPad.shape[0]-1):
    for x in range(1, imgPad.shape[1]-1):
        area = imgPad[y-1:y+2, x-1:x+2]
        Gx[y-1, x-1] = np.sum(area * sobelX)
        Gy[y-1, x-1] = np.sum(area * sobelY)

G = np.sqrt(Gx**2 + Gy**2)
G = (G / G.max()) * 255
G = np.clip(G, 0, 255)
G = G.astype(np.uint8)

plt.figure(figsize=(10, 10))

plt.subplot(2, 2, 1)
plt.imshow(image, cmap='gray')
plt.title('Original Image')
plt.axis('off')

plt.subplot(2, 2, 2)
plt.imshow(Gx, cmap='gray')
plt.title('Sobel Gx')
plt.axis('off')

plt.subplot(2, 2, 3)
plt.imshow(Gy, cmap='gray')
plt.title('Sobel Gy')
plt.axis('off')

plt.subplot(2, 2, 4)
plt.imshow(G, cmap='gray')
plt.title('Sobel Edge Detection')
plt.axis('off')

plt.tight_layout()
plt.show()

# Analysis
threshold = 50
binary = (G > threshold).astype(np.uint8) * 255
edge_pixels = np.sum(binary > 0)
total_pixels = binary.size
edge_ratio = edge_pixels / total_pixels

print("\nSobel Edge Detection Analysis:")
print(f"Edge pixels detected: {edge_pixels}")
print(f"Total pixels: {total_pixels}")
print(f"Edge ratio: {edge_ratio}")
print(f"Mean intensity: {G.mean()}")
print(f"Standard deviation: {G.std()}")