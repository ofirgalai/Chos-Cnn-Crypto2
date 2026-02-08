import cv2
import numpy as np
import logic  # הקובץ המעודכן שלך

# טעינת התמונה
img = cv2.imread('photo.png')
img = cv2.resize(img, (256, 256))

# 1. ביצוע הצפנה
print("Encrypting...")
result = logic.encrypt_image_paper(img)
cipher = result['cipher']

# 2. ניסוי רגישות (שינוי פיקסל אחד - Differential Attack)
img_mod = img.copy()
# אם הפיקסל הוא 255 נהפוך אותו ל-0, אחרת פשוט נוסיף 1
pixel_val = int(img_mod[0, 0, 0])
img_mod[0, 0, 0] = (pixel_val + 1) % 256
result_mod = logic.encrypt_image_paper(img_mod)
cipher_mod = result_mod['cipher']

# 3. חישוב מדדים כפי שמופיע במאמר
entropy = logic.get_entropy(cipher)
corr = logic.get_correlation(cipher[:,:,0])
npcr, uaci = logic.get_npcr_uaci(cipher, cipher_mod)

print("\n--- RESULTS FOR PRESENTATION ---")
print(f"Entropy: {entropy:.4f} (Paper Target: ~7.96)") #
print(f"Correlation: {corr:.4f} (Paper Target: ~0.00)") #
print(f"NPCR: {npcr:.4f}% (Paper Target: 99.642%)") #
print(f"UACI: {uaci:.4f}% (Paper Target: 33.465%)") #

# שמירת התמונה המוצפנת למצגת
cv2.imwrite('encrypted_photo.png', cipher)
print("\nEncrypted image saved as 'encrypted_photo.png'")