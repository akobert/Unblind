import ROOT
from ROOT import *
import os
from array import array
import math
from math import *
import sys
import glob
import csv
import ctypes
from ctypes import *
import XRootD
from pyxrootd import client
import numpy as np

from drawRData import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	ifile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M10_UL_nano_2017_merged.root"
	ifile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M25_UL_nano_2017_merged.root"
	ifile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M50_UL_nano_2017_merged.root"
	ifile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M75_UL_nano_2017_merged.root"
	ifile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/WGamma_UL_nano_2017_merged.root"
	ifile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/ZGamma_UL_nano_2017_merged.root"
	ifile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/GJ_UL_2017.root"
	ifile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/TTBar_UL_nano_2017_merged.root"
	ifile9 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/Data_UL_2017.root"
	ifile10 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/QCD_UL_2017.root"
	
	ifile_sig20 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M20_UL_nano_2017_merged.root"
	ifile_sig100 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M100_UL_nano_2017_merged.root"
	ifile_sig125 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M125_UL_nano_2017_merged.root"
	ifile_sig150 = "/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2017/NanoTool_UL_ParticleNet/M150_UL_nano_2017_merged.root"

	name = "2017_ParticleNet"
	ofile = "2017_ParticleNet_plots.root"
	RData = drawRData(name, ifile1, ifile2, ifile3, ifile4, ifile5, ifile6, ifile7, ifile8, ifile9, ifile10, ifile_sig20, ifile_sig100, ifile_sig125, ifile_sig150, ofile)
	print("Kinematic Drawing Finished")
