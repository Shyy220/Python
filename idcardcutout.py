

import cv2
import numpy as np

photo = np.full((120, 100, 3), 180, np.uint8)
cv2.rectangle(photo, (30, 60), (70, 120), (40, 90, 220), -1)
cv2.circle(photo, (50, 40), 18, (150, 180, 220), -1)
cv2.rectangle(photo, (80, 10), (95, 30), (60, 60, 60), -1)

person = np.zeros((120, 100), np.float32)
cv2.rectangle(person, (30, 60), (70, 120), 1.0, -1)
cv2.circle(person, (50, 40), 18, 1.0, -1)
matte = cv2.GaussianBlur(person, (7, 7), 0)
matte[35:45, 42:58] = 0.45
matte[10:31, 80:96] = 0.9
blue = np.zeros((120, 100, 3), np.uint8)
blue[:] = (200, 120, 40)
print("Photo", photo.shape, "matte", matte.shape)

print("\nPART 1: Read the matte")
sure_person = int((matte >= 0.8).sum())
unsure = int(((matte >= 0.2) & (matte < 0.8)).sum())
room = int((matte < 0.2).sum())
print(f"Sure person: {sure_person}, unsure: {unsure}, room: {room}")

print("\nPART 2: Keep only the student")
num_labels, labels, stats, _ = cv2.connectedComponentsWithStats((matte > 0.35).astype(np.uint8))
patches = num_labels - 1
largest_label = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
mask = (labels == largest_label).astype(np.uint8) * 255
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
body = np.zeros(matte.shape, dtype=np.float32)
cv2.drawContours(body, contours, -1, 1.0, thickness=-1)
pixels_kept = int((body > 0).sum())
print(f"Patches found: {patches}, pixels kept: {pixels_kept}")

print("\nPART 3: ID card")
alpha = body[:, :, None]
card = (photo.astype(np.float32) * alpha + blue.astype(np.float32) * (1.0 - alpha)).astype(np.uint8)
print(f"Face: {card[40, 50]} Poster: {card[20, 88]} Corner: {card[0, 0]}")

print("\nPART 4: Raw matte against cleaned")
alpha_raw = matte[:, :, None]
ghost = (photo.astype(np.float32) * alpha_raw + blue.astype(np.float32) * (1.0 - alpha_raw)).astype(np.uint8)
print(f"Face with the raw matte: {ghost[40, 50]} with the cleaned matte: {card[40, 50]}")
