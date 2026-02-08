import logic
import cv2
import torch.nn as nn
import torch
import numpy as np

def run_experiment(name, num_blocks):
    print(f"\n--- Running Experiment: {name} ({num_blocks} Residual Blocks) ---")
    
    # עדכון זמני של מבנה הרשת ב-logic
    class CustomCNN(logic.ImageFeatureCNN):
        def __init__(self, blocks):
            super().__init__()
            # בנייה מחדש של השכבות עם כמות הבלוקים המבוקשת
            layers = [
                nn.Conv2d(3, 16, 7, padding=3), nn.ReLU(),
                nn.Conv2d(16, 32, 5, padding=2), nn.ReLU(),
                nn.Conv2d(32, 64, 3, padding=1), nn.ReLU()
            ]
            for _ in range(blocks):
                layers.append(logic.ResidualBlock(64))
            
            layers += [
                nn.ConvTranspose2d(64, 32, 3, stride=2, padding=1, output_padding=1), nn.ReLU(),
                nn.ConvTranspose2d(32, 16, 3, stride=2, padding=1, output_padding=1), nn.ReLU(),
                nn.Conv2d(16, 4, 7, padding=3),
                nn.AdaptiveAvgPool2d((1, 1))
            ]
            self.features = nn.Sequential(*layers)

    # החלפת המודל ב-logic למודל המותאם שלנו
    original_cnn = logic.ImageFeatureCNN
    logic.ImageFeatureCNN = lambda: CustomCNN(num_blocks)
    
    # הרצת הניסוי
    img = cv2.imread('photo.png')
    img = cv2.resize(img, (256, 256))
    
    # הצפנה 1
    res1 = logic.encrypt_image_paper(img)
    # הצפנה 2 (שינוי פיקסל אחד ל-NPCR)
    img_mod = img.copy()
    img_mod[0,0,0] = (int(img_mod[0,0,0]) + 1) % 256
    res2 = logic.encrypt_image_paper(img_mod)
    
    # חישוב מדדים
    npcr, uaci = logic.get_npcr_uaci(res1['cipher'], res2['cipher'])
    entropy = logic.get_entropy(res1['cipher'])
    corr = logic.get_correlation(res1['cipher'])
    
    print(f"RESULTS FOR {name}:")
    print(f"  Entropy: {entropy:.5f}")
    print(f"  NPCR:    {npcr:.4f}%")
    print(f"  UACI:    {uaci:.4f}%")
    print(f"  Corr:    {corr:.5f}")
    
    # החזרה למצב המקורי
    logic.ImageFeatureCNN = original_cnn

# הרצת שלושת התרחישים
run_experiment("SHALLOW_NETWORK", 1)
run_experiment("STANDARD_NETWORK (Paper)", 3)
run_experiment("DEEP_NETWORK", 6)