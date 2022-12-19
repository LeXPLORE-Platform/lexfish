# LéXFISH

This is the repository for the post processing scripts of LéXFISH echo sounder data.

The project description and contacts can be found here: https://lexplore.info/current-projects/lexfish/

# Goal of the notebooks and scripts

The goal of the notebooks and scripts in this repository is to find a way how to convert and post-process multiple .raw files into something more convenient, in our case .nc files. These .nc files can then be easily further modified by using xarray and its post-processing and plotting options. 

The netcdf files can contain for example Target Strength (TS) or Mean Backscattering (Sv) information in addition to a wealth of metadata information. 

Some of the parameters in the scripts might be specific to the LéXFISH data and might not applicable for other .raw data sets. 

## Author
The author of the scripts and notebooks is Martin Wegmann.

## Installation
In order to use the .py scripts you need python and the libraries indicated in the beginning of the script. 
In order to use the .ipynb notebooks, you need to install jupyter notebook in addition to python. 

## Usage
The example.raw file can be any .raw file from the LéXFISH data set. The file list_of_corrupt_raw_files.txt contains a list of files that could not be opened and/or modified by the scripts stored here. The reason for this behavior is unknown as of December 2022.

## Authors and acknowledgment
Thanks to the authors of the data and the echopype authors for getting the code right.
