import sys
from PIL import Image, ImageOps
from os.path  import  splitext

if len(sys.argv) < 3:
    sys.exit("Too few commnad-line arguments")

if len(sys.argv) >  3:
    sys.exit("Too many command-line arguments")

input_extension = splitext(sys.argv[1])[1].lower()
output_extension = splitext(sys.argv[2])[1].lower()

if input_extension not in [".jpg", ".jpeg", ".png"]:
    sys.exit("Invalid input")

if  output_extension not  in [".jpg", ".jpeg", ".png"]:
    sys.exit("Invalid output")


if input_extension !=  output_extension:
    sys.exit("Input and   Output have different extensions")

try:
    image = Image.open(sys.argv[1])
except  FileNotFoundError:
    sys.exit("Input does not exist")

shirt = Image.open("shirt.png")

image = ImageOps.fit(image, shirt.size)

image.paste(shirt, (0,0), shirt)

image.save(sys.argv[2])

