# ps8.py
# Completed by:

# Please read the README completely before getting started
# Please make sure you read Chapter 6 of CCSPiP
# You will probably need all of these imports, with the possible exception of itertools
from pathlib import Path
from data_point import DataPoint
from kmeans import KMeans
from PIL import Image
import itertools

NUM_COLORS = 7
THUMBNAIL_SIZE = (256, 256)

# YOUR CODE HERE
def pixels_to_data_points(pixels):
    return [DataPoint(list(pixel)) for pixel in pixels]

def quantize_image(image, centroids):
    palette = Image.new('P', (1, 1))
    palette_colors = []
    for centroid in centroids:
        palette_colors.extend([int(c) for c in centroid.dimensions])
    palette.putpalette(palette_colors + [0] * (768 - len(palette_colors)))
    
    return image.quantize(palette=palette, dither=Image.Dither.NONE)
#used some help from book and help from copilot to correct the function

if __name__ == "__main__":
    img_path = Path(__file__).with_name('sunflowers.jpeg')
    img = Image.open(img_path.absolute())
    thumbnail = img.copy()
    thumbnail.thumbnail(THUMBNAIL_SIZE)
    
    # YOUR CODE HERE
    pixels = list(thumbnail.getdata())
    points = pixels_to_data_points(pixels)
    kmeans = KMeans(NUM_COLORS, points)
    clusters = kmeans.run()
    centroids = [cluster.centroid for cluster in clusters]
    posterized_img = quantize_image(img, centroids)
    posterized_img.save(Path(__file__).with_name('sunflowers_quantized.png'))
    posterized_img.show()
#was able to figure this out by some trial and error and some help from copilot
