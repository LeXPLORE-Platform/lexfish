#!/usr/bin/env python
# coding: utf-8

# please put the file lexfish_functions.py in the same folder as this notebook (or you need to specify where the file is)

# this notebook and lexfish_functions.py mostly uses the functions described under https://echopype.readthedocs.io/en/v0.5.0/process.html

# In[ ]:


import fsspec
import xarray as xr
import matplotlib.pyplot as plt
import hvplot.xarray
import numpy as np
import pandas as pd
import xarray as xr
import netCDF4
import os
import datetime
import matplotlib.pyplot as plt 
from os import path
from matplotlib import cm
import echopype as ep
from echopype import open_raw
from lexfish_functions import *


# Author: Martin Wegmann, martinwegmann@pm.me
#     
# Goal: Convert multiple .raw files automatically into something more convenient and stores the data as netcdf files
#     
# Date: December 2022

# # Define where the .raw data is

# In[ ]:


lexfish_folder="/Volumes/lexplore_hd/lexfish/non_corrupt_files/"


# # Compute TS

# ### Looks into the folder where the data is and creates a new folder

# In[ ]:


input_ts,output_ts,output_folder_ts=create_output_files(lexfish_folder,tag="TS")


# ### Creates true time resolution TS

# In[ ]:


raw_to_TS_nc(input_ts,output_ts)


# ### Creates time average TS

# In[ ]:


# there might be an issue with this where it doesnt really change the time resolution and it is fixed to 1 min?
raw_to_TS_timmean_nc(input_ts,output_ts,time="1min")


# # Compute mean bin SV

# ### Looks into the folder where the data is and creates a new folder

# In[ ]:


input_mvbs,output_mvbs,output_folder_mvbs=create_output_files(lexfish_folder,tag="MVBS")


# ### Creates time and depth average Sv

# In[ ]:


raw_to_MVBS_nc(input_mvbs,output_mvbs,depth_resolution=0.5,time_resolution="60s")


# # Compute Sv

# ### Looks into the folder where the data is and creates a new folder

# In[ ]:


input_sv,output_sv,output_folder_sv=create_output_files(lexfish_folder,tag="SV")


# ### Creates true time resolution Sv

# In[ ]:


raw_to_SV_nc(input_files,output_files)


# # read in the new .nc data, module it and plot it

# In[ ]:


output_folder_mvbs


# In[ ]:


data=readin_nc(output_folder_ts)


# ## Modification example: Daily averaging

# In[ ]:


# you can use any kind of temporal resolution from seconds to years
data_1d=data.resample(ping_time='1d').mean()
data_1d


# ## Plotting example: MVBS

# In[ ]:


# interactive


data["Sv"].sel(frequency_nominal=70000).hvplot.image(
    x='ping_time', y='depth', 
    color='Sv', rasterize=True, 
    cmap='viridis', clim=(-80, -40),
    xlabel='Time (UTC)',
    ylabel='Depth (m)'
).options(width=800,height=600, invert_yaxis=False)


# In[ ]:


# non-interactive

fig, ax = plt.subplots(figsize=(20,10))
data["Sv"].sel(frequency_nominal=70000).transpose().plot(vmin=-80,vmax=-40)

