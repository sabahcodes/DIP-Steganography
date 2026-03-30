from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# 1. Define exact file paths
cover_path = r"C:\Users\AHSAN COMPUTER\test_image.jpg.jpeg"
secret_path = r"C:\Users\AHSAN COMPUTER\secret.jpeg"

try:
    # 2. Load and Pre-process Images
    cover = Image.open(cover_path).convert("RGB")
    secret = Image.open(secret_path).convert("RGB")
    
    # Resize secret image to match the cover image dimensions
    secret = secret.resize(cover.size)

    cover_arr = np.array(cover)
    secret_arr = np.array(secret)

    # 3. Steganography Logic (Bit-Slicing)
    # Keeping top 6 bits of Cover (0xFC = 11111100)
    # Keeping top 2 bits of Secret (Shifted to LSB)
    stego = (cover_arr & 0xFC) | (secret_arr >> 6)
    
    stego_img = Image.fromarray(stego.astype(np.uint8))
    stego_img.save("stego_result.png")

    # 4. Extraction Logic (Recovering the hidden image)
    stego_arr = np.array(stego_img)
    # Pull the last 2 bits and shift them back to the Most Significant position
    extracted = (stego_arr & 0x03) << 6
    
    extracted_img = Image.fromarray(extracted.astype(np.uint8))
    extracted_img.save("extracted_secret.png")

    # 5. Visualization (Requirement: Attach both images and code)
    fig, axes = plt.subplots(1, 4, figsize=(22, 6))
    
    axes[0].imshow(cover)
    axes[0].set_title('Original Cover Image', fontsize=12)
    axes[0].axis('off')

    axes[1].imshow(secret)
    axes[1].set_title('Original Secret Image', fontsize=12)
    axes[1].axis('off')

    axes[2].imshow(stego_img)
    axes[2].set_title('Stego Image\n(Secret is Hidden Here)', fontsize=12)
    axes[2].axis('off')

    axes[3].imshow(extracted_img)
    axes[3].set_title('Extracted Secret\n(Recovered from Stego)', fontsize=12)
    axes[3].axis('off')

    plt.suptitle('Q.4 & Q.5: Image Steganography using LSB Encoding', fontsize=16, fontweight='bold')
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()

    print("Execution Successful!")
    print("Files 'stego_result.png' and 'extracted_secret.png' have been saved to your directory.")

except FileNotFoundError as e:
    print(f"File Error: Please ensure both images exist in the folder. {e}")
except Exception as e:
    print(f"An error occurred: {e}")
