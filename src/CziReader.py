'''Read CZI file

    The default dimensions of the `czifile` package are (H, T, C, Z, Y, X, S)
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


class CziReader:
    def __init__(self, img_path: str | Path):
        self.img_path = Path(img_path).expanduser().resolve()
        if not self.img_path.is_file():
            raise FileNotFoundError(self.img_path)
        if self.img_path.suffix.lower() != ".czi":
            raise ValueError(f"Not a CZI file: {self.img_path}")
        self._load_img()
        
    def _load_img(self) -> None:
        with czifile.CziFile(self.img_path, squeeze=False) as czi:
            self.metadata = czi.metadata(asdict=True)
            self.scenes = czi.scenes()
            self.arr = self.scenes.asarray()
            self.mpp = self.scenes.mpp

            