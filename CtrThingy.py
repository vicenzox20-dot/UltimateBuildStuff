from PIL import Image
import os

INPUT = "Image.jpe"
OUTPUT = "output.txt"

image = Image.open(INPUT).convert("RGB")
