import cv2
import os

image_path = os.path.join("original_images", "ex_image.jpg")
image = cv2.imread(image_path)

height, width = image.shape[:2]

y = height // 2

cv2.arrowedLine(image, (0, y), (width // 2, y), (0, 255, 0), 3, tipLength=0.05)
cv2.arrowedLine(image, (width, y), (width // 2, y), (0, 255, 0), 3, tipLength=0.05)

label = f"{width}px"
text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)[0]
text_x = (width - text_size[0]) // 2
text_y = y - 20

cv2.putText(
    image,
    label,
    (text_x, text_y),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 0, 0),
    2
)

output_path = os.path.join("output_images", "annotated_image.jpg")
cv2.imwrite(output_path, image)