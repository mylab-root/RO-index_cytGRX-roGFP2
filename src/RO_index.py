'''Compute reduced-oxidized (RO)-index

    RO-index is designed to quantify the redox state of the root tissue
'''

import czifile
import numpy as np
import pandas as pd
import skimage as sk

from pathlib import Path
from PIL import Image, TiffImagePlugin
from matplotlib import pyplot as plt

# Explicitly import the module for pyinstaller
# Don't know why pyinstaller failed to bundle them otherwise
from skimage import filters as sk_filters
from skimage import transform as sk_transform

from .utils import *


def RO_index(e405: np.array, e488: np.array):
    e405, e405_mask = extract_root_region(e405)
    e488, e488_mask = extract_root_region(e488)
    protein_exists_mask = np.bitwise_or(e405_mask, e488_mask)
    e405 = percentile_filter(e405) + 1
    e488 = percentile_filter(e488) + 1
    e488 = e488 * np.max(e405) / np.max(e488)
    # e488 = np.nan_to_num(e488, nan=0)
    e405 = e405 ** 2
    e488 = e488 ** 2
    RO = np.divide(e405 - e488, e405 + e488)
    # numer = e405 - e488
    # denom = e405 + e488
    # # suppress warnings when divided by zero
    # RO = np.zeros_like(e405, dtype=np.double)
    # RO = np.divide(numer, denom, out = RO, where=denom != 0)
    RO = RO * protein_exists_mask
    return RO
