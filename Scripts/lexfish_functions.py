#!/usr/bin/env python
# coding: utf-8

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


# In[ ]:


def swap_chan(ds: xr.Dataset) -> xr.Dataset:
    """ Function to replace the channel dimension and coordinate with the 
        frequency_nominal variable containing actual frequency values. 
        Note that this step is possible only because there are 
        no duplicated frequencies present.
    """
    return (
        ds
        .set_coords('frequency_nominal')
        .swap_dims({"channel": "frequency_nominal"})
        .reset_coords('channel')
    )


# In[ ]:


def create_output_files(input_folder,tag="MVBS"):
    if tag=="MVBS":
        output_folder=input_folder+"MVSB_netcdf_files/"
    if tag=="SV":
        output_folder=input_folder+"SV_netcdf_files/"
    if tag=="TS":
        output_folder=input_folder+"TS_netcdf_files/"
    if path.exists(output_folder):
        print("Your output folder will be: "+output_folder)
    else:
        os.makedirs(output_folder, exist_ok=False)
        print("Your output folder will be: "+output_folder)
    lexfish_files=[]
    for i in range(len(os.listdir(input_folder))):
        if os.listdir(input_folder)[i].endswith(".raw"):
            lexfish_files.append(input_folder+os.listdir(input_folder)[i])
    print("Amount of .raw files in the input folder: "+str(len(lexfish_files)))
    lexfish_files_nc=[]
    for file in lexfish_files:
        source_split=file.split(".raw")
        new=source_split[0]+".nc"
        nc_split=new.split("/D")
        new=output_folder+nc_split[1]
        lexfish_files_nc.append(new)
    if path.exists(lexfish_files_nc[0]):
        start=len(os.listdir(output_folder))
        print("Amount of .nc files already created: "+str(start))
    else:
        start=0
    lexfish_files=lexfish_files[start:]
    lexfish_files_nc=lexfish_files_nc[start:]
    return lexfish_files,lexfish_files_nc,output_folder


# In[ ]:


def raw_to_MVBS_nc(input_files,output_files,depth_resolution,time_resolution):
    for i in range(len(input_files)):
        print(i)
        print("Currently reading: "+ input_files[i])

        ed = open_raw(input_files[i], sonar_model='EK80',storage_options={'anon': True})
        Sv_ds = ep.calibrate.compute_Sv(ed,waveform_mode="CW",encode_mode="power")
        ed = None
        MVBS_ds = ep.preprocess.compute_MVBS(Sv_ds,range_meter_bin=depth_resolution,ping_time_bin=time_resolution)
        Sv_ds = None
        MVBS_ds = MVBS_ds.pipe(swap_chan)
        MVBS_ds = MVBS_ds.swap_dims({'echo_range': 'depth'})  # set depth as data dimension
        MVBS_ds.coords['depth'] = (MVBS_ds.coords['depth'] * depth_resolution * -1)
        print("Writing to: "+ output_files[i])
        MVBS_ds.to_netcdf(output_files[i])
        MVBS_ds = None
    return print("All raw files converted to MVBS netcdf files")

def raw_to_SV_nc(input_files,output_files):
    for i in range(len(input_files)):
        print(i)
        print("Currently reading: "+ input_files[i])

        ed = open_raw(input_files[i], sonar_model='EK80',storage_options={'anon': True})
        Sv_ds = ep.calibrate.compute_Sv(ed,waveform_mode="CW",encode_mode="power")
        ed = None
        print("Writing to: "+ output_files[i])
        Sv_ds.to_netcdf(output_files[i])
        Sv_ds = None
    return print("All raw files converted to SV netcdf files")


def raw_to_TS_nc(input_files,output_files):
    for i in range(len(input_files)):
        print(i)
        print("Currently reading: "+ input_files[i])
        ed = open_raw(input_files[i], sonar_model='EK80',storage_options={'anon': True})
        Ts_ds = ep.calibrate.compute_TS(ed,waveform_mode="CW",encode_mode="power")
        ed = None
        print("Writing to: "+ output_files[i])
        Ts_ds.to_netcdf(output_files[i])
        Ts_ds = None
    return print("All raw files converted to TS netcdf files")


def raw_to_TS_timmean_nc(input_files,output_files,time="1min"):
    for i in range(len(input_files)):
        print(i)
        print("Currently reading: "+ input_files[i])
        ed = open_raw(input_files[i], sonar_model='EK80',storage_options={'anon': True})
        Ts_ds = ep.calibrate.compute_TS(ed,waveform_mode="CW",encode_mode="power")
        Ts_ds_lowres =Ts_ds.resample(ping_time=time).mean()
        Ts_ds = None
        ed = None
        print("Writing to: "+ output_files[i])
        Ts_ds_lowres.to_netcdf(output_files[i])
        Ts_ds_lowres = None
    return print("All raw files converted to TS netcdf files")



#Compute point backscattering strength (Sp) from raw data.

# In[ ]:


def readin_nc(output_folder):
    lexfish_files_nc=[]
    for i in range(len(os.listdir(output_folder))):
        if os.listdir(output_folder)[i].endswith(".nc"):
            lexfish_files_nc.append(output_folder+os.listdir(output_folder)[i])
    lexfish_files_nc=sorted(lexfish_files_nc)
    data=xr.open_mfdataset(lexfish_files_nc,combine="nested",concat_dim="ping_time")
    return data
    

