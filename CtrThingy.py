from PIL import Image
import os

INPUT = "ImageInput.jpe"
OUTPUT = "output.txt"

image = Image.open(INPUT).convert("RGB")
