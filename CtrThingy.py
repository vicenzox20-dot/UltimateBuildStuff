from PIL import Image
import os

INPUT = "CtrThingy/Image.jpe"
OUTPUT = "output.txt"

image = Image.open(INPUT).convert("RGB")
