import numpy as np
import matplotlib.pyplot as plt

# Load the encoded data
arr = np.load("operation_blackout_encoded_array.npy")

# Display basic information
print("Array:", arr)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Data type:", arr.dtype)
# Reshape the 1D array into a 2D matrix
matrix = arr.reshape(64, 64)

# Display matrix information
print("Matrix shape:", matrix.shape)
print(matrix)
# Display the matrix as an image
plt.imshow(matrix, cmap='gray')
plt.title("Operation Blackout")
plt.colorbar()
plt.show()
# Test different transformations

fig, axes = plt.subplots(2, 4, figsize=(12, 7))

images = [
    matrix,
    matrix.T,
    np.fliplr(matrix),
    np.flipud(matrix),
    np.fliplr(matrix.T),
    np.flipud(matrix.T),
    np.rot90(matrix),
    np.rot90(matrix, 2)
]

titles = [
    "Original",
    "Transpose",
    "Horizontal Flip",
    "Vertical Flip",
    "Transpose + Horizontal Flip",
    "Transpose + Vertical Flip",
    "Rotate 90",
    "Rotate 180"
]

for ax, img, title in zip(axes.flat, images, titles):
    ax.imshow(img, cmap="gray")
    ax.set_title(title)
    ax.axis("off")

plt.tight_layout()
plt.show()

# Decode the hidden message

# Try different orientations
images = {
    "Original": arr.reshape(64, 64),
    "Transpose": arr.reshape(64, 64).T,
    "Horizontal Flip": np.fliplr(arr.reshape(64, 64)),
    "Vertical Flip": np.flipud(arr.reshape(64, 64)),
}

for name, img in images.items():
    print("\n", name)
    plt.figure()
    plt.imshow(img, cmap="gray")
    plt.title(name)
    plt.axis("off")
    plt.show()
# Display decoded pixel values
# Decode Operation Blackout

img = arr.reshape(64, 64)

# Try all possible orientations
fig, axes = plt.subplots(2, 2, figsize=(10, 10))

images = [
    img,
    np.rot90(img),
    np.rot90(img, 2),
    np.rot90(img, 3)
]

names = ["Original", "90 Degrees", "180 Degrees", "270 Degrees"]

for ax, image, name in zip(axes.flat, images, names):
    ax.imshow(image, cmap="gray")
    ax.set_title(name)
    ax.axis("off")

plt.tight_layout()
plt.show()

print("Unique pixel values:", np.unique(arr))
print("Pixel count:", len(arr))
# Correct the horizontal flip orientation

horizontal = np.fliplr(matrix)

corrected = np.rot90(horizontal,3)

plt.imshow(corrected, cmap='gray')
plt.title("Decoded Message")
plt.axis('off')
plt.show()