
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

IMG_TYPE = {
    ".czi": "czi", 
    ".tif": "tiff", 
    ".tiff": "tiff", 
    ".jpg": "jpeg",
    ".jpeg": "jpeg",
    ".png": "png",
    ".bmp": "bmp"
}


def scale_min_max(arr: np.ndarray, range=(0, 1)):
    arr = arr + 255.0
    vmin = arr.min()
    vmax = arr.max()
    arr = (arr - vmin) / (vmax - vmin)
    arr = arr * (range[1] - range[0]) + range[0]
    return arr


def convert_to_uint8(arr: np.ndarray):
    if arr.ndim == 2:
        arr = scale_min_max(arr)
        arr = np.uint8(arr * 255)
    if arr.ndim == 3:
        arr[:, :, 0] = convert_to_uint8(arr[:, :, 0])
        arr[:, :, 1] = convert_to_uint8(arr[:, :, 1])
        arr[:, :, 2] = convert_to_uint8(arr[:, :, 2])
    return arr


def create_output_folder(input_folder_path: str, mkdir: bool = False):
    path = Path(input_folder_path).resolve()
    if not path.is_dir():
        raise ValueError(f"Input must be an existing folder: {input_folder_path}")
    new_path = path.with_name("OUT_" + path.name)
    if mkdir and not new_path.exists():
        print(f"Create directory: {new_path}")
        new_path.mkdir(parents=True, exist_ok=True)
    return new_path.as_posix()


def export_tiff(
    img: np.ndarray | Image.Image, 
    img_path: str, 
    tiff_info: None | TiffImagePlugin.ImageFileDirectory_v2 = None
) -> None:
    if isinstance(img, np.ndarray):
        img = Image.fromarray(img)
    if tiff_info is None or not isinstance(tiff_info, TiffImagePlugin.ImageFileDirectory_v2):
        tiff_info = None
    # if not isinstance(tiff_info, TiffImagePlugin.ImageFileDirectory_v2) | tiff_info is None:
    #     tiff_info = TiffImagePlugin.ImageFileDirectory_v2()
    path = Path(img_path).resolve()
    if not path.parent.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
    basename = path.name.replace(path.suffix, ".tif")
    tiff_path = path.parent / basename
    tiff_path = Path(tiff_path).as_posix()
    print(f"Export TIFF to: {tiff_path}")
    if tiff_info is None:
        img.save(tiff_path, format="tiff")
    else:
        img.save(tiff_path, format="tiff", tiffinfo=tiff_info)


def get_img_list(
    input_folder_path:str, 
    suffix: str | None = ".czi", 
    recursive: bool = False
) -> str:
    if recursive:
        path = Path(input_folder_path).resolve().rglob("*")
    else:
        path = Path(input_folder_path).resolve().glob("*")
    if suffix is None:
        suffix = IMG_TYPE
    img_list = [i for i in path if i.is_file() and i.suffix.lower() in suffix]
    img_list = [str(i).replace("\\", "/") for i in img_list]
    return img_list


def gray_to_lut(arr: np.ndarray) -> np.ndarray:
    if arr.dtype != "np.uint8":
        arr = scale_min_max(arr) * 255
    lut = np.zeros((256, 3), dtype=np.uint8)
    # The lower part (blue -> white)
    lut[:128, 0] = np.linspace(0, 255, 128) # R
    lut[:128, 1] = np.linspace(0, 255, 128) # G
    lut[:128, 2] = 255                      # B
    # The upper part (white -> red)
    lut[128:, 0] = 255                      # R
    lut[128:, 1] = np.linspace(255, 0, 128) # G
    lut[128:, 2] = np.linspace(255, 0, 128) # B
    arr = convert_to_uint8(arr)
    return lut[arr]


def extract_root_region(arr: np.ndarray, kernel_size: int = 3):
    # Background must be black, target must be white
    kernel = sk.morphology.disk(kernel_size)
    mask = convert_to_uint8(arr)
    mask = sk_filters.rank.median(mask, kernel)
    mask = mask > sk_filters.threshold_otsu(mask)
    root_arr = np.multiply(arr, mask)
    return root_arr, mask


def percentile_filter(arr: np.ndarray, perc: tuple = (0, 99)):
    # Discard saturated pixels, especially the root cap
    raw_arr = arr
    arr = np.double(arr)
    bg_val = arr.min()
    lower_threshold = np.percentile(arr, perc[0])
    upper_threshold = np.percentile(arr, perc[1])
    ratio_of_unique_val = len(np.unique(arr)) / len(arr)
    if ratio_of_unique_val > 0.3:
        arr[raw_arr < lower_threshold] = bg_val
        arr[raw_arr > upper_threshold] = bg_val
    return arr


def imshow(img: np.ndarray | Image.Image):
    if isinstance(img, np.ndarray):
        if img.dtype != np.uint8:
            img = convert_to_uint8(img)
        img = Image.fromarray(img)
    img.show()