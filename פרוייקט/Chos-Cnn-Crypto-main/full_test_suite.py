import cv2
import numpy as np
import logic
import matplotlib.pyplot as plt

# טעינת תמונה
img = cv2.imread('photo.png')
img = cv2.resize(img, (256, 256))

# 1. הצפנה בסיסית
print("Step 1: Basic Encryption...")
res = logic.encrypt_image_paper(img)
cipher = res['cipher']
cv2.imwrite('experiment_1_cipher.png', cipher)

# 2. ניסוי חיתוך (Cropping Attack)
print("Step 2: Cropping Attack...")
cipher_cropped = cipher.copy()
# מחיקת ריבוע של 60x60 פיקסלים מהמרכז
cipher_cropped[100:160, 100:160, :] = 0 
res['cipher'] = cipher_cropped
decrypted_crop = logic.decrypt_image_paper(res)
cv2.imwrite('experiment_2_decrypted_from_crop.png', decrypted_crop)

# 3. ניסוי רעש (Noise Attack)
print("Step 3: Noise Attack...")
# הוספת רעש אקראי לתמונה המוצפנת
noise = np.random.randint(0, 50, cipher.shape, dtype='uint8')
cipher_noisy = cv2.add(cipher, noise)
res['cipher'] = cipher_noisy
decrypted_noise = logic.decrypt_image_paper(res)
cv2.imwrite('experiment_3_decrypted_from_noise.png', decrypted_noise)

# 4. ניסוי היסטוגרמה (Statistical Analysis)
print("Step 4: Generating Histogram...")
plt.figure(figsize=(10,4))
plt.subplot(1,2,1); plt.hist(img.ravel(), 256, [0,256]); plt.title('Original Histogram')
plt.subplot(1,2,2); plt.hist(cipher.ravel(), 256, [0,256]); plt.title('Encrypted Histogram')
plt.savefig('experiment_4_histogram.png')

print("\nFinished! Check your folder for 4 new experiment images.")