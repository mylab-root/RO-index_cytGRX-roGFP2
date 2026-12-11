
import czifile
import numpy as np
import pandas as pd
import skimage as sk

from pathlib import Path
from PIL import Image, TiffImagePlugin
from matplotlib import pyplot as plt

from skimage import filters as sk_filters
from skimage import transform as sk_transform

from utils import *


def mt_roGFP2_Orp1(e405, e488):
    # Set uninformative pixels as zero (e405 == e488)
    unsaturated_mask = np.subtract(e405, e488) != 0
    e405 = np.multiply(e405, unsaturated_mask)
    e488 = np.multiply(e488, unsaturated_mask)
    # Set background as zero and retain only root region pixel values
    _, e405_mask = extract_root_region(e405)
    _, e488_mask = extract_root_region(e488)
    e405 = np.double(e405 * e405_mask)
    e488 = np.double(e488 * e488_mask)
    protein_exist_mask = np.bitwise_or(e405_mask, e488_mask)
    background_mask = np.bitwise_invert(protein_exist_mask)
    # Standardize e405 and e488 intensity
    e405 = e405 * (np.max(e488) / np.max(e405))
    # Enlarge differences
    e405 = e405 ** 2
    e488 = e488 ** 2
    # Normalize differences
    RO = np.divide(e405 - e488, e405 + e488 + 1)
    # Create LUT
    LUT = gray_to_lut(RO)
    LUT[background_mask] = 255
    return RO, LUT


if "__name__" == "__main__":
    img = Path("Z:/JKLAI_QNAP/Gigi/mitoOrp1-roGFP2/orp-roGFP ritf1-4-1.czi").expanduser().resolve()

    with czifile.CziFile(img.as_posix()) as czi:
        scenes = czi.scenes()
        arr = scenes.asarray()
        e405 = np.take(arr, 0, 0)
        e488 = np.take(arr, 1, 0)
        pi = np.take(arr, 2, 0)

    ro, lut = mt_roGFP2_Orp1(e405, e488)

    Image.fromarray(lut).show()
