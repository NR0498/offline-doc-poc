from PIL import Image
import pytesseract

img = Image.open("../../samples/test.png")
text = pytesseract.image_to_string(img)

print("OCR OUTPUT:")
print(text)
