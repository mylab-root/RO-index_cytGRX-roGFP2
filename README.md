# **Reduced-Oxidized (RO)-Index**

This program is designed exclusively for the Windows operating system (<a href='https://doi.org/10.5281/zenodo.24808747'>Lai, 2026</a>). It calculates the reduced-oxidized (RO) index (<a href='https://doi.org/10.1111/nph.71392'>Hsiao et al., 2026</a>) of the cyto-roGFP2-GRX biosensor (<a href='https://doi.org/10.1111/j.1365-313X.2007.03280.x'>Meyer *et al.*, 2007</a>) using confocal microscopy images.

# User guide

## 1. Input requirement

The program accepts only three-channel, single-plane confocal CZI files. The three channels must be arranged in the following order:

> - 405 nm: Oxidation-sensitive signal.
> - 488 nm: Reduction-sensitive signal.
> - Cell boundary: Cell boundary staining (propidium iodide, PI, in our experiments).

Each channel must contain exactly one image plane. Z-stacks are not supported. Example CZI files are provided in the `test_img` folder included with this package.

### Confocal settings:

Zeiss LSM 980 laser-scanning confocal microscope

| Parameters                    | Channel 1        | Channel 2        | Channel 3        |
| :-----------------            | :----------:     | :----------:     | :----------:     |
| Excitation peak               | 405 nm           | 488 nm           | 561 nm           |
| Emission peak                 | 505 ~ 529 nm     | 505 ~ 529 nm     | 565 ~ 600 nm     |
| Magnification                 | 20X              | 20X              | 20X              |
| Laser intensity <sup>*</sup>  | 80%              | 5.0%             | 60%              |
| Master Gain <sup>*</sup>      | 862 V            | 862 V            | 991 V            |
| Digital Gain                  | 1.0              | 1.0              | 1.0              |
| Pinhole                       | 33 &mu;m         | 33 &mu;m         | 33 &mu;m         |
| Scan speed                    | 6                | 6                | 6                |
| Scan direction                | <b>&xrarr;</b>   | <b>&xrarr;</b>   | <b>&xrarr;</b>   |
|||||

<sup>*</sup> These parameters vary with experimental conditions and should be kept as low as possible—especially Master Gain—because saturated or overly strong fluorescence signals impair downstream computational analysis.

<div style='page-break-after: always;'></div>

## 2. Running the program

1. Double-click `roGFP2-Win64-2026Nov.exe` to launch the program.

> Note: When running the program for the first time, Windows may display a security warning and prevent the application from launching. If prompted, select `Run anyway` (if available) to proceed. Otherwise, check your Windows security settings and allow the application to run.

2. Click `Select folder` and select the directory containing your confocal CZI files.

3. A `metadata.csv` file will be automatically generated in the selected directory. Open this file and verify that the *\<grouping>* and *\<ordering>* information are correct. Both fields can be modified manually if necessary.

> The metadata file contains the following columns:
> - dirname: Directory path of the selected folder.
> - basename: Filename of each CZI image.
> - grouping: Integer identifier used to assign segmented images to different groups. This field can be modified manually.
> - ordering: Specifies the spatial arrangement of images within each group. This field can be modified manually.

4. Click `Select folder` again to reload the directory and its updated metadata. The program will then display the number of CZI files detected.

5. Select either `Run local` or `Run global` to start the analysis.

> - `Run local`: Calculates the RO index for each individual image before image mosaicking. Both pre-mosaic images and the final mosaic images will be generated. This option provides higher-resolution signals at the expense of biological realism.
> - `Run global`: Performs image mosaicking first and calculates the RO index using the resulting mosaic. Only the final mosaic images will be generated. This option offers lower sensitivity in exchange for more biologically realistic results.

<div style='page-break-after: always;'></div>

## 3. Output Structure

The output directory is automatically generated alongside the selected input directory. It has the same folder name, with the prefix `OUT_` added. Both `mosaic` and `pre_mosaic` directories (when applicable) contain the following five subdirectories:

| Subdirectory | Description                                                                                           |
| :------:     | :---------------                                                                                      |
| 405 nm       | Extracted images from the 405 nm channel of the original CZI files.                                   |
| 488 nm       | Extracted images from the 488 nm channel of the original CZI files.                                   |
| PI           | Extracted cell-boundary images from the PI channel.                                                   |
| RO           | Computed RO-index images. Use these images for subsequent data extraction and quantitative analysis.  |
| RO_LUT       | For RO-index visualization only, DO NOT use these images for quantitative analysis.                   |
|||

### Interpretation of the RO Index

Briefly, the RO-index is calculated as:

$$ RO = \frac{405 nm - 488 nm}{405 nm + 488 nm} $$

therefore, the theoretical RO-index range is &minus;1 &le; RO &le; 1:

> - &minus;1: Fully reduced state.
> - 0: Intermediate redox state.
> - 1: Fully oxidized state.

For subsequent quantitative analysis, always use the images in the RO directory rather than those in RO_LUT. The latter are color-mapped representations intended solely for visualization.

## 4. Data Extraction and Interpretation

For a basic assessment of tissue redox status, drawing a line across the region of interest or selecting a polygonal region and measuring its average RO-index value may be sufficient.

The average RO-index can be interpreted as follows:

> - Negative average RO-index: The selected tissue region tends toward a more reduced state.
> - Positive average RO-index: The selected tissue region tends toward a more oxidized state.
> - Average RO-index close to zero: The selected tissue region exhibits an intermediate redox state.


<br><hr><h2 style="text-align: center">Done !!!</h2><hr>
<div style='page-break-after: always;'></div>

# Example

![Example](./ro-index.jpg)

<br>

# Bug Reports

If you encounter any issues, bugs, or unexpected behavior while using this program, please report them via the [Issues page](https://github.com/P10911004-NPUST/rootpheno/issues). Alternatively, you can contact me directly at <b style='color: blue;'>p10911004@gmail.com</b>.

# References

<div style="padding-left: 2em; text-indent: -2em; text-align: justify">

Lai, J.-K. (2026). rootpheno: A Python toolkit for plant root phenotyping (Version 0.0.2) [Computer software]. Zenodo. <a href='https://doi.org/10.5281/zenodo.24808747'>https://doi.org/10.5281/zenodo.24808747</a>

Hsiao, Y., Lai, J., Shiue, S., & Yamada, M. (2026). RGF signaling bridges root development and nonlethal thermal stress adaptation. *New Phytologist, 251*(5), 2656–2671. <a href='https://doi.org/10.1111/nph.71392'>https://doi.org/10.1111/nph.71392</a>

Meyer, A. J., Brach, T., Marty, L., Kreye, S., Rouhier, N., Jacquot, J., & Hell, R. (2007). Redox‐sensitive GFP in Arabidopsis thaliana is a quantitative biosensor for the redox potential of the cellular glutathione redox buffer. The Plant Journal, 52(5), 973–986. https://doi.org/10.1111/j.1365-313X.2007.03280.x

</div>
