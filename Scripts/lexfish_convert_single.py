#!/usr/bin/env python
# coding: utf-8

# In[1]:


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


# Author: Martin Wegmann, martinwegmann@pm.me
#     
# Goal: Convert .raw files into something more convenient
#     
# Date: December 2022

# # Read in a single .raw file

# for details about the functions see https://echopype.readthedocs.io/en/v0.5.0/process.html

# There might be more functions interesting for you that you can find under that link above

# the echopype functions turn the data contained in the .raw into an xarray object

# In[2]:


lexfish_folder="/Volumes/lexplore_hd/lexfish/"


# In[3]:


# read in .raw and define the sonar model
ed = open_raw(lexfish_folder+"example.raw", sonar_model='EK80',storage_options={'anon': True})

ed


# In[4]:


# compute the target strength TS with the wave form CW and the encode mode power
Ts_ds = ep.calibrate.compute_TS(ed,waveform_mode="CW",encode_mode="power")

Ts_ds


# In[5]:


# compute the reflectance Sv with the wave form CW and the encode mode power
Sv_ds = ep.calibrate.compute_Sv(ed,waveform_mode="CW",encode_mode="power")

Sv_ds


# In[6]:


# create a mean over a time and a depth bin, here 0.5 meter and 1 minute
MVBS_ds = ep.preprocess.compute_MVBS(Sv_ds,range_meter_bin=0.5,ping_time_bin="1min")# 

MVBS_ds


# In[7]:


# save the new file
MVBS_ds.to_netcdf(lexfish_folder+"new_file.nc")


# There are lots of programs to open and view a netcdf file, e.g. Panoply, NCVIEW etc etc

# If you want to open the new_file.nc you can use

# In[8]:


new_file=xr.open_dataset(lexfish_folder+"new_file.nc")
new_file


# In[11]:


# non-interactive

fig, ax = plt.subplots(figsize=(20,10))
new_file.Sv.sel(channel='GPT 0090720604ec-1 ES70-7C').transpose().plot(vmin=-80,vmax=-40)


# In[ ]:




