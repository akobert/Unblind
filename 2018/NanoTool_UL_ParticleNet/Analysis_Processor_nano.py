#
import ROOT
RDF = ROOT.ROOT.RDataFrame
#ROOT.ROOT.EnableImplicitMT()
from ROOT import *
import sys,os
from array import array
import math
import numpy as np

#determines cutoff bin for value of rho or pt for N2DDT plotting
def bin_num(self, val, i):
	if i == 1:      #Rho Value
		#if val>-2 or val<-7:
		#       print("bin_num error, val: ", val)
		return int(((val+8.0)*2.0)+1)
	elif i == 2:     #Pt Value
		#if val>2000 or val<100:
		#       print("bin_num error, val: ", val)
		return int(((val)/50.0)+1)

def Proj(i, j, n2_bin, temp, t1):
	for x in range (n2_bin):
		temp.SetBinContent(x+1, t1.GetBinContent(i+1,j+1,x+1))


def Rho(msoft, pt):
	print(type(msoft))
	print(type(pt))
	return math.log(math.pow(msoft, 2)/math.pow(pt, 2))


def DDTpass(cut_hist, n2, pt, msoft):
	if n2 - cut_hist.GetBinContent(self.bin_num(Rho(msoft, pt) ,1), self.bin_num(pt,2)) < 0:
		return true
	else:
		return false

#def DDT(cut_hist, n2, pt, msoft, rdf):

#	ddt =  n2 - cut_hist.GetBinContent(bin_num(Rho(float(msoft), float(pt)) ,1), bin_num(float(pt),2))

#	return rdf.Define("ddt", ddt)



def DataPro(sample, fname):

	gROOT.SetBatch(True)

	ofile = ROOT.TFile("/home/akobert/CMSSW_11_1_0_pre7/src/Unblind/2018/NanoTool_UL_ParticleNet/output/RData_" + fname + ".root", "RECREATE")
	#ofile = ROOT.TFile("/cms/akobert/Condor_Output/RData_" + fname + ".root", "RECREATE")
	ofile.cd()

#	ROOT.ROOT.EnableImplicitMT()


#	rho_bins = cut_hist.GetNbinsX()
#	pt_bins = cut_hist.GetNbinsY()

		

	h1 = TH1F("h1", "N2", 50, 0, 0.5)
	h2 = TH1F("h2", "Softdrop Mass", 40, 0, 200)
        h2_1 = TH1F("h2_1", "Thin Softdrop Mass", 200, 0, 200)
        h2_2 = TH1F("h2_2", "Thin (Uncorrected) Softdrop Mass", 200, 0, 200)
	h4 = TH1F("h4", "Photon pT", 100, 0, 1000)
	h5 = TH1F("h5", "Jet pT", 100, 0, 1000)
        h5_1 = TH1F("h5_1", "Thin Jet pT", 400, 0, 2000)
	h6 = TH1F("h6", "Jet Eta", 70, -3, 3)
	h7 = TH1F("h7", "Rho", 28, -8, -1)
	h8 = TH1F("h8", "Photon Eta", 60, -3, 3)
#	h9 = TH1F("h9", "N2DDT", 100, -.5, .5)
	
#	h11 = TH2F("n2_n2ddt", "N2 vs. N2DDT", 50, 0, 0.5, 100, -.5, .5)
	h14 = TH2F("n2_soft", "N2 vs. Softdrop Mass", 100, 0, 1, 40, 0, 200)
	h14_1 = TH2F("soft_n2", "Softdrop Mass vs. N2", 40, 0, 200, 100, 0, 1)
#	h15 = TH2F("n2ddt_soft", "N2DDT vs. Softdrop Mass", 100, -.5, .5, 40, 0, 200)
#	h15_1 = TH2F("soft_n2ddt", "Softdrop Mass vs. N2DDT", 40, 0, 200, 100, -.5, .5)
	
	h16 = TH2F("rho_soft", "Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200)
	h16_1 = TH2F("rho_soft_extra", "Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200) # Same plot with rho cut removed
	h17 = TH2F("rho_soft_pass", "Passing AllQQ >= 0.95 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200)
	h18 = TH2F("rho_soft_fail", "Failing AllQQ < 0.95 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200)
	h19 = TH2F("n2_pt", "N2 vs. Jet pT", 100, 0, 1.0, 400, 0, 2000)
	h19_1 = TH2F("pt_n2", "Jet pT vs. N2", 400, 0, 2000, 100, 0, 1)
#	h20 = TH2F("n2ddt_pt", "N2DDT vs. Jet pT", 100, -.5, .5, 400, 0, 2000)
#	h20_1 = TH2F("pt_n2ddt", "Jet pT vs. N2DDT", 400, 0, 2000, 100, -.5, .5)

 	h21 = TH2F("jet_pt_soft_pass", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200)
        h21_1 = TH2F("jet_pt_soft_total", "Total Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200)
        h23 = TH2F("jet_pt_soft_fail", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200)


	h24 = TH2F("jet_pt_rho_pass", "Passing AllQQ >= 0.95 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1)
	h25 = TH2F("jet_pt_rho_fail", "Failing AllQQ < 0.95 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1)

        ROOT.gInterpreter.Declare("Double_t widebins4[16] = {0, 120, 130, 145, 160, 180, 200, 250, 300, 400, 500, 700, 900, 1200, 1500, 2000};")
        h29_w = TH2F("jet_pt_soft_pass_wide4", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200)
        h30_w = TH2F("jet_pt_soft_total_wide4", "Total Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200)
        h31_w = TH2F("jet_pt_soft_fail_wide4", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200)

        h32_w = TH2F("jet_pt_soft_pass_wide4_wide", "Wide Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200)
        h33_w = TH2F("jet_pt_soft_total_wide4_wide", "Wide Total Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200)
        h34_w = TH2F("jet_pt_soft_fail_wide4_wide", "Wide Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200)


        h35_w = TH2F("jet_pt_rho_pass_wide4_thin", "Passing AllQQ >= 0.95 Jet pT vs. Rho", 15, widebins4, 28, -8, -1)
        h36_w = TH2F("jet_pt_rho_total_wide4_thin", "Total Jet pT vs. Rho", 15, widebins4, 28, -8, -1)
        h37_w = TH2F("jet_pt_rho_fail_wide4_thin", "Failing AllQQ < 0.95 Jet pT vs. Rho", 15, widebins4, 28, -8, -1)

        ROOT.gInterpreter.Declare("Double_t widebins5[20] = {0, 120, 130, 140, 150, 160, 170, 180, 190, 200, 225, 250, 300, 400, 500, 700, 900, 1200, 1500, 2000};")
      	h38_w = TH2F("jet_pt_soft_pass_wide5_wide", "Passing Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200)
        h39_w = TH2F("jet_pt_soft_total_wide5_wide", "Total Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200)
        h40_w = TH2F("jet_pt_soft_fail_wide5_wide", "Failing Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200)
        
	ROOT.gInterpreter.Declare("Double_t widebins6[18] = {0, 120, 130, 140, 155, 170, 185, 200, 220, 250, 300, 400, 500, 700, 900, 1200, 1500, 2000};")
      	h41_w = TH2F("jet_pt_soft_pass_wide6_wide", "Passing Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200)
        h42_w = TH2F("jet_pt_soft_total_wide6_wide", "Total Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200)
        h43_w = TH2F("jet_pt_soft_fail_wide6_wide", "Failing Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200)
	
	ROOT.gInterpreter.Declare("Double_t widebins7[11] = {0, 120, 140, 170, 220, 300, 400, 550, 700, 1200, 2000};")
      	h44_w = TH2F("jet_pt_soft_pass_wide7_wide", "Passing Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200)
        h45_w = TH2F("jet_pt_soft_total_wide7_wide", "Total Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200)
        h46_w = TH2F("jet_pt_soft_fail_wide7_wide", "Failing Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200)
	ROOT.gInterpreter.Declare("Double_t widebins8[9] = {0, 120, 170, 220, 300, 400, 700, 1200, 2000};")
      	h47_w = TH2F("jet_pt_soft_pass_wide8_wide", "Passing Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h48_w = TH2F("jet_pt_soft_total_wide8_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w = TH2F("jet_pt_soft_fail_wide8_wide", "Failing Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
	ROOT.gInterpreter.Declare("Double_t widebins9[13] = {0, 120, 145, 170, 195, 220, 250, 300, 400, 500, 700, 1200, 2000};")
      	h50_w = TH2F("jet_pt_soft_pass_wide9_wide", "Passing Jet pT vs. Softdrop Mass", 12, widebins9, 40, 0, 200)
        h51_w = TH2F("jet_pt_soft_total_wide9_wide", "Total Jet pT vs. Softdrop Mass", 12, widebins9, 40, 0, 200)
        h52_w = TH2F("jet_pt_soft_fail_wide9_wide", "Failing Jet pT vs. Softdrop Mass", 12, widebins9, 40, 0, 200)
	
	ROOT.gInterpreter.Declare("Double_t widebins10[9] = {0, 120, 170, 220, 300, 400, 500, 1200, 2000};")
      	h53_w = TH2F("jet_pt_soft_pass_wide10_wide", "Passing Jet pT vs. Softdrop Mass", 8, widebins10, 40, 0, 200)
        h54_w = TH2F("jet_pt_soft_total_wide10_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins10, 40, 0, 200)
        h55_w = TH2F("jet_pt_soft_fail_wide10_wide", "Failing Jet pT vs. Softdrop Mass", 8, widebins10, 40, 0, 200)
	
	ROOT.gInterpreter.Declare("Double_t widebins11[11] = {0, 120, 145, 170, 195, 220, 255, 360, 500, 1000, 2000};")
      	h56_w = TH2F("jet_pt_soft_pass_wide11_wide", "Passing Jet pT vs. Softdrop Mass", 10, widebins11, 40, 0, 200)
        h57_w = TH2F("jet_pt_soft_total_wide11_wide", "Total Jet pT vs. Softdrop Mass", 10, widebins11, 40, 0, 200)
        h58_w = TH2F("jet_pt_soft_fail_wide11_wide", "Failing Jet pT vs. Softdrop Mass", 10, widebins11, 40, 0, 200)


	# New 2018 pT binning
        ROOT.gInterpreter.Declare("Double_t widebins12[9] = {0, 120, 135, 150, 170, 200, 700, 1000, 2000};")
      	h59_w = TH2F("jet_pt_soft_pass_wide12_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h60_w = TH2F("jet_pt_soft_total_wide12_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w = TH2F("jet_pt_soft_fail_wide12_wide", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)

        ROOT.gInterpreter.Declare("Double_t widebins13[8] = {0, 120, 140, 160, 195, 700, 1000, 2000};")
      	h62_w = TH2F("jet_pt_soft_pass_wide13_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h63_w = TH2F("jet_pt_soft_total_wide13_wide", "Total Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w = TH2F("jet_pt_soft_fail_wide13_wide", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)

        ROOT.gInterpreter.Declare("Double_t widebins14[9] = {0, 120, 150, 180, 210, 260, 700, 1000, 2000};")
      	h65_w = TH2F("jet_pt_soft_pass_wide14_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h66_w = TH2F("jet_pt_soft_total_wide14_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w = TH2F("jet_pt_soft_fail_wide14_wide", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)

        ROOT.gInterpreter.Declare("Double_t widebins15[8] = {0, 120, 160, 200, 255, 700, 1000, 2000};")
      	h68_w = TH2F("jet_pt_soft_pass_wide15_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h69_w = TH2F("jet_pt_soft_total_wide15_wide", "Total Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w = TH2F("jet_pt_soft_fail_wide15_wide", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)

 	# Additional Plots
	h71 = TH2F("pho_pt_jet_pt_pass", "Passing Photon pT vs. Jet pT", 90, 100, 1000, 90, 100, 1000)
        h72 = TH2F("pho_pt_jet_pt_total", "Photon pT vs. Jet pT", 90, 100, 1000, 90, 100, 1000)
        h73 = TH2F("pho_pt_jet_pt_fail", "Failing Photon pT vs. Jet pT", 90, 100, 1000, 90, 100, 1000)



	# Widebins with Alternate PN Passing Scores (wide8, wide12, wide13, wide14, wide15 in PN > 0.8, 0.85, 0.9, 0.91, 0.92, 0.93, 0.94)
      	h47_w_PN80 = TH2F("jet_pt_soft_pass_wide8_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN80 = TH2F("jet_pt_soft_fail_wide8_wide_PN80", "Failing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h47_w_PN85 = TH2F("jet_pt_soft_pass_wide8_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN85 = TH2F("jet_pt_soft_fail_wide8_wide_PN85", "Failing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h47_w_PN90 = TH2F("jet_pt_soft_pass_wide8_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN90 = TH2F("jet_pt_soft_fail_wide8_wide_PN90", "Failing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h47_w_PN91 = TH2F("jet_pt_soft_pass_wide8_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN91 = TH2F("jet_pt_soft_fail_wide8_wide_PN91", "Failing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h47_w_PN92 = TH2F("jet_pt_soft_pass_wide8_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN92 = TH2F("jet_pt_soft_fail_wide8_wide_PN92", "Failing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h47_w_PN93 = TH2F("jet_pt_soft_pass_wide8_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN93 = TH2F("jet_pt_soft_fail_wide8_wide_PN93", "Failing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h47_w_PN94 = TH2F("jet_pt_soft_pass_wide8_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_PN94 = TH2F("jet_pt_soft_fail_wide8_wide_PN94", "Failing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)

      	h59_w_PN80 = TH2F("jet_pt_soft_pass_wide12_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN80 = TH2F("jet_pt_soft_fail_wide12_wide_PN80", "Failing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
      	h59_w_PN85 = TH2F("jet_pt_soft_pass_wide12_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN85 = TH2F("jet_pt_soft_fail_wide12_wide_PN85", "Failing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
      	h59_w_PN90 = TH2F("jet_pt_soft_pass_wide12_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN90 = TH2F("jet_pt_soft_fail_wide12_wide_PN90", "Failing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
      	h59_w_PN91 = TH2F("jet_pt_soft_pass_wide12_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN91 = TH2F("jet_pt_soft_fail_wide12_wide_PN91", "Failing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
      	h59_w_PN92 = TH2F("jet_pt_soft_pass_wide12_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN92 = TH2F("jet_pt_soft_fail_wide12_wide_PN92", "Failing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
      	h59_w_PN93 = TH2F("jet_pt_soft_pass_wide12_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN93 = TH2F("jet_pt_soft_fail_wide12_wide_PN93", "Failing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
      	h59_w_PN94 = TH2F("jet_pt_soft_pass_wide12_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)
        h61_w_PN94 = TH2F("jet_pt_soft_fail_wide12_wide_PN94", "Failing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200)

      	h62_w_PN80 = TH2F("jet_pt_soft_pass_wide13_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN80 = TH2F("jet_pt_soft_fail_wide13_wide_PN80", "Failing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
      	h62_w_PN85 = TH2F("jet_pt_soft_pass_wide13_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN85 = TH2F("jet_pt_soft_fail_wide13_wide_PN85", "Failing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
      	h62_w_PN90 = TH2F("jet_pt_soft_pass_wide13_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN90 = TH2F("jet_pt_soft_fail_wide13_wide_PN90", "Failing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
      	h62_w_PN91 = TH2F("jet_pt_soft_pass_wide13_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN91 = TH2F("jet_pt_soft_fail_wide13_wide_PN91", "Failing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
      	h62_w_PN92 = TH2F("jet_pt_soft_pass_wide13_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN92 = TH2F("jet_pt_soft_fail_wide13_wide_PN92", "Failing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
      	h62_w_PN93 = TH2F("jet_pt_soft_pass_wide13_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN93 = TH2F("jet_pt_soft_fail_wide13_wide_PN93", "Failing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
      	h62_w_PN94 = TH2F("jet_pt_soft_pass_wide13_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)
        h64_w_PN94 = TH2F("jet_pt_soft_fail_wide13_wide_PN94", "Failing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200)

      	h65_w_PN80 = TH2F("jet_pt_soft_pass_wide14_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN80 = TH2F("jet_pt_soft_fail_wide14_wide_PN80", "Failing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
      	h65_w_PN85 = TH2F("jet_pt_soft_pass_wide14_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN85 = TH2F("jet_pt_soft_fail_wide14_wide_PN85", "Failing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
      	h65_w_PN90 = TH2F("jet_pt_soft_pass_wide14_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN90 = TH2F("jet_pt_soft_fail_wide14_wide_PN90", "Failing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
      	h65_w_PN91 = TH2F("jet_pt_soft_pass_wide14_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN91 = TH2F("jet_pt_soft_fail_wide14_wide_PN91", "Failing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
      	h65_w_PN92 = TH2F("jet_pt_soft_pass_wide14_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN92 = TH2F("jet_pt_soft_fail_wide14_wide_PN92", "Failing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
      	h65_w_PN93 = TH2F("jet_pt_soft_pass_wide14_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN93 = TH2F("jet_pt_soft_fail_wide14_wide_PN93", "Failing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
      	h65_w_PN94 = TH2F("jet_pt_soft_pass_wide14_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)
        h67_w_PN94 = TH2F("jet_pt_soft_fail_wide14_wide_PN94", "Failing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200)

      	h68_w_PN80 = TH2F("jet_pt_soft_pass_wide15_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN80 = TH2F("jet_pt_soft_fail_wide15_wide_PN80", "Failing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
      	h68_w_PN85 = TH2F("jet_pt_soft_pass_wide15_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN85 = TH2F("jet_pt_soft_fail_wide15_wide_PN85", "Failing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
      	h68_w_PN90 = TH2F("jet_pt_soft_pass_wide15_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN90 = TH2F("jet_pt_soft_fail_wide15_wide_PN90", "Failing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
      	h68_w_PN91 = TH2F("jet_pt_soft_pass_wide15_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN91 = TH2F("jet_pt_soft_fail_wide15_wide_PN91", "Failing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
      	h68_w_PN92 = TH2F("jet_pt_soft_pass_wide15_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN92 = TH2F("jet_pt_soft_fail_wide15_wide_PN92", "Failing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
      	h68_w_PN93 = TH2F("jet_pt_soft_pass_wide15_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN93 = TH2F("jet_pt_soft_fail_wide15_wide_PN93", "Failing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
      	h68_w_PN94 = TH2F("jet_pt_soft_pass_wide15_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
        h70_w_PN94 = TH2F("jet_pt_soft_fail_wide15_wide_PN94", "Failing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)



	h47 = TH1F("h47", "Number of Good Reconstructed Primary Verticies", 70, 0, 70)

        h50 = TH1F("ak4_eta", "AK4 Jet Eta", 70, -3, 3)
        h51 = TH1F("ak4_phi", "AK4 Jet Phi", 80, -4, 4)
        h52 = TH1F("ak4_njet", "AK4 nJet", 25, 0, 25)
        h53 = TH1F("ak4_btag", "AK4 BTag", 200, -1, 1)

        h54 = TH1F("METPT", "MET pT", 200, 0, 200)
        h55 = TH1F("MET_Et", "MET ET", 200, 0, 200)
        h56 = TH1F("PuppiMETPT", "PuppiMET pT", 200, 0, 200)
        h57 = TH1F("PuppiMET_Et", "PuppiMET ET", 200, 0, 200)


        #With PUPPI MET cut
        h58 = TH1F("ak4_eta_met", "AK4 Jet Eta with PUPPI MET cut", 70, -3, 3)
        h59 = TH1F("ak4_phi_met", "AK4 Jet Phi with PUPPI MET cut", 80, -4, 4)
        h60 = TH1F("ak4_njet_met", "AK4 nJet with PUPPI MET cut", 25, 0, 25)
        h61 = TH1F("ak4_btag_met", "AK4 BTag with PUPPI MET cut", 200, -1, 1)
	
	h65 = TH2F("eta_pho_pt", "Eta vs. Photon pT", 70, -3, 3, 100, 0, 1000)
	
	h80 = TH1F("HT", "AK4 HT", 1000, 0, 5000)
	h81 = TH1F("HT_AK8", "AK8 HT", 1000, 0, 5000)
	
	h90 = TH1F("h90", "AK4 Jet pT", 200, 0, 2000)

	# Retrain
	h17_r = TH2F("rho_soft_pass_r", "Passing Retrain AllQQ >= 0.15 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200)
	h18_r = TH2F("rho_soft_fail_r", "Failing Retrain AllQQ < 0.15 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200)

 	h21_r = TH2F("jet_pt_soft_pass_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200)
        h23_r = TH2F("jet_pt_soft_fail_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200)


	h24_r = TH2F("jet_pt_rho_pass_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1)
	h25_r = TH2F("jet_pt_rho_fail_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1)

        h29_w_r = TH2F("jet_pt_soft_pass_wide4_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200)
        h31_w_r = TH2F("jet_pt_soft_fail_wide4_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200)

        h32_w_r = TH2F("jet_pt_soft_pass_wide4_wide_r", "Wide Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200)
        h34_w_r = TH2F("jet_pt_soft_fail_wide4_wide_r", "Wide Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200)


        h35_w_r = TH2F("jet_pt_rho_pass_wide4_thin_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Rho", 15, widebins4, 28, -8, -1)
        h37_w_r = TH2F("jet_pt_rho_fail_wide4_thin_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Rho", 15, widebins4, 28, -8, -1)

      	h38_w_r = TH2F("jet_pt_soft_pass_wide5_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200)
        h40_w_r = TH2F("jet_pt_soft_fail_wide5_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200)
        
      	h41_w_r = TH2F("jet_pt_soft_pass_wide6_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200)
        h43_w_r = TH2F("jet_pt_soft_fail_wide6_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200)
	
      	h44_w_r = TH2F("jet_pt_soft_pass_wide7_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200)
        h46_w_r = TH2F("jet_pt_soft_fail_wide7_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200)
      	h47_w_r = TH2F("jet_pt_soft_pass_wide8_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
        h49_w_r = TH2F("jet_pt_soft_fail_wide8_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200)
      	h50_w_r = TH2F("jet_pt_soft_pass_wide9_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 12, widebins9, 40, 0, 200)
        h52_w_r = TH2F("jet_pt_soft_fail_wide9_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 12, widebins9, 40, 0, 200)
	
      	h53_w_r = TH2F("jet_pt_soft_pass_wide10_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 8, widebins10, 40, 0, 200)
        h55_w_r = TH2F("jet_pt_soft_fail_wide10_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 8, widebins10, 40, 0, 200)
	
      	h56_w_r = TH2F("jet_pt_soft_pass_wide11_wide_r", "Passing Retrain Jet pT vs. Softdrop Mass", 10, widebins11, 40, 0, 200)
        h58_w_r = TH2F("jet_pt_soft_fail_wide11_wide_r", "Failing Retrain Jet pT vs. Softdrop Mass", 10, widebins11, 40, 0, 200)





	
	# Systematics Histograms
        if sample[3] == "mc" or sample[3] == "GJ" or sample[3] == "QCD":
		h2_puUp = TH1F("h2_puUp", "Softdrop Mass PileUp Up", 40, 0, 200)
        	h2_1_puUp = TH1F("h2_1_puUp", "Thin Softdrop Mass PileUp Up", 200, 0, 200)
        	h2_2_puUp = TH1F("h2_2_puUp", "Thin (Uncorrected) Softdrop Mass PileUp Up", 200, 0, 200)
		h5_puUp = TH1F("h5_puUp", "Jet pT PileUp Up", 100, 0, 1000)
        	h5_1_puUp = TH1F("h5_1_puUp", "Thin Jet pT PileUp Up", 400, 0, 2000)
		h6_puUp = TH1F("h6_puUp", "Number of Good Reconstructed Primary Verticies PileUp Up", 70, 0, 70)
		h2_puDown = TH1F("h2_puDown", "Softdrop Mass PileUp Down", 40, 0, 200)
        	h2_1_puDown = TH1F("h2_1_puDown", "Thin Softdrop Mass PileUp Down", 200, 0, 200)
        	h2_2_puDown = TH1F("h2_2_puDown", "Thin (Uncorrected) Softdrop Mass PileUp Down", 200, 0, 200)
		h5_puDown = TH1F("h5_puDown", "Jet pT PileUp Down", 100, 0, 1000)
        	h5_1_puDown = TH1F("h5_1_puDown", "Thin Jet pT PileUp Down", 400, 0, 2000)
		h6_puDown = TH1F("h6_puDown", "Number of Good Reconstructed Primary Verticies PileUp Down", 70, 0, 70)
		
		h2_jerUp = TH1F("h2_jerUp", "Softdrop Mass JER Up", 40, 0, 200)
        	h2_1_jerUp = TH1F("h2_1_jerUp", "Thin Softdrop Mass JER Up", 200, 0, 200)
        	h2_2_jerUp = TH1F("h2_2_jerUp", "Thin (Uncorrected) Softdrop Mass JER Up", 200, 0, 200)
		h5_jerUp = TH1F("h5_jerUp", "Jet pT JER Up", 100, 0, 1000)
        	h5_1_jerUp = TH1F("h5_1_jerUp", "Thin Jet pT JER Up", 400, 0, 2000)
		h2_jerDown = TH1F("h2_jerDown", "Softdrop Mass JER Down", 40, 0, 200)
        	h2_1_jerDown = TH1F("h2_1_jerDown", "Thin Softdrop Mass JER Down", 200, 0, 200)
        	h2_2_jerDown = TH1F("h2_2_jerDown", "Thin (Uncorrected) Softdrop Mass JER Down", 200, 0, 200)
		h5_jerDown = TH1F("h5_jerDown", "Jet pT JER Down", 100, 0, 1000)
        	h5_1_jerDown = TH1F("h5_1_jerDown", "Thin Jet pT JER Down", 400, 0, 2000)

		h2_jesUp = TH1F("h2_jesUp", "Softdrop Mass JES Up", 40, 0, 200)
        	h2_1_jesUp = TH1F("h2_1_jesUp", "Thin Softdrop Mass JES Up", 200, 0, 200)
        	h2_2_jesUp = TH1F("h2_2_jesUp", "Thin (Uncorrected) Softdrop Mass JES Up", 200, 0, 200)
		h5_jesUp = TH1F("h5_jesUp", "Jet pT JES Up", 100, 0, 1000)
        	h5_1_jesUp = TH1F("h5_1_jesUp", "Thin Jet pT JES Up", 400, 0, 2000)
		h2_jesDown = TH1F("h2_jesDown", "Softdrop Mass JES Down", 40, 0, 200)
        	h2_1_jesDown = TH1F("h2_1_jesDown", "Thin Softdrop Mass JES Down", 200, 0, 200)
        	h2_2_jesDown = TH1F("h2_2_jesDown", "Thin (Uncorrected) Softdrop Mass JES Down", 200, 0, 200)
		h5_jesDown = TH1F("h5_jesDown", "Jet pT JES Down", 100, 0, 1000)
        	h5_1_jesDown = TH1F("h5_1_jesDown", "Thin Jet pT JES Down", 400, 0, 2000)

		p1_puUp = TH1F("p1_puUp", "passing softdrop mass PileUp Up", 40, 0, 200)
	        p1_1_puUp = TH1F("p1_1_puUp", "thin passing softdrop mass PileUp Up", 200, 0, 200)
		p1_2_puUp = TH1F("p1_2_puUp", "thin (uncorrected) passing softdrop mass PileUp Up", 200, 0, 200)
		p3_puUp = TH1F("p3_puUp", "passing jet pt PileUp Up", 100, 0, 1000)
	        p3_1_puUp = TH1F("p3_1_puUp", "Thin Passing AllQQ >= 0.95 Jet pT PileUp Up", 400, 0, 2000)
		f1_puUp = TH1F("f1_puUp", "failing softdrop mass PileUp Up", 40, 0, 200)
	        f1_1_puUp = TH1F("f1_1_puUp", "failing softdrop mass PileUp Up", 200, 0, 200)
		f1_2_puUp = TH1F("f1_2_puUp", "failing (uncorrected) softdrop mass PileUp Up", 200, 0, 200)
		f3_puUp = TH1F("f3_puUp", "failing jet pt PileUp Up", 100, 0, 1000)
	        f3_1_puUp = TH1F("f3_1_puUp", "Thin Failing AllQQ < 0.95 Jet pT PileUp Up", 400, 0, 2000)
		p1_puDown = TH1F("p1_puDown", "passing softdrop mass PileUp Down", 40, 0, 200)
	        p1_1_puDown = TH1F("p1_1_puDown", "thin passing softdrop mass PileUp Down", 200, 0, 200)
		p1_2_puDown = TH1F("p1_2_puDown", "thin (uncorrected) passing softdrop mass PileUp Down", 200, 0, 200)
		p3_puDown = TH1F("p3_puDown", "passing jet pt PileUp Down", 100, 0, 1000)
	        p3_1_puDown = TH1F("p3_1_puDown", "Thin Passing AllQQ >= 0.95 Jet pT PileUp Down", 400, 0, 2000)
		f1_puDown = TH1F("f1_puDown", "failing softdrop mass PileUp Down", 40, 0, 200)
	        f1_1_puDown = TH1F("f1_1_puDown", "failing softdrop mass PileUp Down", 200, 0, 200)
		f1_2_puDown = TH1F("f1_2_puDown", "failing (uncorrected) softdrop mass PileUp Down", 200, 0, 200)
		f3_puDown = TH1F("f3_puDown", "failing jet pt PileUp Down", 100, 0, 1000)
	        f3_1_puDown = TH1F("f3_1_puDown", "Thin Failing AllQQ < 0.95 Jet pT PileUp Down", 400, 0, 2000)

		p1_jerUp = TH1F("p1_jerUp", "passing softdrop mass JER Up", 40, 0, 200)
	        p1_1_jerUp = TH1F("p1_1_jerUp", "thin passing softdrop mass JER Up", 200, 0, 200)
		p1_2_jerUp = TH1F("p1_2_jerUp", "thin (uncorrected) passing softdrop mass JER Up", 200, 0, 200)
		p3_jerUp = TH1F("p3_jerUp", "passing jet pt JER Up", 100, 0, 1000)
	        p3_1_jerUp = TH1F("p3_1_jerUp", "Thin Passing AllQQ >= 0.95 Jet pT JER Up", 400, 0, 2000)
		f1_jerUp = TH1F("f1_jerUp", "failing softdrop mass JER Up", 40, 0, 200)
	        f1_1_jerUp = TH1F("f1_1_jerUp", "failing softdrop mass JER Up", 200, 0, 200)
		f1_2_jerUp = TH1F("f1_2_jerUp", "failing (uncorrected) softdrop mass JER Up", 200, 0, 200)
		f3_jerUp = TH1F("f3_jerUp", "failing jet pt JER Up", 100, 0, 1000)
	        f3_1_jerUp = TH1F("f3_1_jerUp", "Thin Failing AllQQ < 0.95 Jet pT JER Up", 400, 0, 2000)
		p1_jerDown = TH1F("p1_jerDown", "passing softdrop mass JER Down", 40, 0, 200)
	        p1_1_jerDown = TH1F("p1_1_jerDown", "thin passing softdrop mass JER Down", 200, 0, 200)
		p1_2_jerDown = TH1F("p1_2_jerDown", "thin (uncorrected) passing softdrop mass JER Down", 200, 0, 200)
		p3_jerDown = TH1F("p3_jerDown", "passing jet pt JER Down", 100, 0, 1000)
	        p3_1_jerDown = TH1F("p3_1_jerDown", "Thin Passing AllQQ >= 0.95 Jet pT JER Down", 400, 0, 2000)
		f1_jerDown = TH1F("f1_jerDown", "failing softdrop mass JER Down", 40, 0, 200)
	        f1_1_jerDown = TH1F("f1_1_jerDown", "failing softdrop mass JER Down", 200, 0, 200)
		f1_2_jerDown = TH1F("f1_2_jerDown", "failing (uncorrected) softdrop mass JER Down", 200, 0, 200)
		f3_jerDown = TH1F("f3_jerDown", "failing jet pt JER Down", 100, 0, 1000)
	        f3_1_jerDown = TH1F("f3_1_jerDown", "Thin Failing AllQQ < 0.95 Jet pT JER Down", 400, 0, 2000)

		p1_jesUp = TH1F("p1_jesUp", "passing softdrop mass JES Up", 40, 0, 200)
	        p1_1_jesUp = TH1F("p1_1_jesUp", "thin passing softdrop mass JES Up", 200, 0, 200)
		p1_2_jesUp = TH1F("p1_2_jesUp", "thin (uncorrected) passing softdrop mass JES Up", 200, 0, 200)
		p3_jesUp = TH1F("p3_jesUp", "passing jet pt JES Up", 100, 0, 1000)
	        p3_1_jesUp = TH1F("p3_1_jesUp", "Thin Passing AllQQ >= 0.95 Jet pT JES Up", 400, 0, 2000)
		f1_jesUp = TH1F("f1_jesUp", "failing softdrop mass JES Up", 40, 0, 200)
	        f1_1_jesUp = TH1F("f1_1_jesUp", "failing softdrop mass JES Up", 200, 0, 200)
		f1_2_jesUp = TH1F("f1_2_jesUp", "failing (uncorrected) softdrop mass JES Up", 200, 0, 200)
		f3_jesUp = TH1F("f3_jesUp", "failing jet pt JES Up", 100, 0, 1000)
	        f3_1_jesUp = TH1F("f3_1_jesUp", "Thin Failing AllQQ < 0.95 Jet pT JES Up", 400, 0, 2000)
		p1_jesDown = TH1F("p1_jesDown", "passing softdrop mass JES Down", 40, 0, 200)
	        p1_1_jesDown = TH1F("p1_1_jesDown", "thin passing softdrop mass JES Down", 200, 0, 200)
		p1_2_jesDown = TH1F("p1_2_jesDown", "thin (uncorrected) passing softdrop mass JES Down", 200, 0, 200)
		p3_jesDown = TH1F("p3_jesDown", "passing jet pt JES Down", 100, 0, 1000)
	        p3_1_jesDown = TH1F("p3_1_jesDown", "Thin Passing AllQQ >= 0.95 Jet pT JES Down", 400, 0, 2000)
		f1_jesDown = TH1F("f1_jesDown", "failing softdrop mass JES Down", 40, 0, 200)
	        f1_1_jesDown = TH1F("f1_1_jesDown", "failing softdrop mass JES Down", 200, 0, 200)
		f1_2_jesDown = TH1F("f1_2_jesDown", "failing (uncorrected) softdrop mass JES Down", 200, 0, 200)
		f3_jesDown = TH1F("f3_jesDown", "failing jet pt JES Down", 100, 0, 1000)
	        f3_1_jesDown = TH1F("f3_1_jesDown", "Thin Failing AllQQ < 0.95 Jet pT JES Down", 400, 0, 2000)

		h41_w_puUp = TH2F("jet_pt_soft_pass_wide8_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200)
        	h42_w_puUp = TH2F("jet_pt_soft_total_wide8_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200)
        	h43_w_puUp = TH2F("jet_pt_soft_fail_wide8_wide_puUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200)
		h41_w_puDown = TH2F("jet_pt_soft_pass_wide8_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200)
        	h42_w_puDown = TH2F("jet_pt_soft_total_wide8_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200)
        	h43_w_puDown = TH2F("jet_pt_soft_fail_wide8_wide_puDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200)
		
		h41_w_jerUp = TH2F("jet_pt_soft_pass_wide8_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200)
        	h42_w_jerUp = TH2F("jet_pt_soft_total_wide8_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200)
        	h43_w_jerUp = TH2F("jet_pt_soft_fail_wide8_wide_jerUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200)
		h41_w_jerDown = TH2F("jet_pt_soft_pass_wide8_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200)
        	h42_w_jerDown = TH2F("jet_pt_soft_total_wide8_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200)
        	h43_w_jerDown = TH2F("jet_pt_soft_fail_wide8_wide_jerDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200)
		
		h41_w_jesUp = TH2F("jet_pt_soft_pass_wide8_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200)
        	h42_w_jesUp = TH2F("jet_pt_soft_total_wide8_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200)
        	h43_w_jesUp = TH2F("jet_pt_soft_fail_wide8_wide_jesUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200)
		h41_w_jesDown = TH2F("jet_pt_soft_pass_wide8_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200)
        	h42_w_jesDown = TH2F("jet_pt_soft_total_wide8_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200)
        	h43_w_jesDown = TH2F("jet_pt_soft_fail_wide8_wide_jesDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200)

		# New 2018 Binning
	      	h59_w_puUp = TH2F("jet_pt_soft_pass_wide12_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins12, 40, 0, 200)
	        h60_w_puUp = TH2F("jet_pt_soft_total_wide12_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 8, widebins12, 40, 0, 200)
	        h61_w_puUp = TH2F("jet_pt_soft_fail_wide12_wide_puUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins12, 40, 0, 200)
      		h62_w_puUp = TH2F("jet_pt_soft_pass_wide13_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins13, 40, 0, 200)
		h63_w_puUp = TH2F("jet_pt_soft_total_wide13_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 7, widebins13, 40, 0, 200)
        	h64_w_puUp = TH2F("jet_pt_soft_fail_wide13_wide_puUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins13, 40, 0, 200)
      		h65_w_puUp = TH2F("jet_pt_soft_pass_wide14_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins14, 40, 0, 200)
        	h66_w_puUp = TH2F("jet_pt_soft_total_wide14_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 8, widebins14, 40, 0, 200)
        	h67_w_puUp = TH2F("jet_pt_soft_fail_wide14_wide_puUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins14, 40, 0, 200)
      		h68_w_puUp = TH2F("jet_pt_soft_pass_wide15_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins15, 40, 0, 200)
        	h69_w_puUp = TH2F("jet_pt_soft_total_wide15_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 7, widebins15, 40, 0, 200)
        	h70_w_puUp = TH2F("jet_pt_soft_fail_wide15_wide_puUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins15, 40, 0, 200)

	      	h59_w_puDown = TH2F("jet_pt_soft_pass_wide12_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins12, 40, 0, 200)
	        h60_w_puDown = TH2F("jet_pt_soft_total_wide12_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 8, widebins12, 40, 0, 200)
	        h61_w_puDown = TH2F("jet_pt_soft_fail_wide12_wide_puDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins12, 40, 0, 200)
      		h62_w_puDown = TH2F("jet_pt_soft_pass_wide13_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins13, 40, 0, 200)
		h63_w_puDown = TH2F("jet_pt_soft_total_wide13_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 7, widebins13, 40, 0, 200)
        	h64_w_puDown = TH2F("jet_pt_soft_fail_wide13_wide_puDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins13, 40, 0, 200)
      		h65_w_puDown = TH2F("jet_pt_soft_pass_wide14_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins14, 40, 0, 200)
        	h66_w_puDown = TH2F("jet_pt_soft_total_wide14_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 8, widebins14, 40, 0, 200)
        	h67_w_puDown = TH2F("jet_pt_soft_fail_wide14_wide_puDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins14, 40, 0, 200)
      		h68_w_puDown = TH2F("jet_pt_soft_pass_wide15_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins15, 40, 0, 200)
        	h69_w_puDown = TH2F("jet_pt_soft_total_wide15_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 7, widebins15, 40, 0, 200)
        	h70_w_puDown = TH2F("jet_pt_soft_fail_wide15_wide_puDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins15, 40, 0, 200)

	      	h59_w_jerUp = TH2F("jet_pt_soft_pass_wide12_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins12, 40, 0, 200)
	        h60_w_jerUp = TH2F("jet_pt_soft_total_wide12_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 8, widebins12, 40, 0, 200)
	        h61_w_jerUp = TH2F("jet_pt_soft_fail_wide12_wide_jerUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins12, 40, 0, 200)
      		h62_w_jerUp = TH2F("jet_pt_soft_pass_wide13_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins13, 40, 0, 200)
		h63_w_jerUp = TH2F("jet_pt_soft_total_wide13_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 7, widebins13, 40, 0, 200)
        	h64_w_jerUp = TH2F("jet_pt_soft_fail_wide13_wide_jerUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins13, 40, 0, 200)
      		h65_w_jerUp = TH2F("jet_pt_soft_pass_wide14_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins14, 40, 0, 200)
        	h66_w_jerUp = TH2F("jet_pt_soft_total_wide14_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 8, widebins14, 40, 0, 200)
        	h67_w_jerUp = TH2F("jet_pt_soft_fail_wide14_wide_jerUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins14, 40, 0, 200)
      		h68_w_jerUp = TH2F("jet_pt_soft_pass_wide15_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins15, 40, 0, 200)
        	h69_w_jerUp = TH2F("jet_pt_soft_total_wide15_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 7, widebins15, 40, 0, 200)
        	h70_w_jerUp = TH2F("jet_pt_soft_fail_wide15_wide_jerUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins15, 40, 0, 200)

	      	h59_w_jerDown = TH2F("jet_pt_soft_pass_wide12_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins12, 40, 0, 200)
	        h60_w_jerDown = TH2F("jet_pt_soft_total_wide12_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 8, widebins12, 40, 0, 200)
	        h61_w_jerDown = TH2F("jet_pt_soft_fail_wide12_wide_jerDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins12, 40, 0, 200)
      		h62_w_jerDown = TH2F("jet_pt_soft_pass_wide13_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins13, 40, 0, 200)
		h63_w_jerDown = TH2F("jet_pt_soft_total_wide13_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 7, widebins13, 40, 0, 200)
        	h64_w_jerDown = TH2F("jet_pt_soft_fail_wide13_wide_jerDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins13, 40, 0, 200)
      		h65_w_jerDown = TH2F("jet_pt_soft_pass_wide14_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins14, 40, 0, 200)
        	h66_w_jerDown = TH2F("jet_pt_soft_total_wide14_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 8, widebins14, 40, 0, 200)
        	h67_w_jerDown = TH2F("jet_pt_soft_fail_wide14_wide_jerDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins14, 40, 0, 200)
      		h68_w_jerDown = TH2F("jet_pt_soft_pass_wide15_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins15, 40, 0, 200)
        	h69_w_jerDown = TH2F("jet_pt_soft_total_wide15_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 7, widebins15, 40, 0, 200)
        	h70_w_jerDown = TH2F("jet_pt_soft_fail_wide15_wide_jerDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins15, 40, 0, 200)

	      	h59_w_jesUp = TH2F("jet_pt_soft_pass_wide12_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins12, 40, 0, 200)
	        h60_w_jesUp = TH2F("jet_pt_soft_total_wide12_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 8, widebins12, 40, 0, 200)
	        h61_w_jesUp = TH2F("jet_pt_soft_fail_wide12_wide_jesUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins12, 40, 0, 200)
      		h62_w_jesUp = TH2F("jet_pt_soft_pass_wide13_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins13, 40, 0, 200)
		h63_w_jesUp = TH2F("jet_pt_soft_total_wide13_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 7, widebins13, 40, 0, 200)
        	h64_w_jesUp = TH2F("jet_pt_soft_fail_wide13_wide_jesUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins13, 40, 0, 200)
      		h65_w_jesUp = TH2F("jet_pt_soft_pass_wide14_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins14, 40, 0, 200)
        	h66_w_jesUp = TH2F("jet_pt_soft_total_wide14_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 8, widebins14, 40, 0, 200)
        	h67_w_jesUp = TH2F("jet_pt_soft_fail_wide14_wide_jesUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins14, 40, 0, 200)
      		h68_w_jesUp = TH2F("jet_pt_soft_pass_wide15_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins15, 40, 0, 200)
        	h69_w_jesUp = TH2F("jet_pt_soft_total_wide15_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 7, widebins15, 40, 0, 200)
        	h70_w_jesUp = TH2F("jet_pt_soft_fail_wide15_wide_jesUp", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins15, 40, 0, 200)

	      	h59_w_jesDown = TH2F("jet_pt_soft_pass_wide12_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins12, 40, 0, 200)
	        h60_w_jesDown = TH2F("jet_pt_soft_total_wide12_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 8, widebins12, 40, 0, 200)
	        h61_w_jesDown = TH2F("jet_pt_soft_fail_wide12_wide_jesDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins12, 40, 0, 200)
      		h62_w_jesDown = TH2F("jet_pt_soft_pass_wide13_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins13, 40, 0, 200)
		h63_w_jesDown = TH2F("jet_pt_soft_total_wide13_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 7, widebins13, 40, 0, 200)
        	h64_w_jesDown = TH2F("jet_pt_soft_fail_wide13_wide_jesDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins13, 40, 0, 200)
      		h65_w_jesDown = TH2F("jet_pt_soft_pass_wide14_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins14, 40, 0, 200)
        	h66_w_jesDown = TH2F("jet_pt_soft_total_wide14_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 8, widebins14, 40, 0, 200)
        	h67_w_jesDown = TH2F("jet_pt_soft_fail_wide14_wide_jesDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins14, 40, 0, 200)
      		h68_w_jesDown = TH2F("jet_pt_soft_pass_wide15_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins15, 40, 0, 200)
        	h69_w_jesDown = TH2F("jet_pt_soft_total_wide15_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 7, widebins15, 40, 0, 200)
        	h70_w_jesDown = TH2F("jet_pt_soft_fail_wide15_wide_jesDown", "Failing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins15, 40, 0, 200)



		p1_puUp_r = TH1F("p1_puUp_r", "passing retrain softdrop mass PileUp Up", 40, 0, 200)
	        p1_1_puUp_r = TH1F("p1_1_puUp_r", "thin passing retrain softdrop mass PileUp Up", 200, 0, 200)
		p1_2_puUp_r = TH1F("p1_2_puUp_r", "thin (uncorrected) passing retrain softdrop mass PileUp Up", 200, 0, 200)
		p3_puUp_r = TH1F("p3_puUp_r", "passing retrain jet pt PileUp Up", 100, 0, 1000)
	        p3_1_puUp_r = TH1F("p3_1_puUp_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Up", 400, 0, 2000)
		f1_puUp_r = TH1F("f1_puUp_r", "failing retrain softdrop mass PileUp Up", 40, 0, 200)
	        f1_1_puUp_r = TH1F("f1_1_puUp_r", "failing retrain softdrop mass PileUp Up", 200, 0, 200)
		f1_2_puUp_r = TH1F("f1_2_puUp_r", "failing retrain (uncorrected) softdrop mass PileUp Up", 200, 0, 200)
		f3_puUp_r = TH1F("f3_puUp_r", "failing retrain jet pt PileUp Up", 100, 0, 1000)
	        f3_1_puUp_r = TH1F("f3_1_puUp_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Up", 400, 0, 2000)
		p1_puDown_r = TH1F("p1_puDown_r", "passing retrain softdrop mass PileUp Down", 40, 0, 200)
	        p1_1_puDown_r = TH1F("p1_1_puDown_r", "thin passing retrain softdrop mass PileUp Down", 200, 0, 200)
		p1_2_puDown_r = TH1F("p1_2_puDown_r", "thin (uncorrected) passing retrain softdrop mass PileUp Down", 200, 0, 200)
		p3_puDown_r = TH1F("p3_puDown_r", "passing retrain jet pt PileUp Down", 100, 0, 1000)
	        p3_1_puDown_r = TH1F("p3_1_puDown_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Down", 400, 0, 2000)
		f1_puDown_r = TH1F("f1_puDown_r", "failing retrain softdrop mass PileUp Down", 40, 0, 200)
	        f1_1_puDown_r = TH1F("f1_1_puDown_r", "failing retrain softdrop mass PileUp Down", 200, 0, 200)
		f1_2_puDown_r = TH1F("f1_2_puDown_r", "failing retrain (uncorrected) softdrop mass PileUp Down", 200, 0, 200)
		f3_puDown_r = TH1F("f3_puDown_r", "failing retrain jet pt PileUp Down", 100, 0, 1000)
	        f3_1_puDown_r = TH1F("f3_1_puDown_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Down", 400, 0, 2000)

		p1_jerUp_r = TH1F("p1_jerUp_r", "passing retrain softdrop mass JER Up", 40, 0, 200)
	        p1_1_jerUp_r = TH1F("p1_1_jerUp_r", "thin passing retrain softdrop mass JER Up", 200, 0, 200)
		p1_2_jerUp_r = TH1F("p1_2_jerUp_r", "thin (uncorrected) passing retrain softdrop mass JER Up", 200, 0, 200)
		p3_jerUp_r = TH1F("p3_jerUp_r", "passing retrain jet pt JER Up", 100, 0, 1000)
	        p3_1_jerUp_r = TH1F("p3_1_jerUp_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Up", 400, 0, 2000)
		f1_jerUp_r = TH1F("f1_jerUp_r", "failing retrain softdrop mass JER Up", 40, 0, 200)
	        f1_1_jerUp_r = TH1F("f1_1_jerUp_r", "failing retrain softdrop mass JER Up", 200, 0, 200)
		f1_2_jerUp_r = TH1F("f1_2_jerUp_r", "failing retrain (uncorrected) softdrop mass JER Up", 200, 0, 200)
		f3_jerUp_r = TH1F("f3_jerUp_r", "failing retrain jet pt JER Up", 100, 0, 1000)
	        f3_1_jerUp_r = TH1F("f3_1_jerUp_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JER Up", 400, 0, 2000)
		p1_jerDown_r = TH1F("p1_jerDown_r", "passing retrain softdrop mass JER Down", 40, 0, 200)
	        p1_1_jerDown_r = TH1F("p1_1_jerDown_r", "thin passing retrain softdrop mass JER Down", 200, 0, 200)
		p1_2_jerDown_r = TH1F("p1_2_jerDown_r", "thin (uncorrected) passing retrain softdrop mass JER Down", 200, 0, 200)
		p3_jerDown_r = TH1F("p3_jerDown_r", "passing retrain jet pt JER Down", 100, 0, 1000)
	        p3_1_jerDown_r = TH1F("p3_1_jerDown_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Down", 400, 0, 2000)
		f1_jerDown_r = TH1F("f1_jerDown_r", "failing retrain softdrop mass JER Down", 40, 0, 200)
	        f1_1_jerDown_r = TH1F("f1_1_jerDown_r", "failing retrain softdrop mass JER Down", 200, 0, 200)
		f1_2_jerDown_r = TH1F("f1_2_jerDown_r", "failing retrain (uncorrected) softdrop mass JER Down", 200, 0, 200)
		f3_jerDown_r = TH1F("f3_jerDown_r", "failing retrain jet pt JER Down", 100, 0, 1000)
	        f3_1_jerDown_r = TH1F("f3_1_jerDown_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JER Down", 400, 0, 2000)

		p1_jesUp_r = TH1F("p1_jesUp_r", "passing retrain softdrop mass JES Up", 40, 0, 200)
	        p1_1_jesUp_r = TH1F("p1_1_jesUp_r", "thin passing retrain softdrop mass JES Up", 200, 0, 200)
		p1_2_jesUp_r = TH1F("p1_2_jesUp_r", "thin (uncorrected) passing retrain softdrop mass JES Up", 200, 0, 200)
		p3_jesUp_r = TH1F("p3_jesUp_r", "passing retrain jet pt JES Up", 100, 0, 1000)
	        p3_1_jesUp_r = TH1F("p3_1_jesUp_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JES Up", 400, 0, 2000)
		f1_jesUp_r = TH1F("f1_jesUp_r", "failing retrain softdrop mass JES Up", 40, 0, 200)
	        f1_1_jesUp_r = TH1F("f1_1_jesUp_r", "failing retrain softdrop mass JES Up", 200, 0, 200)
		f1_2_jesUp_r = TH1F("f1_2_jesUp_r", "failing retrain (uncorrected) softdrop mass JES Up", 200, 0, 200)
		f3_jesUp_r = TH1F("f3_jesUp_r", "failing retrain jet pt JES Up", 100, 0, 1000)
	        f3_1_jesUp_r = TH1F("f3_1_jesUp_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JES Up", 400, 0, 2000)
		p1_jesDown_r = TH1F("p1_jesDown_r", "passing retrain softdrop mass JES Down", 40, 0, 200)
	        p1_1_jesDown_r = TH1F("p1_1_jesDown_r", "thin passing retrain softdrop mass JES Down", 200, 0, 200)
		p1_2_jesDown_r = TH1F("p1_2_jesDown_r", "thin (uncorrected) passing retrain softdrop mass JES Down", 200, 0, 200)
		p3_jesDown_r = TH1F("p3_jesDown_r", "passing retrain jet pt JES Down", 100, 0, 1000)
	        p3_1_jesDown_r = TH1F("p3_1_jesDown_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JES Down", 400, 0, 2000)
		f1_jesDown_r = TH1F("f1_jesDown_r", "failing retrain softdrop mass JES Down", 40, 0, 200)
	        f1_1_jesDown_r = TH1F("f1_1_jesDown_r", "failing retrain softdrop mass JES Down", 200, 0, 200)
		f1_2_jesDown_r = TH1F("f1_2_jesDown_r", "failing retrain (uncorrected) softdrop mass JES Down", 200, 0, 200)
		f3_jesDown_r = TH1F("f3_jesDown_r", "failing retrain jet pt JES Down", 100, 0, 1000)
	        f3_1_jesDown_r = TH1F("f3_1_jesDown_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JES Down", 400, 0, 2000)

		h41_w_puUp_r = TH2F("jet_pt_soft_pass_wide8_wide_puUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200)
        	h43_w_puUp_r = TH2F("jet_pt_soft_fail_wide8_wide_puUp_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200)
		h41_w_puDown_r = TH2F("jet_pt_soft_pass_wide8_wide_puDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200)
        	h43_w_puDown_r = TH2F("jet_pt_soft_fail_wide8_wide_puDown_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200)
		
		h41_w_jerUp_r = TH2F("jet_pt_soft_pass_wide8_wide_jerUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200)
        	h43_w_jerUp_r = TH2F("jet_pt_soft_fail_wide8_wide_jerUp_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200)
		h41_w_jerDown_r = TH2F("jet_pt_soft_pass_wide8_wide_jerDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200)
        	h43_w_jerDown_r = TH2F("jet_pt_soft_fail_wide8_wide_jerDown_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200)
		
		h41_w_jesUp_r = TH2F("jet_pt_soft_pass_wide8_wide_jesUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200)
        	h43_w_jesUp_r = TH2F("jet_pt_soft_fail_wide8_wide_jesUp_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200)
		h41_w_jesDown_r = TH2F("jet_pt_soft_pass_wide8_wide_jesDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200)
        	h43_w_jesDown_r = TH2F("jet_pt_soft_fail_wide8_wide_jesDown_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200)

		
		
	p1 = TH1F("p1", "passing softdrop mass", 40, 0, 200)
        p1_1 = TH1F("p1_1", "thin passing softdrop mass", 200, 0, 200)
	p1_2 = TH1F("p1_2", "thin (uncorrected) passing softdrop mass", 200, 0, 200)
	p2 = TH1F("p2", "passing photon pt", 50, 0, 1000)
	p3 = TH1F("p3", "passing jet pt", 100, 0, 1000)
        p3_1 = TH1F("p3_1", "Thin Passing Jet pT", 400, 0, 2000)
	p4 = TH1F("p4", "passing rho", 28, -8, -1)
	p5 = TH1F("p5", "passing photon eta", 70, -3, 3)
	p6 = TH1F("p6", "passing jet eta", 70, -3, 3)

	f1 = TH1F("f1", "failing softdrop mass", 40, 0, 200)
        f1_1 = TH1F("f1_1", "thin failing softdrop mass", 200, 0, 200)
	f1_2 = TH1F("f1_2", "thin failing (uncorrected) softdrop mass", 200, 0, 200)
	f2 = TH1F("f2", "failing photon pt", 100, 0, 1000)
	f3 = TH1F("f3", "failing jet pt", 100, 0, 1000)
        f3_1 = TH1F("f3_1", "Thin Failing Jet pT", 400, 0, 2000)
	f4 = TH1F("f4", "failing rho", 28, -8, -1)
	f5 = TH1F("f5", "failing photon eta", 70, -3, 3)
	f6 = TH1F("f6", "failing jet eta", 70, -3, 3)

	# Retrain
	p1_r = TH1F("p1_r", "passing retrain softdrop mass", 40, 0, 200)
        p1_1_r = TH1F("p1_1_r", "thin passing retrain softdrop mass", 200, 0, 200)
	p1_2_r = TH1F("p1_2_r", "thin (uncorrected) passing retrain softdrop mass", 200, 0, 200)
	p2_r = TH1F("p2_r", "passing retrain photon pt", 50, 0, 1000)
	p3_r = TH1F("p3_r", "passing retrain jet pt", 100, 0, 1000)
        p3_1_r = TH1F("p3_1_r", "Thin Passing Jet pT", 400, 0, 2000)
	p4_r = TH1F("p4_r", "passing retrain rho", 28, -8, -1)
	p5_r = TH1F("p5_r", "passing retrain photon eta", 70, -3, 3)
	p6_r = TH1F("p6_r", "passing retrain jet eta", 70, -3, 3)

	f1_r = TH1F("f1_r", "failing retrain softdrop mass", 40, 0, 200)
        f1_1_r = TH1F("f1_1_r", "thin failing retrain softdrop mass", 200, 0, 200)
	f1_2_r = TH1F("f1_2_r", "thin failing retrain (uncorrected) softdrop mass", 200, 0, 200)
	f2_r = TH1F("f2_r", "failing retrain photon pt", 100, 0, 1000)
	f3_r = TH1F("f3_r", "failing retrain jet pt", 100, 0, 1000)
        f3_1_r = TH1F("f3_1_r", "Thin Failing Jet pT", 400, 0, 2000)
	f4_r = TH1F("f4_r", "failing retrain rho", 28, -8, -1)
	f5_r = TH1F("f5_r", "failing retrain photon eta", 70, -3, 3)
	f6_r = TH1F("f6_r", "failing retrain jet eta", 70, -3, 3)

	x1 = TH1F("x1", "ParticleNetMD Xqq Score", 100, 0, 1)
	x1_1 = TH1F("x1_1", "ParticleNetMD Xqq/(Xqq+QCD) Score", 100, 0, 1)
#	x2_10 = TH1F("x2_10", "Softdrop Mass For Xqq/(Xqq+QCD) > .10", 40, 0, 200)
#	x2_15 = TH1F("x2_15", "Softdrop Mass For Xqq/(Xqq+QCD) > .15", 40, 0, 200)
#	x2_20 = TH1F("x2_20", "Softdrop Mass For Xqq/(Xqq+QCD) > .20", 40, 0, 200)
#	x2_25 = TH1F("x2_25", "Softdrop Mass For Xqq/(Xqq+QCD) > .25", 40, 0, 200)
#	x2_30 = TH1F("x2_30", "Softdrop Mass For Xqq/(Xqq+QCD) > .30", 40, 0, 200)
#	x2_35 = TH1F("x2_35", "Softdrop Mass For Xqq/(Xqq+QCD) > .35", 40, 0, 200)
#	x2_40 = TH1F("x2_40", "Softdrop Mass For Xqq/(Xqq+QCD) > .40", 40, 0, 200)
#	x2_45 = TH1F("x2_45", "Softdrop Mass For Xqq/(Xqq+QCD) > .45", 40, 0, 200)
#	x2_50 = TH1F("x2_50", "Softdrop Mass For Xqq/(Xqq+QCD) > .50", 40, 0, 200)
#	x2_55 = TH1F("x2_55", "Softdrop Mass For Xqq/(Xqq+QCD) > .55", 40, 0, 200)
#	x2_60 = TH1F("x2_60", "Softdrop Mass For Xqq/(Xqq+QCD) > .60", 40, 0, 200)
#	x2_65 = TH1F("x2_65", "Softdrop Mass For Xqq/(Xqq+QCD) > .65", 40, 0, 200)
#	x2_70 = TH1F("x2_70", "Softdrop Mass For Xqq/(Xqq+QCD) > .70", 40, 0, 200)
#	x2_75 = TH1F("x2_75", "Softdrop Mass For Xqq/(Xqq+QCD) > .75", 40, 0, 200)
	x2_80 = TH1F("x2_80", "Softdrop Mass For Xqq/(Xqq+QCD) > .80", 40, 0, 200)
	x2_85 = TH1F("x2_85", "Softdrop Mass For Xqq/(Xqq+QCD) > .85", 40, 0, 200)
	x2_90 = TH1F("x2_90", "Softdrop Mass For Xqq/(Xqq+QCD) > .90", 40, 0, 200)
	x2_91 = TH1F("x2_91", "Softdrop Mass For Xqq/(Xqq+QCD) > .91", 40, 0, 200)
	x2_92 = TH1F("x2_92", "Softdrop Mass For Xqq/(Xqq+QCD) > .92", 40, 0, 200)
	x2_93 = TH1F("x2_93", "Softdrop Mass For Xqq/(Xqq+QCD) > .93", 40, 0, 200)
	x2_94 = TH1F("x2_94", "Softdrop Mass For Xqq/(Xqq+QCD) > .94", 40, 0, 200)
	x2_95 = TH1F("x2_95", "Softdrop Mass For Xqq/(Xqq+QCD) > .95", 40, 0, 200)
	x2_96 = TH1F("x2_96", "Softdrop Mass For Xqq/(Xqq+QCD) > .96", 40, 0, 200)
	x2_97 = TH1F("x2_97", "Softdrop Mass For Xqq/(Xqq+QCD) > .97", 40, 0, 200)
	x2_98 = TH1F("x2_98", "Softdrop Mass For Xqq/(Xqq+QCD) > .98", 40, 0, 200)
	x2_99 = TH1F("x2_99", "Softdrop Mass For Xqq/(Xqq+QCD) > .99", 40, 0, 200)
	
	x3 = TH1F("x3", "ParticleNetMD QCD Score", 100, 0, 1)
	x4 = TH1F("x4", "ParticleNetMD Xcc Score", 100, 0, 1)
	x4_1 = TH1F("x4_1", "ParticleNetMD (Xcc)/(Xcc+QCD) Score", 100, 0, 1)
	x5 = TH1F("x5", "ParticleNetMD Xbb Score", 100, 0, 1)
	x6 = TH1F("x6", "ParticleNetMD (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1)
	x7 = TH2F("x7", "Softdrop Mass vs. ParticleNetMD (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 40, 0, 200, 100, 0, 1)
	x8 = TH2F("x8", "Jet pT vs. ParticleNetMD (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 400, 0, 2000, 100, 0, 1)

	x1_r = TH1F("x1_r", "ParticleNetMDRetrain Xqq Score", 100, 0, 1)
	x1_1_r = TH1F("x1_1_r", "ParticleNetMDRetrain Xqq/(Xqq+QCD) Score", 100, 0, 1)
	x2_10_r = TH1F("x2_10_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .10", 40, 0, 200)
	x2_15_r = TH1F("x2_15_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .15", 40, 0, 200)
	x2_20_r = TH1F("x2_20_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .20", 40, 0, 200)
	x2_25_r = TH1F("x2_25_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .25", 40, 0, 200)
	x2_30_r = TH1F("x2_30_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .30", 40, 0, 200)
	x2_35_r = TH1F("x2_35_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .35", 40, 0, 200)
	x2_40_r = TH1F("x2_40_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .40", 40, 0, 200)
	x2_45_r = TH1F("x2_45_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .45", 40, 0, 200)
	x2_50_r = TH1F("x2_50_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .50", 40, 0, 200)
	x2_55_r = TH1F("x2_55_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .55", 40, 0, 200)
	x2_60_r = TH1F("x2_60_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .60", 40, 0, 200)
	x2_65_r = TH1F("x2_65_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .65", 40, 0, 200)
	x2_70_r = TH1F("x2_70_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .70", 40, 0, 200)
	x2_75_r = TH1F("x2_75_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .75", 40, 0, 200)
	x2_80_r = TH1F("x2_80_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .80", 40, 0, 200)
	x2_85_r = TH1F("x2_85_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .85", 40, 0, 200)
	x2_90_r = TH1F("x2_90_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .90", 40, 0, 200)
	x2_91_r = TH1F("x2_91_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .91", 40, 0, 200)
	x2_92_r = TH1F("x2_92_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .92", 40, 0, 200)
	x2_93_r = TH1F("x2_93_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .93", 40, 0, 200)
	x2_94_r = TH1F("x2_94_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .94", 40, 0, 200)
	x2_95_r = TH1F("x2_95_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .95", 40, 0, 200)
	x2_96_r = TH1F("x2_96_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .96", 40, 0, 200)
	x2_97_r = TH1F("x2_97_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .97", 40, 0, 200)
	x2_98_r = TH1F("x2_98_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .98", 40, 0, 200)
	x2_99_r = TH1F("x2_99_r", "Softdrop Mass For Retrain Xqq/(Xqq+QCD) > .99", 40, 0, 200)
	
	x3_r = TH1F("x3_r", "ParticleNetMDRetrain QCD Score", 100, 0, 1)
	x4_r = TH1F("x4_r", "ParticleNetMDRetrain Xcc Score", 100, 0, 1)
	x4_1_r = TH1F("x4_1_r", "ParticleNetMDRetrain (Xcc)/(Xcc+QCD) Score", 100, 0, 1)
	x5_r = TH1F("x5_r", "ParticleNetMDRetrain Xbb Score", 100, 0, 1)
	x6_r = TH1F("x6_r", "ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1)
	x7_r = TH2F("x7_r", "Softdrop Mass vs. ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 40, 0, 200, 100, 0, 1)
	x8_r = TH2F("x8_r", "Jet pT vs. ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 400, 0, 2000, 100, 0, 1)
	
	x1_rlow = TH1F("x1_rlow", "ParticleNetMDRetrainLowPT Xqq Score", 100, 0, 1)
	x1_1_rlow = TH1F("x1_1_rlow", "ParticleNetMDRetrainLowPT Xqq/(Xqq+QCD) Score", 100, 0, 1)
	x2_10_rlow = TH1F("x2_10_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .10", 40, 0, 200)
	x2_15_rlow = TH1F("x2_15_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .15", 40, 0, 200)
	x2_20_rlow = TH1F("x2_20_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .20", 40, 0, 200)
	x2_25_rlow = TH1F("x2_25_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .25", 40, 0, 200)
	x2_30_rlow = TH1F("x2_30_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .30", 40, 0, 200)
	x2_35_rlow = TH1F("x2_35_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .35", 40, 0, 200)
	x2_40_rlow = TH1F("x2_40_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .40", 40, 0, 200)
	x2_45_rlow = TH1F("x2_45_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .45", 40, 0, 200)
	x2_50_rlow = TH1F("x2_50_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .50", 40, 0, 200)
	x2_55_rlow = TH1F("x2_55_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .55", 40, 0, 200)
	x2_60_rlow = TH1F("x2_60_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .60", 40, 0, 200)
	x2_65_rlow = TH1F("x2_65_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .65", 40, 0, 200)
	x2_70_rlow = TH1F("x2_70_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .70", 40, 0, 200)
	x2_75_rlow = TH1F("x2_75_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .75", 40, 0, 200)
	x2_80_rlow = TH1F("x2_80_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .80", 40, 0, 200)
	x2_85_rlow = TH1F("x2_85_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .85", 40, 0, 200)
	x2_90_rlow = TH1F("x2_90_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .90", 40, 0, 200)
	x2_91_rlow = TH1F("x2_91_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .91", 40, 0, 200)
	x2_92_rlow = TH1F("x2_92_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .92", 40, 0, 200)
	x2_93_rlow = TH1F("x2_93_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .93", 40, 0, 200)
	x2_94_rlow = TH1F("x2_94_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .94", 40, 0, 200)
	x2_95_rlow = TH1F("x2_95_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .95", 40, 0, 200)
	x2_96_rlow = TH1F("x2_96_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .96", 40, 0, 200)
	x2_97_rlow = TH1F("x2_97_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .97", 40, 0, 200)
	x2_98_rlow = TH1F("x2_98_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .98", 40, 0, 200)
	x2_99_rlow = TH1F("x2_99_rlow", "Softdrop Mass For RetrainLowPT Xqq/(Xqq+QCD) > .99", 40, 0, 200)
	
	x3_rlow = TH1F("x3_rlow", "ParticleNetMDRetrainLowPT QCD Score", 100, 0, 1)
	x4_rlow = TH1F("x4_rlow", "ParticleNetMDRetrainLowPT Xcc Score", 100, 0, 1)
	x4_1_rlow = TH1F("x4_1_rlow", "ParticleNetMDRetrainLowPT (Xcc)/(Xcc+QCD) Score", 100, 0, 1)
	x5_rlow = TH1F("x5_rlow", "ParticleNetMDRetrainLowPT Xbb Score", 100, 0, 1)
	x6_rlow = TH1F("x6_rlow", "ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1)
	x7_rlow = TH2F("x7_rlow", "Softdrop Mass vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 40, 0, 200, 100, 0, 1)
	x8_rlow = TH2F("x8_rlow", "Jet pT vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 400, 0, 2000, 100, 0, 1)

	
#	x6_10 = TH1F("x6_10", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .10", 40, 0, 200)
#	x6_15 = TH1F("x6_15", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .15", 40, 0, 200)
#	x6_20 = TH1F("x6_20", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .20", 40, 0, 200)
#	x6_25 = TH1F("x6_25", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .25", 40, 0, 200)
#	x6_30 = TH1F("x6_30", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .30", 40, 0, 200)
#	x6_35 = TH1F("x6_35", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .35", 40, 0, 200)
#	x6_40 = TH1F("x6_40", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .40", 40, 0, 200)
#	x6_45 = TH1F("x6_45", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .45", 40, 0, 200)
#	x6_50 = TH1F("x6_50", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .50", 40, 0, 200)
#	x6_55 = TH1F("x6_55", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .55", 40, 0, 200)
#	x6_60 = TH1F("x6_60", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .60", 40, 0, 200)
#	x6_65 = TH1F("x6_65", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .65", 40, 0, 200)
#	x6_70 = TH1F("x6_70", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .70", 40, 0, 200)
#	x6_75 = TH1F("x6_75", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .75", 40, 0, 200)
	x6_80 = TH1F("x6_80", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .80", 40, 0, 200)
	x6_85 = TH1F("x6_85", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .85", 40, 0, 200)
	x6_90 = TH1F("x6_90", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .90", 40, 0, 200)
	x6_91 = TH1F("x6_91", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .91", 40, 0, 200)
	x6_92 = TH1F("x6_92", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .92", 40, 0, 200)
	x6_93 = TH1F("x6_93", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .93", 40, 0, 200)
	x6_94 = TH1F("x6_94", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .94", 40, 0, 200)
	x6_95 = TH1F("x6_95", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .95", 40, 0, 200)
	x6_96 = TH1F("x6_96", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .96", 40, 0, 200)
	x6_97 = TH1F("x6_97", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .97", 40, 0, 200)
	x6_98 = TH1F("x6_98", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .98", 40, 0, 200)
	x6_99 = TH1F("x6_99", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .99", 40, 0, 200)
	

	x6_1_r = TH1F("x6_1_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .1", 40, 0, 200)
	x6_2_r = TH1F("x6_2_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .2", 40, 0, 200)
	x6_3_r = TH1F("x6_3_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .3", 40, 0, 200)
	x6_4_r = TH1F("x6_4_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .4", 40, 0, 200)
	x6_5_r = TH1F("x6_5_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .5", 40, 0, 200)
	x6_6_r = TH1F("x6_6_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .6", 40, 0, 200)
	x6_7_r = TH1F("x6_7_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .7", 40, 0, 200)
	x6_8_r = TH1F("x6_8_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .8", 40, 0, 200)
	x6_9_r = TH1F("x6_9_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .9", 40, 0, 200)
	x6_10_r = TH1F("x6_10_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .10", 40, 0, 200)
	x6_11_r = TH1F("x6_11_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .11", 40, 0, 200)
	x6_12_r = TH1F("x6_12_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .12", 40, 0, 200)
	x6_13_r = TH1F("x6_13_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .13", 40, 0, 200)
	x6_14_r = TH1F("x6_14_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .14", 40, 0, 200)
	x6_15_r = TH1F("x6_15_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .15", 40, 0, 200)
	x6_20_r = TH1F("x6_20_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .20", 40, 0, 200)
	x6_25_r = TH1F("x6_25_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .25", 40, 0, 200)
	x6_30_r = TH1F("x6_30_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .30", 40, 0, 200)
	x6_35_r = TH1F("x6_35_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .35", 40, 0, 200)
	x6_40_r = TH1F("x6_40_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .40", 40, 0, 200)
	x6_45_r = TH1F("x6_45_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .45", 40, 0, 200)
	x6_50_r = TH1F("x6_50_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .50", 40, 0, 200)
	x6_55_r = TH1F("x6_55_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .55", 40, 0, 200)
	x6_60_r = TH1F("x6_60_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .60", 40, 0, 200)
	x6_65_r = TH1F("x6_65_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .65", 40, 0, 200)
	x6_70_r = TH1F("x6_70_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .70", 40, 0, 200)
	x6_75_r = TH1F("x6_75_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .75", 40, 0, 200)
	x6_80_r = TH1F("x6_80_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .80", 40, 0, 200)
	x6_85_r = TH1F("x6_85_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .85", 40, 0, 200)
	x6_90_r = TH1F("x6_90_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .90", 40, 0, 200)
	x6_91_r = TH1F("x6_91_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .91", 40, 0, 200)
	x6_92_r = TH1F("x6_92_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .92", 40, 0, 200)
	x6_93_r = TH1F("x6_93_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .93", 40, 0, 200)
	x6_94_r = TH1F("x6_94_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .94", 40, 0, 200)
	x6_95_r = TH1F("x6_95_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .95", 40, 0, 200)
	x6_96_r = TH1F("x6_96_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .96", 40, 0, 200)
	x6_97_r = TH1F("x6_97_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .97", 40, 0, 200)
	x6_98_r = TH1F("x6_98_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .98", 40, 0, 200)
	x6_99_r = TH1F("x6_99_r", "Softdrop Mass For Retrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .99", 40, 0, 200)
	
	x6_10_rlow = TH1F("x6_10_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .10", 40, 0, 200)
	x6_15_rlow = TH1F("x6_15_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .15", 40, 0, 200)
	x6_20_rlow = TH1F("x6_20_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .20", 40, 0, 200)
	x6_25_rlow = TH1F("x6_25_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .25", 40, 0, 200)
	x6_30_rlow = TH1F("x6_30_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .30", 40, 0, 200)
	x6_35_rlow = TH1F("x6_35_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .35", 40, 0, 200)
	x6_40_rlow = TH1F("x6_40_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .40", 40, 0, 200)
	x6_45_rlow = TH1F("x6_45_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .45", 40, 0, 200)
	x6_50_rlow = TH1F("x6_50_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .50", 40, 0, 200)
	x6_55_rlow = TH1F("x6_55_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .55", 40, 0, 200)
	x6_60_rlow = TH1F("x6_60_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .60", 40, 0, 200)
	x6_65_rlow = TH1F("x6_65_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .65", 40, 0, 200)
	x6_70_rlow = TH1F("x6_70_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .70", 40, 0, 200)
	x6_75_rlow = TH1F("x6_75_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .75", 40, 0, 200)
	x6_80_rlow = TH1F("x6_80_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .80", 40, 0, 200)
	x6_85_rlow = TH1F("x6_85_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .85", 40, 0, 200)
	x6_90_rlow = TH1F("x6_90_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .90", 40, 0, 200)
	x6_91_rlow = TH1F("x6_91_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .91", 40, 0, 200)
	x6_92_rlow = TH1F("x6_92_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .92", 40, 0, 200)
	x6_93_rlow = TH1F("x6_93_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .93", 40, 0, 200)
	x6_94_rlow = TH1F("x6_94_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .94", 40, 0, 200)
	x6_95_rlow = TH1F("x6_95_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .95", 40, 0, 200)
	x6_96_rlow = TH1F("x6_96_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .96", 40, 0, 200)
	x6_97_rlow = TH1F("x6_97_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .97", 40, 0, 200)
	x6_98_rlow = TH1F("x6_98_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .98", 40, 0, 200)
	x6_99_rlow = TH1F("x6_99_rlow", "Softdrop Mass For RetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .99", 40, 0, 200)


	# PN Comparison Plots
	h100 = TH2F("h100", "ParticleNetMD vs. ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1, 100, 0, 1)
	h101 = TH2F("h101", "ParticleNetMD vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1, 100, 0, 1)
	h102 = TH2F("h102", "ParticleNetMDRetrain vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1, 100, 0, 1)
	
	
	nocut = 0
	npcut = 0
	njcut = 0
	pcut = 0
	jcut = 0
	nsubcut = 0

	#trigcut = 0

	final = 0

	pass_events = 0
	fail_events = 0
	
	pass_events_r = 0
	fail_events_r = 0

	total_events = 0
	num_pass = 0
	ppt_pass = 0
	dir_prompt_pass = 0
	jpt_pass = 0
	peta_pass = 0
	jeta_pass = 0
	pid_pass = 0
	jid_pass = 0
	jsoft_pass = 0
	trig_pass = 0
	n2_pass = 0
	rho_pass = 0
	dR_pass = 0
	pass_pass_weight = 0
	fail_pass_weight = 0
	pass_pass = 0
	fail_pass = 0

	pass_pass_weight_r = 0
	fail_pass_weight_r = 0
	pass_pass_r = 0
	fail_pass_r = 0


	Chain = ROOT.TChain("Events")
	print(sample[0])
	
	Chain.Add(sample[0])

	Rdf_noCut = RDF(Chain)
	nocut += float(Rdf_noCut.Count().GetValue())
	total_events += float(Rdf_noCut.Count().GetValue())

	
	
	if sample[2] == 1: 
		Rdf_noCut = Rdf_noCut.Filter("(HLT_Photon110EB_TightID_TightIso > 0. || HLT_Photon200 >0.0)")
	elif sample[2] == 2:
		Rdf_noCut = Rdf_noCut.Filter("(HLT_Photon200 >0.0)")

	trig_pass += float(Rdf_noCut.Count().GetValue())

	Rdf_PreSel = Rdf_noCut.Filter("nPhoton > 0.", "Number of Photons Cut")
	npcut += float(Rdf_PreSel.Count().GetValue())

	Rdf_PreSel = Rdf_PreSel.Filter("nselectedPatJetsAK8PFPuppi > 0.", "Number of Jets Cut")
	njcut += float(Rdf_PreSel.Count().GetValue())
	num_pass += float(Rdf_PreSel.Count().GetValue())

	Rdf_cflow = Rdf_PreSel.Filter("PPT(Photon_pt, nPhoton)")
	ppt_pass += float(Rdf_cflow.Count().GetValue())
	#Direct Prompt Photon CutFlow
	if sample[3] == "GJ":
		Rdf_cflow = Rdf_cflow.Filter("dir_prompt(nGenPart, GenPart_status, GenPart_genPartIdxMother, GenPart_pdgId, GenPart_phi, GenPart_eta)")
		dir_prompt_pass += float(Rdf_cflow.Count().GetValue())
	if sample[3] == "QCD":
		Rdf_cflow = Rdf_cflow.Filter("!dir_prompt(nGenPart, GenPart_status, GenPart_genPartIdxMother, GenPart_pdgId, GenPart_phi, GenPart_eta)")
		dir_prompt_pass += float(Rdf_cflow.Count().GetValue())


	Rdf_cflow = Rdf_cflow.Filter("JPT(selectedPatJetsAK8PFPuppi_pt_nom, nselectedPatJetsAK8PFPuppi)")
	jpt_pass += float(Rdf_cflow.Count().GetValue())

	Rdf_cflow = Rdf_cflow.Filter("PETA(Photon_pt, Photon_eta, nPhoton)")
	peta_pass += float(Rdf_cflow.Count().GetValue())

	Rdf_cflow = Rdf_cflow.Filter("JETA(selectedPatJetsAK8PFPuppi_pt_nom, selectedPatJetsAK8PFPuppi_eta, nselectedPatJetsAK8PFPuppi)")
	jeta_pass += float(Rdf_cflow.Count().GetValue())

	Rdf_cflow = Rdf_cflow.Filter("PID(Photon_pt, Photon_eta, Photon_cutBased, nPhoton)")
	pid_pass += float(Rdf_cflow.Count().GetValue())

	Rdf_cflow = Rdf_cflow.Filter("JID(selectedPatJetsAK8PFPuppi_pt_nom, selectedPatJetsAK8PFPuppi_eta, selectedPatJetsAK8PFPuppi_jetId, nselectedPatJetsAK8PFPuppi)")
	jid_pass += float(Rdf_cflow.Count().GetValue())

	Rdf_cflow = Rdf_cflow.Filter("JSOFT(selectedPatJetsAK8PFPuppi_pt_nom, selectedPatJetsAK8PFPuppi_eta, selectedPatJetsAK8PFPuppi_jetId,selectedPatJetsAK8PFPuppi_msoftdrop_raw, nselectedPatJetsAK8PFPuppi)")
	jsoft_pass += float(Rdf_cflow.Count().GetValue())
       
		
	Rdf_cflow = Rdf_cflow.Define("jIndex", "jet_index_define(nselectedPatJetsAK8PFPuppi, selectedPatJetsAK8PFPuppi_pt_nom, selectedPatJetsAK8PFPuppi_eta, selectedPatJetsAK8PFPuppi_msoftdrop_raw, selectedPatJetsAK8PFPuppi_jetId)")
	Rdf_cflow = Rdf_cflow.Define("pIndex", "photon_index_define(nPhoton, Photon_pt, Photon_eta, Photon_cutBased)")


	Rdf_cflow = Rdf_cflow.Define("Rho", "rho(selectedPatJetsAK8PFPuppi_pt_nom[jIndex], selectedPatJetsAK8PFPuppi_msoftdrop_raw[jIndex])")
	Rdf_cflow = Rdf_cflow.Filter("Rho > -7 && Rho < -2")
		
	rho_pass += float(Rdf_cflow.Count().GetValue())

	
	#ROOT.gInterpreter.Declare('#include "Help.h"')
	Rdf_PreSel = Rdf_PreSel.Define("jIndex", "jet_index_define(nselectedPatJetsAK8PFPuppi, selectedPatJetsAK8PFPuppi_pt_nom, selectedPatJetsAK8PFPuppi_eta, selectedPatJetsAK8PFPuppi_msoftdrop_raw, selectedPatJetsAK8PFPuppi_jetId)")
	Rdf_PreSel = Rdf_PreSel.Define("pIndex", "photon_index_define(nPhoton, Photon_pt, Photon_eta, Photon_cutBased)")
	
	#Direct Prompt Filter
	if sample[3] == "GJ":
		Rdf_PreSel = Rdf_PreSel.Filter("dir_prompt(nGenPart, GenPart_status, GenPart_genPartIdxMother, GenPart_pdgId, GenPart_phi, GenPart_eta)", "Direct Prompt Photon Required")
	if sample[3] == "QCD":
		Rdf_PreSel = Rdf_PreSel.Filter("!dir_prompt(nGenPart, GenPart_status, GenPart_genPartIdxMother, GenPart_pdgId, GenPart_phi, GenPart_eta)", "Direct Prompt Photon Rejected")

	#Trigger Filter
	if sample[2] == 1: 
		Rdf_PreSel = Rdf_PreSel.Filter("(HLT_Photon110EB_TightID_TightIso > 0. || HLT_Photon200 >0.0)")
	elif sample[2] == 2:
		Rdf_PreSel = Rdf_PreSel.Filter("(HLT_Photon200 >0.0)")

#	trigcut += float(Rdf_PreSel.Count().GetValue())

	Rdf = Rdf_PreSel.Filter("pIndex >= 0", "Photon Cuts")
	pcut += float(Rdf.Count().GetValue())
	
		
	Rdf = Rdf.Filter("jIndex >= 0", "Jet Cuts")
	jcut += float(Rdf.Count().GetValue())

	if sample[3] == "data":
		Rdf = Rdf.Define("jM_uncorr", "selectedPatJetsAK8PFPuppi_msoftdrop_raw[jIndex]")
	else:
		Rdf = Rdf.Define("jM_uncorr", "selectedPatJetsAK8PFPuppi_msoftdrop_raw[jIndex]*selectedPatJetsAK8PFPuppi_corr_JER[jIndex]")

#	print("Test1")	
#        print(float(Rdf.Count().GetValue()))
	Rdf = Rdf.Define("jEta", "selectedPatJetsAK8PFPuppi_eta[jIndex]")
	Rdf = Rdf.Define("jPhi", "selectedPatJetsAK8PFPuppi_phi[jIndex]")
	Rdf = Rdf.Define("jPt", "selectedPatJetsAK8PFPuppi_pt_nom[jIndex]")
	Rdf = Rdf.Define("pPt", "Photon_pt[pIndex]")
	Rdf = Rdf.Define("pEta", "Photon_eta[pIndex]")
	Rdf = Rdf.Define("pPhi", "Photon_phi[pIndex]")
	Rdf = Rdf.Define("N2", "selectedPatJetsAK8PFPuppi_n2b1[jIndex]")
	Rdf = Rdf.Define("jID", "selectedPatJetsAK8PFPuppi_jetId[jIndex]")
	Rdf = Rdf.Define("jM", "jM_uncorr*JMC_corr(jM_uncorr,jPt,jEta)")
	#Rdf = Rdf.Define("n2ddt", "ddt(jPt, jM, N2)")

	Rdf = Rdf.Define("Rho", "rho(jPt, jM)")

	Rdf = Rdf.Define("dR", "deltaR(jEta, pEta, jPhi, pPhi)")
        Rdf = Rdf.Define("pCut", "Photon_cutBased[pIndex]")

	Rdf = Rdf.Define("PV_Good", "PV_npvsGood")
        Rdf = Rdf.Define("nj4", "nJet")
        Rdf = Rdf.Define("ak4_nomatch", "ak4_match(nj4, Jet_eta, Jet_phi, jEta, jPhi, Jet_pt, Jet_btagDeepFlavB)") #AK4 IDs that do NOT match the boosted AK8 jet sorted by btag score

        Rdf = Rdf.Define("j4eta", "ak4_ret(ak4_nomatch, Jet_eta)[0]")
        Rdf = Rdf.Define("j4phi", "ak4_ret(ak4_nomatch, Jet_phi)[0]")
        Rdf = Rdf.Define("jBtag", "ak4_ret(ak4_nomatch, Jet_btagDeepFlavB)[0]")

        Rdf = Rdf.Define("METpt", "MET_pt")
        Rdf = Rdf.Define("MET_Et", "MET_sumEt")
        Rdf = Rdf.Define("PuppiMETpt", "PuppiMET_pt")
        Rdf = Rdf.Define("PuppiMET_Et", "PuppiMET_sumEt")
#	Rdf = Rdf.Define("n2ddt", "ddt(jPt, jM, N2)")
	
	Rdf = Rdf.Define("Xqq", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probXqq[jIndex]")
	Rdf = Rdf.Define("Xcc", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probXcc[jIndex]")
	Rdf = Rdf.Define("Xbb", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probXbb[jIndex]")
	Rdf = Rdf.Define("QCDothers", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probQCD[jIndex]")
	Rdf = Rdf.Define("QCDb", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probQCDb[jIndex]")
	Rdf = Rdf.Define("QCDc", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probQCDc[jIndex]")
	Rdf = Rdf.Define("QCDbb", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probQCDbb[jIndex]")
	Rdf = Rdf.Define("QCDcc", "selectedPatJetsAK8PFPuppi_ParticleNetMD_probQCDcc[jIndex]")
	Rdf = Rdf.Define("QCD", "QCDothers+QCDb+QCDc+QCDbb+QCDcc")
	Rdf = Rdf.Define("Xqq_QCD", "Xqq/(Xqq+QCD)")
	Rdf = Rdf.Define("Xcc_QCD", "(Xcc)/(QCD+Xcc)")
	Rdf = Rdf.Define("Xbb_QCD", "Xbb/(QCD+Xbb)")
	Rdf = Rdf.Define("AllQQ", "(Xqq+Xcc+Xbb)/(Xqq+QCD+Xcc+Xbb)")

	Rdf = Rdf.Define("Xqq_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probXqq[jIndex]")
	Rdf = Rdf.Define("Xcc_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probXcc[jIndex]")
	Rdf = Rdf.Define("Xbb_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probXbb[jIndex]")
	Rdf = Rdf.Define("QCDothers_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probQCD[jIndex]")
	Rdf = Rdf.Define("QCDb_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probQCDb[jIndex]")
	Rdf = Rdf.Define("QCDc_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probQCDc[jIndex]")
	Rdf = Rdf.Define("QCDbb_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probQCDbb[jIndex]")
	Rdf = Rdf.Define("QCDcc_Retrain", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrain_probQCDcc[jIndex]")
	Rdf = Rdf.Define("QCD_Retrain", "QCDothers_Retrain+QCDb_Retrain+QCDc_Retrain+QCDbb_Retrain+QCDcc_Retrain")
	Rdf = Rdf.Define("Xqq_QCD_Retrain", "Xqq_Retrain/(Xqq_Retrain+QCD_Retrain)")
	Rdf = Rdf.Define("Xcc_QCD_Retrain", "(Xcc_Retrain)/(QCD_Retrain+Xcc_Retrain)")
	Rdf = Rdf.Define("Xbb_QCD_Retrain", "Xbb_Retrain/(QCD_Retrain+Xbb_Retrain)")
	Rdf = Rdf.Define("AllQQ_Retrain", "(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xqq_Retrain+QCD_Retrain+Xcc_Retrain+Xbb_Retrain)")

	Rdf = Rdf.Define("Xqq_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probXqq[jIndex]")
	Rdf = Rdf.Define("Xcc_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probXcc[jIndex]")
	Rdf = Rdf.Define("Xbb_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probXbb[jIndex]")
	Rdf = Rdf.Define("QCDothers_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probQCD[jIndex]")
	Rdf = Rdf.Define("QCDb_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probQCDb[jIndex]")
	Rdf = Rdf.Define("QCDc_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probQCDc[jIndex]")
	Rdf = Rdf.Define("QCDbb_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probQCDbb[jIndex]")
	Rdf = Rdf.Define("QCDcc_RetrainLowPT", "selectedPatJetsAK8PFPuppi_ParticleNetMDRetrainLowPT_probQCDcc[jIndex]")
	Rdf = Rdf.Define("QCD_RetrainLowPT", "QCDothers_RetrainLowPT+QCDb_RetrainLowPT+QCDc_RetrainLowPT+QCDbb_RetrainLowPT+QCDcc_RetrainLowPT")
	Rdf = Rdf.Define("Xqq_QCD_RetrainLowPT", "Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT)")
	Rdf = Rdf.Define("Xcc_QCD_RetrainLowPT", "(Xcc_RetrainLowPT)/(QCD_RetrainLowPT+Xcc_RetrainLowPT)")
	Rdf = Rdf.Define("Xbb_QCD_RetrainLowPT", "Xbb_RetrainLowPT/(QCD_RetrainLowPT+Xbb_RetrainLowPT)")
	Rdf = Rdf.Define("AllQQ_RetrainLowPT", "(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xqq_RetrainLowPT+QCD_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)")



	Rdf = Rdf.Define("jHT", "HT(Jet_pt, Jet_eta)")
	Rdf = Rdf.Define("jHT_AK8", "HT_AK8(selectedPatJetsAK8PFPuppi_pt_nom, selectedPatJetsAK8PFPuppi_eta)")
	
	Rdf = Rdf.Define("jPt_AK4", "Jet_pt[0]")

#	print("Test2")	
#        print(float(Rdf.Count().GetValue()))
        if sample[3] == "mc" or sample[3] == "GJ" or sample[3] == "QCD":
                Rdf = Rdf.Define("xs_lumi", sample[1])
                Rdf = Rdf.Define("weight", "xs_lumi*puWeight")
		# Pileup Systematic Weights
                Rdf = Rdf.Define("weight_Up", "xs_lumi*puWeightUp")
                Rdf = Rdf.Define("weight_Down", "xs_lumi*puWeightDown")
        elif sample[3] == "data":
                Rdf = Rdf.Define("weight", sample[1])


	
	
	Rdf_Final = Rdf.Filter("N2 >= 0.0", "N2>0 Cut")
	Rdf_Final_noRho = Rdf_Final.Filter("dR>= 2.2", "dR Cut") # no Rho cut version
	Rdf_Final = Rdf_Final.Filter("Rho > -7 && Rho < -2", "Rho Cut")
	Rdf_Final = Rdf_Final.Filter("dR >= 2.2", "dR Cut")
	dR_pass += float(Rdf_Final.Count().GetValue())

        Rdf_MET = Rdf_Final.Filter("PuppiMETpt < 75") #Additional MET cut for btag testing
        Rdf_Final = Rdf_Final.Filter("PuppiMETpt < 75 && jBtag < 0.049", "TTBar Veto")
	Rdf_Final_noRho = Rdf_Final_noRho.Filter("PuppiMETpt < 75 && jBtag < 0.049", "TTBar Veto") # no Rho cut version

        final += float(Rdf_Final.Count().GetValue())
#	print(final)	

	# Systematics
        if sample[3] == "mc" or sample[3] == "GJ" or sample[3] == "QCD":
		Rdf_Final = Rdf_Final.Define("jPt_jerUp", "selectedPatJetsAK8PFPuppi_pt_jerUp[jIndex]")
		Rdf_Final = Rdf_Final.Define("jPt_jerDown", "selectedPatJetsAK8PFPuppi_pt_jerDown[jIndex]")
		Rdf_Final = Rdf_Final.Define("jM_uncorr_jerUp", "jM_uncorr * (jPt_jerUp / jPt)")
		Rdf_Final = Rdf_Final.Define("jM_uncorr_jerDown", "jM_uncorr * (jPt_jerDown / jPt)")
		Rdf_Final = Rdf_Final.Define("jM_jerUp", "jM * (jPt_jerUp / jPt)")
		Rdf_Final = Rdf_Final.Define("jM_jerDown", "jM * (jPt_jerDown / jPt)")
	
		# JES Correlated Factors
		jes_mass_comment = '''
		Rdf_Final = Rdf_Final.Define("jM_jesAbsBiasUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesAbsoluteMPFBiasUp[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesAbsScaleUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesAbsoluteScaleUp[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesFlavQCDUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesFlavorQCDUp[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesFragUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesFragmentationUp[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPileDataMCUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpDataMCUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtBBUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtBBUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtEC1Up", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtEC1Up[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtEC2Up", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtEC2Up[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtHFUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtHFUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtRefUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtRefUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelFSRUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativeFSRUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelJERHFUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativeJERHFUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelPtBBUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativePtBBUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelPtHFUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativePtHFUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelBalUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativeBalUp[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPionECALUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesSinglePionECALUp[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPionHCALUp", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesSinglePionHCALUp[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		'''
		Rdf_Final = Rdf_Final.Define("jPt_jesAbsBiasUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesAbsoluteMPFBiasUp[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesAbsScaleUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesAbsoluteScaleUp[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesFlavQCDUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesFlavorQCDUp[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesFragUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesFragmentationUp[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPileDataMCUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpDataMCUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtBBUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtBBUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtEC1Up", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtEC1Up[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtEC2Up", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtEC2Up[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtHFUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtHFUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtRefUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtRefUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelFSRUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativeFSRUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelJERHFUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativeJERHFUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelPtBBUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativePtBBUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelPtHFUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativePtHFUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelBalUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativeBalUp[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPionECALUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesSinglePionECALUp[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPionHCALUp", "pow(((selectedPatJetsAK8PFPuppi_pt_jesSinglePionHCALUp[jIndex] - jPt)/(1.0 * jPt)),2)")
		
		jes_mass_comment2 = '''

		Rdf_Final = Rdf_Final.Define("jM_jesAbsBiasDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesAbsoluteMPFBiasDown[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesAbsScaleDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesAbsoluteScaleDown[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesFlavQCDDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesFlavorQCDDown[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesFragDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesFragmentationDown[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPileDataMCDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpDataMCDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtBBDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtBBDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtEC1Down", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtEC1Down[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtEC2Down", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtEC2Down[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtHFDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtHFDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPilePtRefDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesPileUpPtRefDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelFSRDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativeFSRDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelJERHFDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativeJERHFDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelPtBBDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativePtBBDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelPtHFDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativePtHFDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesRelBalDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesRelativeBalDown[jIndex] - jM_uncorr)/(2.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPionECALDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesSinglePionECALDown[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		Rdf_Final = Rdf_Final.Define("jM_jesPionHCALDown", "pow(((selectedPatJetsAK8PFPuppi_msoftdrop_jesSinglePionHCALDown[jIndex] - jM_uncorr)/(1.0 * jM_uncorr)),2)")
		'''

		Rdf_Final = Rdf_Final.Define("jPt_jesAbsBiasDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesAbsoluteMPFBiasDown[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesAbsScaleDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesAbsoluteScaleDown[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesFlavQCDDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesFlavorQCDDown[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesFragDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesFragmentationDown[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPileDataMCDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpDataMCDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtBBDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtBBDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtEC1Down", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtEC1Down[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtEC2Down", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtEC2Down[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtHFDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtHFDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPilePtRefDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesPileUpPtRefDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelFSRDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativeFSRDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelJERHFDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativeJERHFDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelPtBBDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativePtBBDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelPtHFDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativePtHFDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesRelBalDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesRelativeBalDown[jIndex] - jPt)/(2.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPionECALDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesSinglePionECALDown[jIndex] - jPt)/(1.0 * jPt)),2)")
		Rdf_Final = Rdf_Final.Define("jPt_jesPionHCALDown", "pow(((selectedPatJetsAK8PFPuppi_pt_jesSinglePionHCALDown[jIndex] - jPt)/(1.0 * jPt)),2)")


#		Rdf_Final = Rdf_Final.Define("jM_jesUp_Delta", "jM_jesAbsBiasUp+jM_jesAbsScaleUp+jM_jesFlavQCDUp+jM_jesFragUp+jM_jesPileDataMCUp+jM_jesPilePtBBUp+jM_jesPilePtEC1Up+jM_jesPilePtEC2Up+jM_jesPilePtHFUp+jM_jesPilePtRefUp+jM_jesRelFSRUp+jM_jesRelJERHFUp+jM_jesRelPtBBUp+jM_jesRelPtHFUp+jM_jesRelBalUp+jM_jesPionECALUp+jM_jesPionHCALUp")
		Rdf_Final = Rdf_Final.Define("jPt_jesUp_Delta", "jPt_jesAbsBiasUp+jPt_jesAbsScaleUp+jPt_jesFlavQCDUp+jPt_jesFragUp+jPt_jesPileDataMCUp+jPt_jesPilePtBBUp+jPt_jesPilePtEC1Up+jPt_jesPilePtEC2Up+jPt_jesPilePtHFUp+jPt_jesPilePtRefUp+jPt_jesRelFSRUp+jPt_jesRelJERHFUp+jPt_jesRelPtBBUp+jPt_jesRelPtHFUp+jPt_jesRelBalUp+jPt_jesPionECALUp+jPt_jesPionHCALUp")
#		Rdf_Final = Rdf_Final.Define("jM_jesDown_Delta", "jM_jesAbsBiasDown+jM_jesAbsScaleDown+jM_jesFlavQCDDown+jM_jesFragDown+jM_jesPileDataMCDown+jM_jesPilePtBBDown+jM_jesPilePtEC1Down+jM_jesPilePtEC2Down+jM_jesPilePtHFDown+jM_jesPilePtRefDown+jM_jesRelFSRDown+jM_jesRelJERHFDown+jM_jesRelPtBBDown+jM_jesRelPtHFDown+jM_jesRelBalDown+jM_jesPionECALDown+jM_jesPionHCALDown")
		Rdf_Final = Rdf_Final.Define("jPt_jesDown_Delta", "jPt_jesAbsBiasDown+jPt_jesAbsScaleDown+jPt_jesFlavQCDDown+jPt_jesFragDown+jPt_jesPileDataMCDown+jPt_jesPilePtBBDown+jPt_jesPilePtEC1Down+jPt_jesPilePtEC2Down+jPt_jesPilePtHFDown+jPt_jesPilePtRefDown+jPt_jesRelFSRDown+jPt_jesRelJERHFDown+jPt_jesRelPtBBDown+jPt_jesRelPtHFDown+jPt_jesRelBalDown+jPt_jesPionECALDown+jPt_jesPionHCALDown")
	

		Rdf_Final = Rdf_Final.Define("jPt_jesUp", "jPt * (1.0 + sqrt(jPt_jesUp_Delta))")
		Rdf_Final = Rdf_Final.Define("jPt_jesDown", "jPt * (1.0 - sqrt(jPt_jesDown_Delta))")
		
#		Rdf_Final = Rdf_Final.Define("jM_uncorr_jesUp", "jM_uncorr * (1.0 + sqrt(jM_jesUp_Delta))")
#		Rdf_Final = Rdf_Final.Define("jM_jesUp", "jM_uncorr_jesUp*JMC_corr(jM_uncorr_jesUp,jPt_jesUp,jEta)")
#		Rdf_Final = Rdf_Final.Define("jM_uncorr_jesDown", "jM_uncorr * (1.0 - sqrt(jM_jesDown_Delta))")
#		Rdf_Final = Rdf_Final.Define("jM_jesDown", "jM_uncorr_jesDown*JMC_corr(jM_uncorr_jesDown,jPt_jesDown,jEta)")

		Rdf_Final = Rdf_Final.Define("jM_uncorr_jesUp", "jM_uncorr * (jPt_jesUp / jPt)")
		Rdf_Final = Rdf_Final.Define("jM_jesUp", "jM * (jPt_jesUp / jPt)")
		Rdf_Final = Rdf_Final.Define("jM_uncorr_jesDown", "jM_uncorr * (jPt_jesDown / jPt)")
		Rdf_Final = Rdf_Final.Define("jM_jesDown", "jM * (jPt_jesDown / jPt)")

	xt1 = Rdf_Final.Histo1D(("xt1", "Particle Net Xqq Score", 100, 0, 1), "Xqq", "weight")
	xt1 = xt1.Clone()
	xt1.SetTitle("Particle Net Xqq Score")
	xt1.SetXTitle("Xqq Score")
	x1.Add(xt1)

	xt1_1 = Rdf_Final.Histo1D(("xt1_1", "Particle Net Xqq/(Xqq+QCD) Score", 100, 0, 1), "Xqq_QCD", "weight")
	xt1_1 = xt1_1.Clone()
	xt1_1.SetTitle("Particle Net Xqq/(Xqq+QCD) Score")
	xt1_1.SetXTitle("Xqq/(Xqq+QCD) Score")
	x1_1.Add(xt1_1)
	
	xt3 = Rdf_Final.Histo1D(("xt3", "Particle Net QCD Score", 100, 0, 1), "QCD", "weight")
	xt3 = xt3.Clone()
	xt3.SetTitle("Particle Net QCD Score")
	xt3.SetXTitle("QCD Score")
	x3.Add(xt3)
	
	xt4 = Rdf_Final.Histo1D(("xt4", "Particle Net Xcc Score", 100, 0, 1), "Xcc", "weight")
	xt4 = xt4.Clone()
	xt4.SetTitle("Particle Net Xcc Score")
	xt4.SetXTitle("Xcc Score")
	x4.Add(xt4)
	
	xt4_1 = Rdf_Final.Histo1D(("xt4_1", "Particle Net (Xcc)/(Xcc+QCD) Score", 100, 0, 1), "Xcc_QCD", "weight")
	xt4_1 = xt4_1.Clone()
	xt4_1.SetTitle("Particle Net (Xqq+Xcc)/(Xqq+QCD) Score")
	xt4_1.SetXTitle("Xqq/(Xqq+QCD) Score")
	x4_1.Add(xt4_1)
	
	xt5 = Rdf_Final.Histo1D(("xt5", "Particle Net Xbb Score", 100, 0, 1), "Xbb", "weight")
	xt5 = xt5.Clone()
	xt5.SetTitle("Particle Net Xbb Score")
	xt5.SetXTitle("Xbb Score")
	x5.Add(xt5)
	
	xt6 = Rdf_Final.Histo1D(("xt6", "Particle Net (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 100, 0, 1), "AllQQ", "weight")
	xt6 = xt6.Clone()
	xt6.SetTitle("Particle Net (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	xt6.SetXTitle("Xqq/(Xqq+QCD) Score")
	x6.Add(xt6)
	
	xt7 = Rdf_Final.Histo2D(("xt7", "Softdrop Mass vs. Particle Net (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 40, 0, 200, 100, 0, 1), "jM", "AllQQ", "weight")
	xt7 = xt7.Clone()
	xt7.SetTitle("Softdrop Mass vs. Particle Net (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	xt7.SetXTitle("Softdrop Mass")
	xt7.SetYTitle("(Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	x7.Add(xt7)
	
	xt8 = Rdf_Final.Histo2D(("xt8", "Jet pT vs. Particle Net (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 400, 0, 2000, 100, 0, 1), "jPt", "AllQQ", "weight")
	xt8 = xt8.Clone()
	xt8.SetTitle("Jet pT vs. Particle Net (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	xt8.SetXTitle("Jet pT")
	xt8.SetYTitle("(Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	x8.Add(xt8)

	xt1_r = Rdf_Final.Histo1D(("xt1_r", "Particle Net Retrain Xqq_Retrain Score", 100, 0, 1), "Xqq_Retrain", "weight")
	xt1_r = xt1_r.Clone()
	xt1_r.SetTitle("Particle Net Retrain Xqq_Retrain Score")
	xt1_r.SetXTitle("Xqq_Retrain Score")
	x1_r.Add(xt1_r)

	xt1_1_r = Rdf_Final.Histo1D(("xt1_1_r", "Particle Net Retrain Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score", 100, 0, 1), "Xqq_QCD_Retrain", "weight")
	xt1_1_r = xt1_1_r.Clone()
	xt1_1_r.SetTitle("Particle Net Retrain Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score")
	xt1_1_r.SetXTitle("Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score")
	x1_1_r.Add(xt1_1_r)
	
	xt3_r = Rdf_Final.Histo1D(("xt3_r", "Particle Net Retrain QCD_Retrain Score", 100, 0, 1), "QCD_Retrain", "weight")
	xt3_r = xt3_r.Clone()
	xt3_r.SetTitle("Particle Net Retrain QCD_Retrain Score")
	xt3_r.SetXTitle("QCD_Retrain Score")
	x3_r.Add(xt3_r)
	
	xt4_r = Rdf_Final.Histo1D(("xt4_r", "Particle Net Retrain Xcc_Retrain Score", 100, 0, 1), "Xcc_Retrain", "weight")
	xt4_r = xt4_r.Clone()
	xt4_r.SetTitle("Particle Net Retrain Xcc_Retrain Score")
	xt4_r.SetXTitle("Xcc_Retrain Score")
	x4_r.Add(xt4_r)
	
	xt4_r_1 = Rdf_Final.Histo1D(("xt4_r_1", "Particle Net Retrain (Xcc_Retrain)/(Xcc_Retrain+QCD_Retrain) Score", 100, 0, 1), "Xcc_QCD_Retrain", "weight")
	xt4_r_1 = xt4_r_1.Clone()
	xt4_r_1.SetTitle("Particle Net Retrain (Xqq_Retrain+Xcc_Retrain)/(Xqq_Retrain+QCD_Retrain) Score")
	xt4_r_1.SetXTitle("Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score")
	x4_1_r.Add(xt4_r_1)
	
	xt5_r = Rdf_Final.Histo1D(("xt5_r", "Particle Net Retrain Xbb_Retrain Score", 100, 0, 1), "Xbb_Retrain", "weight")
	xt5_r = xt5_r.Clone()
	xt5_r.SetTitle("Particle Net Retrain Xbb_Retrain Score")
	xt5_r.SetXTitle("Xbb_Retrain Score")
	x5_r.Add(xt5_r)
	
	xt6_r = Rdf_Final.Histo1D(("xt6_r", "Particle Net Retrain (Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xbb_Retrain+Xqq_Retrain+QCD_Retrain) Score", 100, 0, 1), "AllQQ_Retrain", "weight")
	xt6_r = xt6_r.Clone()
	xt6_r.SetTitle("Particle Net Retrain (Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xbb_Retrain+Xqq_Retrain+QCD_Retrain) Score")
	xt6_r.SetXTitle("Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score")
	x6_r.Add(xt6_r)
	
	xt7_r = Rdf_Final.Histo2D(("xt7_r", "Softdrop Mass vs. Particle Net Retrain (Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xbb_Retrain+Xqq_Retrain+QCD_Retrain) Score", 40, 0, 200, 100, 0, 1), "jM", "AllQQ_Retrain", "weight")
	xt7_r = xt7_r.Clone()
	xt7_r.SetTitle("Softdrop Mass vs. Particle Net Retrain (Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xbb_Retrain+Xqq_Retrain+QCD_Retrain) Score")
	xt7_r.SetXTitle("Softdrop Mass")
	xt7_r.SetYTitle("(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xbb_Retrain+Xqq_Retrain+QCD_Retrain) Score")
	x7_r.Add(xt7_r)
	
	xt8_r = Rdf_Final.Histo2D(("xt8_r", "Jet pT vs. Particle Net Retrain (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 400, 0, 2000, 100, 0, 1), "jPt", "AllQQ_Retrain", "weight")
	xt8_r = xt8_r.Clone()
	xt8_r.SetTitle("Jet pT vs. Particle Net Retrain (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	xt8_r.SetXTitle("Jet pT")
	xt8_r.SetYTitle("(Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	x8_r.Add(xt8_r)

	xt1_rlow = Rdf_Final.Histo1D(("xt1_rlow", "Particle Net RetrainLowPT Xqq_RetrainLowPT Score", 100, 0, 1), "Xqq_RetrainLowPT", "weight")
	xt1_rlow = xt1_rlow.Clone()
	xt1_rlow.SetTitle("Particle Net RetrainLowPT Xqq_RetrainLowPT Score")
	xt1_rlow.SetXTitle("Xqq_RetrainLowPT Score")
	x1_rlow.Add(xt1_rlow)

	xt1_1_rlow = Rdf_Final.Histo1D(("xt1_1_rlow", "Particle Net RetrainLowPT Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score", 100, 0, 1), "Xqq_QCD_RetrainLowPT", "weight")
	xt1_1_rlow = xt1_1_rlow.Clone()
	xt1_1_rlow.SetTitle("Particle Net RetrainLowPT Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	xt1_1_rlow.SetXTitle("Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	x1_1_rlow.Add(xt1_1_rlow)
	
	xt3_rlow = Rdf_Final.Histo1D(("xt3_rlow", "Particle Net RetrainLowPT QCD_RetrainLowPT Score", 100, 0, 1), "QCD_RetrainLowPT", "weight")
	xt3_rlow = xt3_rlow.Clone()
	xt3_rlow.SetTitle("Particle Net RetrainLowPT QCD_RetrainLowPT Score")
	xt3_rlow.SetXTitle("QCD_RetrainLowPT Score")
	x3_rlow.Add(xt3_rlow)
	
	xt4_rlow = Rdf_Final.Histo1D(("xt4_rlow", "Particle Net RetrainLowPT Xcc_RetrainLowPT Score", 100, 0, 1), "Xcc_RetrainLowPT", "weight")
	xt4_rlow = xt4_rlow.Clone()
	xt4_rlow.SetTitle("Particle Net RetrainLowPT Xcc_RetrainLowPT Score")
	xt4_rlow.SetXTitle("Xcc_RetrainLowPT Score")
	x4_rlow.Add(xt4_rlow)
	
	xt4_rlow_1 = Rdf_Final.Histo1D(("xt4_rlow_1", "Particle Net RetrainLowPT (Xcc_RetrainLowPT)/(Xcc_RetrainLowPT+QCD_RetrainLowPT) Score", 100, 0, 1), "Xcc_QCD_RetrainLowPT", "weight")
	xt4_rlow_1 = xt4_rlow_1.Clone()
	xt4_rlow_1.SetTitle("Particle Net RetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT)/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	xt4_rlow_1.SetXTitle("Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	x4_1_rlow.Add(xt4_rlow_1)
	
	xt5_rlow = Rdf_Final.Histo1D(("xt5_rlow", "Particle Net RetrainLowPT Xbb_RetrainLowPT Score", 100, 0, 1), "Xbb_RetrainLowPT", "weight")
	xt5_rlow = xt5_rlow.Clone()
	xt5_rlow.SetTitle("Particle Net RetrainLowPT Xbb_RetrainLowPT Score")
	xt5_rlow.SetXTitle("Xbb_RetrainLowPT Score")
	x5_rlow.Add(xt5_rlow)
	
	xt6_rlow = Rdf_Final.Histo1D(("xt6_rlow", "Particle Net RetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xbb_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT) Score", 100, 0, 1), "AllQQ_RetrainLowPT", "weight")
	xt6_rlow = xt6_rlow.Clone()
	xt6_rlow.SetTitle("Particle Net RetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xbb_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	xt6_rlow.SetXTitle("Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	x6_rlow.Add(xt6_rlow)
	
	xt7_rlow = Rdf_Final.Histo2D(("xt7_rlow", "Softdrop Mass vs. Particle Net RetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xbb_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT) Score", 40, 0, 200, 100, 0, 1), "jM", "AllQQ_RetrainLowPT", "weight")
	xt7_rlow = xt7_rlow.Clone()
	xt7_rlow.SetTitle("Softdrop Mass vs. Particle Net RetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xbb_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	xt7_rlow.SetXTitle("Softdrop Mass")
	xt7_rlow.SetYTitle("(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xbb_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	x7_rlow.Add(xt7_rlow)

	xt8_rlow = Rdf_Final.Histo2D(("xt8_rlow", "Jet pT vs. Particle Net RetrainLowPT (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 400, 0, 2000, 100, 0, 1), "jPt", "AllQQ_RetrainLowPT", "weight")
	xt8_rlow = xt8_rlow.Clone()
	xt8_rlow.SetTitle("Jet pT vs. Particle Net RetrainLowPT (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	xt8_rlow.SetXTitle("Jet pT")
	xt8_rlow.SetYTitle("(Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	x8_rlow.Add(xt8_rlow)

	# Comparison Plots
	h100 = TH2F("h100", "ParticleNetMD vs. ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1, 100, 0, 1)
	h101 = TH2F("h101", "ParticleNetMD vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1, 100, 0, 1)
	h102 = TH2F("h102", "ParticleNetMDRetrain vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score", 100, 0, 1, 100, 0, 1)

	j100 = Rdf_Final.Histo2D(("j100", "ParticleNetMD vs. ParticleNetMD Retrain (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 100, 0, 1, 100, 0, 1), "AllQQ", "AllQQ_Retrain", "weight")
	j100 = j100.Clone()
	j100.SetXTitle("PN (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	j100.SetYTitle("PN Retrain (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	h100.Add(j100)

	j101 = Rdf_Final.Histo2D(("j101", "ParticleNetMD vs. ParticleNetMD RetrainLowPT (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 100, 0, 1, 100, 0, 1), "AllQQ", "AllQQ_RetrainLowPT", "weight")
	j101 = j101.Clone()
	j101.SetXTitle("PN (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	j101.SetYTitle("PN RetrainLowPT (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	h101.Add(j101)

	j102 = Rdf_Final.Histo2D(("j102", "ParticleNetMD Retrain vs. ParticleNetMD RetrainLowPT (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score", 100, 0, 1, 100, 0, 1), "AllQQ_Retrain", "AllQQ_RetrainLowPT", "weight")
	j102 = j102.Clone()
	j102.SetXTitle("PN (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	j102.SetYTitle("PN Retrain (Xqq+Xcc+Xbb)/(Xcc+Xbb+Xqq+QCD) Score")
	h102.Add(j102)


#	Rdf_Xqq10 = Rdf_Final.Filter("Xqq_QCD > .10")
#	Rdf_Xqq15 = Rdf_Final.Filter("Xqq_QCD > .15")
#	Rdf_Xqq20 = Rdf_Final.Filter("Xqq_QCD > .20")
#	Rdf_Xqq25 = Rdf_Final.Filter("Xqq_QCD > .25")
#	Rdf_Xqq30 = Rdf_Final.Filter("Xqq_QCD > .30")
#	Rdf_Xqq35 = Rdf_Final.Filter("Xqq_QCD > .35")
#	Rdf_Xqq40 = Rdf_Final.Filter("Xqq_QCD > .40")
#	Rdf_Xqq45 = Rdf_Final.Filter("Xqq_QCD > .45")
#	Rdf_Xqq50 = Rdf_Final.Filter("Xqq_QCD > .50")
#	Rdf_Xqq55 = Rdf_Final.Filter("Xqq_QCD > .55")
#	Rdf_Xqq60 = Rdf_Final.Filter("Xqq_QCD > .60")
#	Rdf_Xqq65 = Rdf_Final.Filter("Xqq_QCD > .65")
#	Rdf_Xqq70 = Rdf_Final.Filter("Xqq_QCD > .70")
#	Rdf_Xqq75 = Rdf_Final.Filter("Xqq_QCD > .75")
	Rdf_Xqq80 = Rdf_Final.Filter("Xqq_QCD > .80")
	Rdf_Xqq85 = Rdf_Final.Filter("Xqq_QCD > .85")
	Rdf_Xqq90 = Rdf_Final.Filter("Xqq_QCD > .90")
	Rdf_Xqq91 = Rdf_Final.Filter("Xqq_QCD > .91")
	Rdf_Xqq92 = Rdf_Final.Filter("Xqq_QCD > .92")
	Rdf_Xqq93 = Rdf_Final.Filter("Xqq_QCD > .93")
	Rdf_Xqq94 = Rdf_Final.Filter("Xqq_QCD > .94")
	Rdf_Xqq95 = Rdf_Final.Filter("Xqq_QCD > .95")
	Rdf_Xqq96 = Rdf_Final.Filter("Xqq_QCD > .96")
	Rdf_Xqq97 = Rdf_Final.Filter("Xqq_QCD > .97")
	Rdf_Xqq98 = Rdf_Final.Filter("Xqq_QCD > .98")
	Rdf_Xqq99 = Rdf_Final.Filter("Xqq_QCD > .99")
	
	Xqq80 = float(Rdf_Xqq80.Count().GetValue())
	Xqq85 = float(Rdf_Xqq85.Count().GetValue())
	Xqq90 = float(Rdf_Xqq90.Count().GetValue())
	Xqq91 = float(Rdf_Xqq91.Count().GetValue())
	Xqq92 = float(Rdf_Xqq92.Count().GetValue())
	Xqq93 = float(Rdf_Xqq93.Count().GetValue())
	Xqq94 = float(Rdf_Xqq94.Count().GetValue())
	Xqq95 = float(Rdf_Xqq95.Count().GetValue())
	Xqq96 = float(Rdf_Xqq96.Count().GetValue())
	Xqq97 = float(Rdf_Xqq97.Count().GetValue())
	Xqq98 = float(Rdf_Xqq98.Count().GetValue())
	Xqq99 = float(Rdf_Xqq99.Count().GetValue())
	
#	Rdf_AllQQ10 = Rdf_Final.Filter("AllQQ > .10")
#	Rdf_AllQQ15 = Rdf_Final.Filter("AllQQ > .15")
#	Rdf_AllQQ20 = Rdf_Final.Filter("AllQQ > .20")
#	Rdf_AllQQ25 = Rdf_Final.Filter("AllQQ > .25")
#	Rdf_AllQQ30 = Rdf_Final.Filter("AllQQ > .30")
#	Rdf_AllQQ35 = Rdf_Final.Filter("AllQQ > .35")
#	Rdf_AllQQ40 = Rdf_Final.Filter("AllQQ > .40")
#	Rdf_AllQQ45 = Rdf_Final.Filter("AllQQ > .45")
#	Rdf_AllQQ50 = Rdf_Final.Filter("AllQQ > .50")
#	Rdf_AllQQ55 = Rdf_Final.Filter("AllQQ > .55")
#	Rdf_AllQQ60 = Rdf_Final.Filter("AllQQ > .60")
#	Rdf_AllQQ65 = Rdf_Final.Filter("AllQQ > .65")
#	Rdf_AllQQ70 = Rdf_Final.Filter("AllQQ > .70")
#	Rdf_AllQQ75 = Rdf_Final.Filter("AllQQ > .75")
	Rdf_AllQQ80 = Rdf_Final.Filter("AllQQ > .80")
	Rdf_AllQQ85 = Rdf_Final.Filter("AllQQ > .85")
	Rdf_AllQQ90 = Rdf_Final.Filter("AllQQ > .90")
	Rdf_AllQQ91 = Rdf_Final.Filter("AllQQ > .91")
	Rdf_AllQQ92 = Rdf_Final.Filter("AllQQ > .92")
	Rdf_AllQQ93 = Rdf_Final.Filter("AllQQ > .93")
	Rdf_AllQQ94 = Rdf_Final.Filter("AllQQ > .94")
	Rdf_AllQQ95 = Rdf_Final.Filter("AllQQ > .95")
	Rdf_AllQQ96 = Rdf_Final.Filter("AllQQ > .96")
	Rdf_AllQQ97 = Rdf_Final.Filter("AllQQ > .97")
	Rdf_AllQQ98 = Rdf_Final.Filter("AllQQ > .98")
	Rdf_AllQQ99 = Rdf_Final.Filter("AllQQ > .99")

	# Failure versions (for alternate widebins)
	Rdf_AllQQ80_Fail = Rdf_Final.Filter("AllQQ < .80")
	Rdf_AllQQ85_Fail = Rdf_Final.Filter("AllQQ < .85")
	Rdf_AllQQ90_Fail = Rdf_Final.Filter("AllQQ < .90")
	Rdf_AllQQ91_Fail = Rdf_Final.Filter("AllQQ < .91")
	Rdf_AllQQ92_Fail = Rdf_Final.Filter("AllQQ < .92")
	Rdf_AllQQ93_Fail = Rdf_Final.Filter("AllQQ < .93")
	Rdf_AllQQ94_Fail = Rdf_Final.Filter("AllQQ < .94")

	
	AllQQ80 = float(Rdf_AllQQ80.Count().GetValue())
	AllQQ85 = float(Rdf_AllQQ85.Count().GetValue())
	AllQQ90 = float(Rdf_AllQQ90.Count().GetValue())
	AllQQ91 = float(Rdf_AllQQ91.Count().GetValue())
	AllQQ92 = float(Rdf_AllQQ92.Count().GetValue())
	AllQQ93 = float(Rdf_AllQQ93.Count().GetValue())
	AllQQ94 = float(Rdf_AllQQ94.Count().GetValue())
	AllQQ95 = float(Rdf_AllQQ95.Count().GetValue())
	AllQQ96 = float(Rdf_AllQQ96.Count().GetValue())
	AllQQ97 = float(Rdf_AllQQ97.Count().GetValue())
	AllQQ98 = float(Rdf_AllQQ98.Count().GetValue())
	AllQQ99 = float(Rdf_AllQQ99.Count().GetValue())


	# Retrains
	Rdf_Xqq10_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .10")
	Rdf_Xqq15_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .15")
	Rdf_Xqq20_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .20")
	Rdf_Xqq25_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .25")
	Rdf_Xqq30_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .30")
	Rdf_Xqq35_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .35")
	Rdf_Xqq40_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .40")
	Rdf_Xqq45_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .45")
	Rdf_Xqq50_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .50")
	Rdf_Xqq55_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .55")
	Rdf_Xqq60_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .60")
	Rdf_Xqq65_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .65")
	Rdf_Xqq70_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .70")
	Rdf_Xqq75_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .75")
	Rdf_Xqq80_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .80")
	Rdf_Xqq85_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .85")
	Rdf_Xqq90_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .90")
	Rdf_Xqq91_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .91")
	Rdf_Xqq92_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .92")
	Rdf_Xqq93_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .93")
	Rdf_Xqq94_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .94")
	Rdf_Xqq95_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .95")
	Rdf_Xqq96_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .96")
	Rdf_Xqq97_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .97")
	Rdf_Xqq98_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .98")
	Rdf_Xqq99_Retrain = Rdf_Final.Filter("Xqq_QCD_Retrain > .99")
	
	Xqq10_Retrain = float(Rdf_Xqq10_Retrain.Count().GetValue())
	Xqq15_Retrain = float(Rdf_Xqq15_Retrain.Count().GetValue())
	Xqq20_Retrain = float(Rdf_Xqq20_Retrain.Count().GetValue())
	Xqq25_Retrain = float(Rdf_Xqq25_Retrain.Count().GetValue())
	Xqq30_Retrain = float(Rdf_Xqq30_Retrain.Count().GetValue())
	Xqq35_Retrain = float(Rdf_Xqq35_Retrain.Count().GetValue())
	Xqq40_Retrain = float(Rdf_Xqq40_Retrain.Count().GetValue())
	Xqq45_Retrain = float(Rdf_Xqq45_Retrain.Count().GetValue())
	Xqq50_Retrain = float(Rdf_Xqq50_Retrain.Count().GetValue())
	Xqq55_Retrain = float(Rdf_Xqq55_Retrain.Count().GetValue())
	Xqq60_Retrain = float(Rdf_Xqq60_Retrain.Count().GetValue())
	Xqq65_Retrain = float(Rdf_Xqq65_Retrain.Count().GetValue())
	Xqq70_Retrain = float(Rdf_Xqq70_Retrain.Count().GetValue())
	Xqq75_Retrain = float(Rdf_Xqq75_Retrain.Count().GetValue())
	Xqq80_Retrain = float(Rdf_Xqq80_Retrain.Count().GetValue())
	Xqq85_Retrain = float(Rdf_Xqq85_Retrain.Count().GetValue())
	Xqq90_Retrain = float(Rdf_Xqq90_Retrain.Count().GetValue())
	Xqq91_Retrain = float(Rdf_Xqq91_Retrain.Count().GetValue())
	Xqq92_Retrain = float(Rdf_Xqq92_Retrain.Count().GetValue())
	Xqq93_Retrain = float(Rdf_Xqq93_Retrain.Count().GetValue())
	Xqq94_Retrain = float(Rdf_Xqq94_Retrain.Count().GetValue())
	Xqq95_Retrain = float(Rdf_Xqq95_Retrain.Count().GetValue())
	Xqq96_Retrain = float(Rdf_Xqq96_Retrain.Count().GetValue())
	Xqq97_Retrain = float(Rdf_Xqq97_Retrain.Count().GetValue())
	Xqq98_Retrain = float(Rdf_Xqq98_Retrain.Count().GetValue())
	Xqq99_Retrain = float(Rdf_Xqq99_Retrain.Count().GetValue())
	
	Rdf_AllQQ1_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .01")
	Rdf_AllQQ2_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .02")
	Rdf_AllQQ3_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .03")
	Rdf_AllQQ4_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .04")
	Rdf_AllQQ5_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .05")
	Rdf_AllQQ6_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .06")
	Rdf_AllQQ7_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .07")
	Rdf_AllQQ8_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .08")
	Rdf_AllQQ9_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .09")
	Rdf_AllQQ10_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .10")
	Rdf_AllQQ11_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .11")
	Rdf_AllQQ12_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .12")
	Rdf_AllQQ13_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .13")
	Rdf_AllQQ14_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .14")
	Rdf_AllQQ15_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .15")
	Rdf_AllQQ20_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .20")
	Rdf_AllQQ25_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .25")
	Rdf_AllQQ30_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .30")
	Rdf_AllQQ35_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .35")
	Rdf_AllQQ40_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .40")
	Rdf_AllQQ45_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .45")
	Rdf_AllQQ50_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .50")
	Rdf_AllQQ55_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .55")
	Rdf_AllQQ60_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .60")
	Rdf_AllQQ65_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .65")
	Rdf_AllQQ70_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .70")
	Rdf_AllQQ75_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .75")
	Rdf_AllQQ80_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .80")
	Rdf_AllQQ85_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .85")
	Rdf_AllQQ90_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .90")
	Rdf_AllQQ91_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .91")
	Rdf_AllQQ92_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .92")
	Rdf_AllQQ93_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .93")
	Rdf_AllQQ94_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .94")
	Rdf_AllQQ95_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .95")
	Rdf_AllQQ96_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .96")
	Rdf_AllQQ97_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .97")
	Rdf_AllQQ98_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .98")
	Rdf_AllQQ99_Retrain = Rdf_Final.Filter("AllQQ_Retrain > .99")
	
	AllQQ1_Retrain = float(Rdf_AllQQ1_Retrain.Count().GetValue())
	AllQQ2_Retrain = float(Rdf_AllQQ2_Retrain.Count().GetValue())
	AllQQ3_Retrain = float(Rdf_AllQQ3_Retrain.Count().GetValue())
	AllQQ4_Retrain = float(Rdf_AllQQ4_Retrain.Count().GetValue())
	AllQQ5_Retrain = float(Rdf_AllQQ5_Retrain.Count().GetValue())
	AllQQ6_Retrain = float(Rdf_AllQQ6_Retrain.Count().GetValue())
	AllQQ7_Retrain = float(Rdf_AllQQ7_Retrain.Count().GetValue())
	AllQQ8_Retrain = float(Rdf_AllQQ8_Retrain.Count().GetValue())
	AllQQ9_Retrain = float(Rdf_AllQQ9_Retrain.Count().GetValue())
	AllQQ10_Retrain = float(Rdf_AllQQ10_Retrain.Count().GetValue())
	AllQQ11_Retrain = float(Rdf_AllQQ11_Retrain.Count().GetValue())
	AllQQ12_Retrain = float(Rdf_AllQQ12_Retrain.Count().GetValue())
	AllQQ13_Retrain = float(Rdf_AllQQ13_Retrain.Count().GetValue())
	AllQQ14_Retrain = float(Rdf_AllQQ14_Retrain.Count().GetValue())
	AllQQ15_Retrain = float(Rdf_AllQQ15_Retrain.Count().GetValue())
	AllQQ20_Retrain = float(Rdf_AllQQ20_Retrain.Count().GetValue())
	AllQQ25_Retrain = float(Rdf_AllQQ25_Retrain.Count().GetValue())
	AllQQ30_Retrain = float(Rdf_AllQQ30_Retrain.Count().GetValue())
	AllQQ35_Retrain = float(Rdf_AllQQ35_Retrain.Count().GetValue())
	AllQQ40_Retrain = float(Rdf_AllQQ40_Retrain.Count().GetValue())
	AllQQ45_Retrain = float(Rdf_AllQQ45_Retrain.Count().GetValue())
	AllQQ50_Retrain = float(Rdf_AllQQ50_Retrain.Count().GetValue())
	AllQQ55_Retrain = float(Rdf_AllQQ55_Retrain.Count().GetValue())
	AllQQ60_Retrain = float(Rdf_AllQQ60_Retrain.Count().GetValue())
	AllQQ65_Retrain = float(Rdf_AllQQ65_Retrain.Count().GetValue())
	AllQQ70_Retrain = float(Rdf_AllQQ70_Retrain.Count().GetValue())
	AllQQ75_Retrain = float(Rdf_AllQQ75_Retrain.Count().GetValue())
	AllQQ80_Retrain = float(Rdf_AllQQ80_Retrain.Count().GetValue())
	AllQQ85_Retrain = float(Rdf_AllQQ85_Retrain.Count().GetValue())
	AllQQ90_Retrain = float(Rdf_AllQQ90_Retrain.Count().GetValue())
	AllQQ91_Retrain = float(Rdf_AllQQ91_Retrain.Count().GetValue())
	AllQQ92_Retrain = float(Rdf_AllQQ92_Retrain.Count().GetValue())
	AllQQ93_Retrain = float(Rdf_AllQQ93_Retrain.Count().GetValue())
	AllQQ94_Retrain = float(Rdf_AllQQ94_Retrain.Count().GetValue())
	AllQQ95_Retrain = float(Rdf_AllQQ95_Retrain.Count().GetValue())
	AllQQ96_Retrain = float(Rdf_AllQQ96_Retrain.Count().GetValue())
	AllQQ97_Retrain = float(Rdf_AllQQ97_Retrain.Count().GetValue())
	AllQQ98_Retrain = float(Rdf_AllQQ98_Retrain.Count().GetValue())
	AllQQ99_Retrain = float(Rdf_AllQQ99_Retrain.Count().GetValue())

	Rdf_Xqq10_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .10")
	Rdf_Xqq15_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .15")
	Rdf_Xqq20_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .20")
	Rdf_Xqq25_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .25")
	Rdf_Xqq30_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .30")
	Rdf_Xqq35_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .35")
	Rdf_Xqq40_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .40")
	Rdf_Xqq45_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .45")
	Rdf_Xqq50_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .50")
	Rdf_Xqq55_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .55")
	Rdf_Xqq60_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .60")
	Rdf_Xqq65_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .65")
	Rdf_Xqq70_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .70")
	Rdf_Xqq75_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .75")
	Rdf_Xqq80_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .80")
	Rdf_Xqq85_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .85")
	Rdf_Xqq90_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .90")
	Rdf_Xqq91_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .91")
	Rdf_Xqq92_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .92")
	Rdf_Xqq93_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .93")
	Rdf_Xqq94_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .94")
	Rdf_Xqq95_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .95")
	Rdf_Xqq96_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .96")
	Rdf_Xqq97_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .97")
	Rdf_Xqq98_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .98")
	Rdf_Xqq99_RetrainLowPT = Rdf_Final.Filter("Xqq_QCD_RetrainLowPT > .99")
	
	Xqq10_RetrainLowPT = float(Rdf_Xqq10_RetrainLowPT.Count().GetValue())
	Xqq15_RetrainLowPT = float(Rdf_Xqq15_RetrainLowPT.Count().GetValue())
	Xqq20_RetrainLowPT = float(Rdf_Xqq20_RetrainLowPT.Count().GetValue())
	Xqq25_RetrainLowPT = float(Rdf_Xqq25_RetrainLowPT.Count().GetValue())
	Xqq30_RetrainLowPT = float(Rdf_Xqq30_RetrainLowPT.Count().GetValue())
	Xqq35_RetrainLowPT = float(Rdf_Xqq35_RetrainLowPT.Count().GetValue())
	Xqq40_RetrainLowPT = float(Rdf_Xqq40_RetrainLowPT.Count().GetValue())
	Xqq45_RetrainLowPT = float(Rdf_Xqq45_RetrainLowPT.Count().GetValue())
	Xqq50_RetrainLowPT = float(Rdf_Xqq50_RetrainLowPT.Count().GetValue())
	Xqq55_RetrainLowPT = float(Rdf_Xqq55_RetrainLowPT.Count().GetValue())
	Xqq60_RetrainLowPT = float(Rdf_Xqq60_RetrainLowPT.Count().GetValue())
	Xqq65_RetrainLowPT = float(Rdf_Xqq65_RetrainLowPT.Count().GetValue())
	Xqq70_RetrainLowPT = float(Rdf_Xqq70_RetrainLowPT.Count().GetValue())
	Xqq75_RetrainLowPT = float(Rdf_Xqq75_RetrainLowPT.Count().GetValue())
	Xqq80_RetrainLowPT = float(Rdf_Xqq80_RetrainLowPT.Count().GetValue())
	Xqq85_RetrainLowPT = float(Rdf_Xqq85_RetrainLowPT.Count().GetValue())
	Xqq90_RetrainLowPT = float(Rdf_Xqq90_RetrainLowPT.Count().GetValue())
	Xqq91_RetrainLowPT = float(Rdf_Xqq91_RetrainLowPT.Count().GetValue())
	Xqq92_RetrainLowPT = float(Rdf_Xqq92_RetrainLowPT.Count().GetValue())
	Xqq93_RetrainLowPT = float(Rdf_Xqq93_RetrainLowPT.Count().GetValue())
	Xqq94_RetrainLowPT = float(Rdf_Xqq94_RetrainLowPT.Count().GetValue())
	Xqq95_RetrainLowPT = float(Rdf_Xqq95_RetrainLowPT.Count().GetValue())
	Xqq96_RetrainLowPT = float(Rdf_Xqq96_RetrainLowPT.Count().GetValue())
	Xqq97_RetrainLowPT = float(Rdf_Xqq97_RetrainLowPT.Count().GetValue())
	Xqq98_RetrainLowPT = float(Rdf_Xqq98_RetrainLowPT.Count().GetValue())
	Xqq99_RetrainLowPT = float(Rdf_Xqq99_RetrainLowPT.Count().GetValue())
	
	Rdf_AllQQ10_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .10")
	Rdf_AllQQ15_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .15")
	Rdf_AllQQ20_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .20")
	Rdf_AllQQ25_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .25")
	Rdf_AllQQ30_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .30")
	Rdf_AllQQ35_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .35")
	Rdf_AllQQ40_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .40")
	Rdf_AllQQ45_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .45")
	Rdf_AllQQ50_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .50")
	Rdf_AllQQ55_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .55")
	Rdf_AllQQ60_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .60")
	Rdf_AllQQ65_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .65")
	Rdf_AllQQ70_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .70")
	Rdf_AllQQ75_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .75")
	Rdf_AllQQ80_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .80")
	Rdf_AllQQ85_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .85")
	Rdf_AllQQ90_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .90")
	Rdf_AllQQ91_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .91")
	Rdf_AllQQ92_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .92")
	Rdf_AllQQ93_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .93")
	Rdf_AllQQ94_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .94")
	Rdf_AllQQ95_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .95")
	Rdf_AllQQ96_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .96")
	Rdf_AllQQ97_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .97")
	Rdf_AllQQ98_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .98")
	Rdf_AllQQ99_RetrainLowPT = Rdf_Final.Filter("AllQQ_RetrainLowPT > .99")
	
	AllQQ10_RetrainLowPT = float(Rdf_AllQQ10_RetrainLowPT.Count().GetValue())
	AllQQ15_RetrainLowPT = float(Rdf_AllQQ15_RetrainLowPT.Count().GetValue())
	AllQQ20_RetrainLowPT = float(Rdf_AllQQ20_RetrainLowPT.Count().GetValue())
	AllQQ25_RetrainLowPT = float(Rdf_AllQQ25_RetrainLowPT.Count().GetValue())
	AllQQ30_RetrainLowPT = float(Rdf_AllQQ30_RetrainLowPT.Count().GetValue())
	AllQQ35_RetrainLowPT = float(Rdf_AllQQ35_RetrainLowPT.Count().GetValue())
	AllQQ40_RetrainLowPT = float(Rdf_AllQQ40_RetrainLowPT.Count().GetValue())
	AllQQ45_RetrainLowPT = float(Rdf_AllQQ45_RetrainLowPT.Count().GetValue())
	AllQQ50_RetrainLowPT = float(Rdf_AllQQ50_RetrainLowPT.Count().GetValue())
	AllQQ55_RetrainLowPT = float(Rdf_AllQQ55_RetrainLowPT.Count().GetValue())
	AllQQ60_RetrainLowPT = float(Rdf_AllQQ60_RetrainLowPT.Count().GetValue())
	AllQQ65_RetrainLowPT = float(Rdf_AllQQ65_RetrainLowPT.Count().GetValue())
	AllQQ70_RetrainLowPT = float(Rdf_AllQQ70_RetrainLowPT.Count().GetValue())
	AllQQ75_RetrainLowPT = float(Rdf_AllQQ75_RetrainLowPT.Count().GetValue())
	AllQQ80_RetrainLowPT = float(Rdf_AllQQ80_RetrainLowPT.Count().GetValue())
	AllQQ85_RetrainLowPT = float(Rdf_AllQQ85_RetrainLowPT.Count().GetValue())
	AllQQ90_RetrainLowPT = float(Rdf_AllQQ90_RetrainLowPT.Count().GetValue())
	AllQQ91_RetrainLowPT = float(Rdf_AllQQ91_RetrainLowPT.Count().GetValue())
	AllQQ92_RetrainLowPT = float(Rdf_AllQQ92_RetrainLowPT.Count().GetValue())
	AllQQ93_RetrainLowPT = float(Rdf_AllQQ93_RetrainLowPT.Count().GetValue())
	AllQQ94_RetrainLowPT = float(Rdf_AllQQ94_RetrainLowPT.Count().GetValue())
	AllQQ95_RetrainLowPT = float(Rdf_AllQQ95_RetrainLowPT.Count().GetValue())
	AllQQ96_RetrainLowPT = float(Rdf_AllQQ96_RetrainLowPT.Count().GetValue())
	AllQQ97_RetrainLowPT = float(Rdf_AllQQ97_RetrainLowPT.Count().GetValue())
	AllQQ98_RetrainLowPT = float(Rdf_AllQQ98_RetrainLowPT.Count().GetValue())
	AllQQ99_RetrainLowPT = float(Rdf_AllQQ99_RetrainLowPT.Count().GetValue())



#	xt2_10 = Rdf_Xqq10.Histo1D(("xt2_10", "Softdrop Mass For Xqq/(Xqq+QCD) > .10", 40, 0, 200), "jM", "weight")
#	xt2_10 = xt2_10.Clone()
#	xt2_10.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .10")
#	xt2_10.SetXTitle("Softdrop Mass")
#	x2_10.Add(xt2_10)

#	xt2_15 = Rdf_Xqq15.Histo1D(("xt2_15", "Softdrop Mass For Xqq/(Xqq+QCD) > .15", 40, 0, 200), "jM", "weight")
#	xt2_15 = xt2_15.Clone()
#	xt2_15.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .15")
#	xt2_15.SetXTitle("Softdrop Mass")
#	x2_15.Add(xt2_15)

#	xt2_20 = Rdf_Xqq20.Histo1D(("xt2_20", "Softdrop Mass For Xqq/(Xqq+QCD) > .20", 40, 0, 200), "jM", "weight")
#	xt2_20 = xt2_20.Clone()
#	xt2_20.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .20")
#	xt2_20.SetXTitle("Softdrop Mass")
#	x2_20.Add(xt2_20)

#	xt2_25 = Rdf_Xqq25.Histo1D(("xt2_25", "Softdrop Mass For Xqq/(Xqq+QCD) > .25", 40, 0, 200), "jM", "weight")
#	xt2_25 = xt2_25.Clone()
#	xt2_25.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .25")
#	xt2_25.SetXTitle("Softdrop Mass")
#	x2_25.Add(xt2_25)

#	xt2_30 = Rdf_Xqq30.Histo1D(("xt2_30", "Softdrop Mass For Xqq/(Xqq+QCD) > .30", 40, 0, 200), "jM", "weight")
#	xt2_30 = xt2_30.Clone()
#	xt2_30.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .30")
#	xt2_30.SetXTitle("Softdrop Mass")
#	x2_30.Add(xt2_30)

#	xt2_35 = Rdf_Xqq35.Histo1D(("xt2_35", "Softdrop Mass For Xqq/(Xqq+QCD) > .35", 40, 0, 200), "jM", "weight")
#	xt2_35 = xt2_35.Clone()
#	xt2_35.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .35")
#	xt2_35.SetXTitle("Softdrop Mass")
#	x2_35.Add(xt2_35)

#	xt2_40 = Rdf_Xqq40.Histo1D(("xt2_40", "Softdrop Mass For Xqq/(Xqq+QCD) > .40", 40, 0, 200), "jM", "weight")
#	xt2_40 = xt2_40.Clone()
#	xt2_40.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .40")
#	xt2_40.SetXTitle("Softdrop Mass")
#	x2_40.Add(xt2_40)

#	xt2_45 = Rdf_Xqq45.Histo1D(("xt2_45", "Softdrop Mass For Xqq/(Xqq+QCD) > .45", 40, 0, 200), "jM", "weight")
#	xt2_45 = xt2_45.Clone()
#	xt2_45.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .45")
#	xt2_45.SetXTitle("Softdrop Mass")
#	x2_45.Add(xt2_45)

#	xt2_50 = Rdf_Xqq50.Histo1D(("xt2_50", "Softdrop Mass For Xqq/(Xqq+QCD) > .50", 40, 0, 200), "jM", "weight")
#	xt2_50 = xt2_50.Clone()
#	xt2_50.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .50")
#	xt2_50.SetXTitle("Softdrop Mass")
#	x2_50.Add(xt2_50)

#	xt2_55 = Rdf_Xqq55.Histo1D(("xt2_55", "Softdrop Mass For Xqq/(Xqq+QCD) > .55", 40, 0, 200), "jM", "weight")
#	xt2_55 = xt2_55.Clone()
#	xt2_55.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .55")
#	xt2_55.SetXTitle("Softdrop Mass")
#	x2_55.Add(xt2_55)

#	xt2_60 = Rdf_Xqq60.Histo1D(("xt2_60", "Softdrop Mass For Xqq/(Xqq+QCD) > .60", 40, 0, 200), "jM", "weight")
#	xt2_60 = xt2_60.Clone()
#	xt2_60.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .60")
#	xt2_60.SetXTitle("Softdrop Mass")
#	x2_60.Add(xt2_60)

#	xt2_65 = Rdf_Xqq65.Histo1D(("xt2_65", "Softdrop Mass For Xqq/(Xqq+QCD) > .65", 40, 0, 200), "jM", "weight")
#	xt2_65 = xt2_65.Clone()
#	xt2_65.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .65")
#	xt2_65.SetXTitle("Softdrop Mass")
#	x2_65.Add(xt2_65)

#	xt2_70 = Rdf_Xqq70.Histo1D(("xt2_70", "Softdrop Mass For Xqq/(Xqq+QCD) > .70", 40, 0, 200), "jM", "weight")
#	xt2_70 = xt2_70.Clone()
#	xt2_70.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .70")
#	xt2_70.SetXTitle("Softdrop Mass")
#	x2_70.Add(xt2_70)

#	xt2_75 = Rdf_Xqq75.Histo1D(("xt2_75", "Softdrop Mass For Xqq/(Xqq+QCD) > .75", 40, 0, 200), "jM", "weight")
#	xt2_75 = xt2_75.Clone()
#	xt2_75.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .75")
#	xt2_75.SetXTitle("Softdrop Mass")
#	x2_75.Add(xt2_75)

	xt2_80 = Rdf_Xqq80.Histo1D(("xt2_80", "Softdrop Mass For Xqq/(Xqq+QCD) > .80", 40, 0, 200), "jM", "weight")
	xt2_80 = xt2_80.Clone()
	xt2_80.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .80")
	xt2_80.SetXTitle("Softdrop Mass")
	x2_80.Add(xt2_80)

	xt2_85 = Rdf_Xqq85.Histo1D(("xt2_85", "Softdrop Mass For Xqq/(Xqq+QCD) > .85", 40, 0, 200), "jM", "weight")
	xt2_85 = xt2_85.Clone()
	xt2_85.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .85")
	xt2_85.SetXTitle("Softdrop Mass")
	x2_85.Add(xt2_85)

	xt2_90 = Rdf_Xqq90.Histo1D(("xt2_90", "Softdrop Mass For Xqq/(Xqq+QCD) > .90", 40, 0, 200), "jM", "weight")
	xt2_90 = xt2_90.Clone()
	xt2_90.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .90")
	xt2_90.SetXTitle("Softdrop Mass")
	x2_90.Add(xt2_90)
	
	xt2_91 = Rdf_Xqq91.Histo1D(("xt2_91", "Softdrop Mass For Xqq/(Xqq+QCD) > .91", 40, 0, 200), "jM", "weight")
	xt2_91 = xt2_91.Clone()
	xt2_91.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .91")
	xt2_91.SetXTitle("Softdrop Mass")
	x2_91.Add(xt2_91)
	
	xt2_92 = Rdf_Xqq92.Histo1D(("xt2_92", "Softdrop Mass For Xqq/(Xqq+QCD) > .92", 40, 0, 200), "jM", "weight")
	xt2_92 = xt2_92.Clone()
	xt2_92.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .92")
	xt2_92.SetXTitle("Softdrop Mass")
	x2_92.Add(xt2_92)
	
	xt2_93 = Rdf_Xqq93.Histo1D(("xt2_93", "Softdrop Mass For Xqq/(Xqq+QCD) > .93", 40, 0, 200), "jM", "weight")
	xt2_93 = xt2_93.Clone()
	xt2_93.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .93")
	xt2_93.SetXTitle("Softdrop Mass")
	x2_93.Add(xt2_93)
	
	xt2_94 = Rdf_Xqq94.Histo1D(("xt2_94", "Softdrop Mass For Xqq/(Xqq+QCD) > .94", 40, 0, 200), "jM", "weight")
	xt2_94 = xt2_94.Clone()
	xt2_94.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .94")
	xt2_94.SetXTitle("Softdrop Mass")
	x2_94.Add(xt2_94)
	
	xt2_95 = Rdf_Xqq95.Histo1D(("xt2_95", "Softdrop Mass For Xqq/(Xqq+QCD) > .95", 40, 0, 200), "jM", "weight")
	xt2_95 = xt2_95.Clone()
	xt2_95.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .95")
	xt2_95.SetXTitle("Softdrop Mass")
	x2_95.Add(xt2_95)
	
	xt2_96 = Rdf_Xqq96.Histo1D(("xt2_96", "Softdrop Mass For Xqq/(Xqq+QCD) > .96", 40, 0, 200), "jM", "weight")
	xt2_96 = xt2_96.Clone()
	xt2_96.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .96")
	xt2_96.SetXTitle("Softdrop Mass")
	x2_96.Add(xt2_96)
	
	xt2_97 = Rdf_Xqq97.Histo1D(("xt2_97", "Softdrop Mass For Xqq/(Xqq+QCD) > .97", 40, 0, 200), "jM", "weight")
	xt2_97 = xt2_97.Clone()
	xt2_97.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .97")
	xt2_97.SetXTitle("Softdrop Mass")
	x2_97.Add(xt2_97)
	
	xt2_98 = Rdf_Xqq98.Histo1D(("xt2_98", "Softdrop Mass For Xqq/(Xqq+QCD) > .98", 40, 0, 200), "jM", "weight")
	xt2_98 = xt2_98.Clone()
	xt2_98.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .98")
	xt2_98.SetXTitle("Softdrop Mass")
	x2_98.Add(xt2_98)
	
	xt2_99 = Rdf_Xqq99.Histo1D(("xt2_99", "Softdrop Mass For Xqq/(Xqq+QCD) > .99", 40, 0, 200), "jM", "weight")
	xt2_99 = xt2_99.Clone()
	xt2_99.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .99")
	xt2_99.SetXTitle("Softdrop Mass")
	x2_99.Add(xt2_99)



	xt2_80 = Rdf_Xqq80.Histo1D(("xt2_80", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .80", 40, 0, 200), "jM", "weight")
	xt2_80 = xt2_80.Clone()
	xt2_80.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .80")
	xt2_80.SetXTitle("Softdrop Mass")
	x2_80.Add(xt2_80)

	xt2_85 = Rdf_Xqq85.Histo1D(("xt2_85", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .85", 40, 0, 200), "jM", "weight")
	xt2_85 = xt2_85.Clone()
	xt2_85.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .85")
	xt2_85.SetXTitle("Softdrop Mass")
	x2_85.Add(xt2_85)

	xt2_90 = Rdf_Xqq90.Histo1D(("xt2_90", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .90", 40, 0, 200), "jM", "weight")
	xt2_90 = xt2_90.Clone()
	xt2_90.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .90")
	xt2_90.SetXTitle("Softdrop Mass")
	x2_90.Add(xt2_90)
	
	xt2_91 = Rdf_Xqq91.Histo1D(("xt2_91", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .91", 40, 0, 200), "jM", "weight")
	xt2_91 = xt2_91.Clone()
	xt2_91.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .91")
	xt2_91.SetXTitle("Softdrop Mass")
	x2_91.Add(xt2_91)
	
	xt2_92 = Rdf_Xqq92.Histo1D(("xt2_92", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .92", 40, 0, 200), "jM", "weight")
	xt2_92 = xt2_92.Clone()
	xt2_92.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .92")
	xt2_92.SetXTitle("Softdrop Mass")
	x2_92.Add(xt2_92)
	
	xt2_93 = Rdf_Xqq93.Histo1D(("xt2_93", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .93", 40, 0, 200), "jM", "weight")
	xt2_93 = xt2_93.Clone()
	xt2_93.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .93")
	xt2_93.SetXTitle("Softdrop Mass")
	x2_93.Add(xt2_93)
	
	xt2_94 = Rdf_Xqq94.Histo1D(("xt2_94", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .94", 40, 0, 200), "jM", "weight")
	xt2_94 = xt2_94.Clone()
	xt2_94.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .94")
	xt2_94.SetXTitle("Softdrop Mass")
	x2_94.Add(xt2_94)
	
	xt2_95 = Rdf_Xqq95.Histo1D(("xt2_95", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .95", 40, 0, 200), "jM", "weight")
	xt2_95 = xt2_95.Clone()
	xt2_95.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .95")
	xt2_95.SetXTitle("Softdrop Mass")
	x2_95.Add(xt2_95)
	
	xt2_96 = Rdf_Xqq96.Histo1D(("xt2_96", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .96", 40, 0, 200), "jM", "weight")
	xt2_96 = xt2_96.Clone()
	xt2_96.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .96")
	xt2_96.SetXTitle("Softdrop Mass")
	x2_96.Add(xt2_96)
	
	xt2_97 = Rdf_Xqq97.Histo1D(("xt2_97", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .97", 40, 0, 200), "jM", "weight")
	xt2_97 = xt2_97.Clone()
	xt2_97.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .97")
	xt2_97.SetXTitle("Softdrop Mass")
	x2_97.Add(xt2_97)
	
	xt2_98 = Rdf_Xqq98.Histo1D(("xt2_98", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .98", 40, 0, 200), "jM", "weight")
	xt2_98 = xt2_98.Clone()
	xt2_98.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .98")
	xt2_98.SetXTitle("Softdrop Mass")
	x2_98.Add(xt2_98)
	
	xt2_99 = Rdf_Xqq99.Histo1D(("xt2_99", "Softdrop Mass For RetrainXqq/(Xqq+QCD) > .99", 40, 0, 200), "jM", "weight")
	xt2_99 = xt2_99.Clone()
	xt2_99.SetTitle("Softdrop Mass For RetrainXqq/(Xqq+QCD) > .99")
	xt2_99.SetXTitle("Softdrop Mass")
	x2_99.Add(xt2_99)




	
#	xt6_10 = Rdf_AllQQ10.Histo1D(("xt6_10", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .10", 40, 0, 200), "jM", "weight")
#	xt6_10 = xt6_10.Clone()
#	xt6_10.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .10")
#	xt6_10.SetXTitle("Softdrop Mass")
#	x6_10.Add(xt6_10)

#	xt6_15 = Rdf_AllQQ15.Histo1D(("xt6_15", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .15", 40, 0, 200), "jM", "weight")
#	xt6_15 = xt6_15.Clone()
#	xt6_15.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .15")
#	xt6_15.SetXTitle("Softdrop Mass")
#	x6_15.Add(xt6_15)

#	xt6_20 = Rdf_AllQQ20.Histo1D(("xt6_20", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .20", 40, 0, 200), "jM", "weight")
#	xt6_20 = xt6_20.Clone()
#	xt6_20.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .20")
#	xt6_20.SetXTitle("Softdrop Mass")
#	x6_20.Add(xt6_20)

#	xt6_25 = Rdf_AllQQ25.Histo1D(("xt6_25", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .25", 40, 0, 200), "jM", "weight")
#	xt6_25 = xt6_25.Clone()
#	xt6_25.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .25")
#	xt6_25.SetXTitle("Softdrop Mass")
#	x6_25.Add(xt6_25)

#	xt6_30 = Rdf_AllQQ30.Histo1D(("xt6_30", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .30", 40, 0, 200), "jM", "weight")
#	xt6_30 = xt6_30.Clone()
#	xt6_30.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .30")
#	xt6_30.SetXTitle("Softdrop Mass")
#	x6_30.Add(xt6_30)

#	xt6_35 = Rdf_AllQQ35.Histo1D(("xt6_35", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .35", 40, 0, 200), "jM", "weight")
#	xt6_35 = xt6_35.Clone()
#	xt6_35.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .35")
#	xt6_35.SetXTitle("Softdrop Mass")
#	x6_35.Add(xt6_35)

#	xt6_40 = Rdf_AllQQ40.Histo1D(("xt6_40", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .40", 40, 0, 200), "jM", "weight")
#	xt6_40 = xt6_40.Clone()
#	xt6_40.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .40")
#	xt6_40.SetXTitle("Softdrop Mass")
#	x6_40.Add(xt6_40)

#	xt6_45 = Rdf_AllQQ45.Histo1D(("xt6_45", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .45", 40, 0, 200), "jM", "weight")
#	xt6_45 = xt6_45.Clone()
#	xt6_45.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .45")
#	xt6_45.SetXTitle("Softdrop Mass")
#	x6_45.Add(xt6_45)

#	xt6_50 = Rdf_AllQQ50.Histo1D(("xt6_50", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .50", 40, 0, 200), "jM", "weight")
#	xt6_50 = xt6_50.Clone()
#	xt6_50.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .50")
#	xt6_50.SetXTitle("Softdrop Mass")
#	x6_50.Add(xt6_50)

#	xt6_55 = Rdf_AllQQ55.Histo1D(("xt6_55", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .55", 40, 0, 200), "jM", "weight")
#	xt6_55 = xt6_55.Clone()
#	xt6_55.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .55")
#	xt6_55.SetXTitle("Softdrop Mass")
#	x6_55.Add(xt6_55)

#	xt6_60 = Rdf_AllQQ60.Histo1D(("xt6_60", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .60", 40, 0, 200), "jM", "weight")
#	xt6_60 = xt6_60.Clone()
#	xt6_60.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .60")
#	xt6_60.SetXTitle("Softdrop Mass")
#	x6_60.Add(xt6_60)

#	xt6_65 = Rdf_AllQQ65.Histo1D(("xt6_65", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .65", 40, 0, 200), "jM", "weight")
#	xt6_65 = xt6_65.Clone()
#	xt6_65.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .65")
#	xt6_65.SetXTitle("Softdrop Mass")
#	x6_65.Add(xt6_65)

#	xt6_70 = Rdf_AllQQ70.Histo1D(("xt6_70", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .70", 40, 0, 200), "jM", "weight")
#	xt6_70 = xt6_70.Clone()
#	xt6_70.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .70")
#	xt6_70.SetXTitle("Softdrop Mass")
#	x6_70.Add(xt6_70)

#	xt6_75 = Rdf_AllQQ75.Histo1D(("xt6_75", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .75", 40, 0, 200), "jM", "weight")
#	xt6_75 = xt6_75.Clone()
#	xt6_75.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .75")
#	xt6_75.SetXTitle("Softdrop Mass")
#	x6_75.Add(xt6_75)

	xt6_80 = Rdf_AllQQ80.Histo1D(("xt6_80", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .80", 40, 0, 200), "jM", "weight")
	xt6_80 = xt6_80.Clone()
	xt6_80.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .80")
	xt6_80.SetXTitle("Softdrop Mass")
	x6_80.Add(xt6_80)

	xt6_85 = Rdf_AllQQ85.Histo1D(("xt6_85", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .85", 40, 0, 200), "jM", "weight")
	xt6_85 = xt6_85.Clone()
	xt6_85.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .85")
	xt6_85.SetXTitle("Softdrop Mass")
	x6_85.Add(xt6_85)

	xt6_90 = Rdf_AllQQ90.Histo1D(("xt6_90", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .90", 40, 0, 200), "jM", "weight")
	xt6_90 = xt6_90.Clone()
	xt6_90.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .90")
	xt6_90.SetXTitle("Softdrop Mass")
	x6_90.Add(xt6_90)
	
	xt6_91 = Rdf_AllQQ91.Histo1D(("xt6_91", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .91", 40, 0, 200), "jM", "weight")
	xt6_91 = xt6_91.Clone()
	xt6_91.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .91")
	xt6_91.SetXTitle("Softdrop Mass")
	x6_91.Add(xt6_91)
	
	xt6_92 = Rdf_AllQQ92.Histo1D(("xt6_92", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .92", 40, 0, 200), "jM", "weight")
	xt6_92 = xt6_92.Clone()
	xt6_92.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .92")
	xt6_92.SetXTitle("Softdrop Mass")
	x6_92.Add(xt6_92)
	
	xt6_93 = Rdf_AllQQ93.Histo1D(("xt6_93", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .93", 40, 0, 200), "jM", "weight")
	xt6_93 = xt6_93.Clone()
	xt6_93.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .93")
	xt6_93.SetXTitle("Softdrop Mass")
	x6_93.Add(xt6_93)
	
	xt6_94 = Rdf_AllQQ94.Histo1D(("xt6_94", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .94", 40, 0, 200), "jM", "weight")
	xt6_94 = xt6_94.Clone()
	xt6_94.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .94")
	xt6_94.SetXTitle("Softdrop Mass")
	x6_94.Add(xt6_94)
	
	xt6_95 = Rdf_AllQQ95.Histo1D(("xt6_95", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .95", 40, 0, 200), "jM", "weight")
	xt6_95 = xt6_95.Clone()
	xt6_95.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .95")
	xt6_95.SetXTitle("Softdrop Mass")
	x6_95.Add(xt6_95)

	xt6_96 = Rdf_AllQQ96.Histo1D(("xt6_96", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .96", 40, 0, 200), "jM", "weight")
	xt6_96 = xt6_96.Clone()
	xt6_96.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .96")
	xt6_96.SetXTitle("Softdrop Mass")
	x6_96.Add(xt6_96)
	
	xt6_97 = Rdf_AllQQ97.Histo1D(("xt6_97", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .97", 40, 0, 200), "jM", "weight")
	xt6_97 = xt6_97.Clone()
	xt6_97.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .97")
	xt6_97.SetXTitle("Softdrop Mass")
	x6_97.Add(xt6_97)
	
	xt6_98 = Rdf_AllQQ98.Histo1D(("xt6_98", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .98", 40, 0, 200), "jM", "weight")
	xt6_98 = xt6_98.Clone()
	xt6_98.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .98")
	xt6_98.SetXTitle("Softdrop Mass")
	x6_98.Add(xt6_98)
	
	xt6_99 = Rdf_AllQQ99.Histo1D(("xt6_99", "Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .99", 40, 0, 200), "jM", "weight")
	xt6_99 = xt6_99.Clone()
	xt6_99.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .99")
	xt6_99.SetXTitle("Softdrop Mass")
	x6_99.Add(xt6_99)



	# Retrain
	xt2_10_r = Rdf_Xqq10_Retrain.Histo1D(("xt2_10_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .10", 40, 0, 200), "jM", "weight")
	xt2_10_r = xt2_10_r.Clone()
	xt2_10_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .10")
	xt2_10_r.SetXTitle("Softdrop Mass")
	x2_10_r.Add(xt2_10_r)

	xt2_15_r = Rdf_Xqq15_Retrain.Histo1D(("xt2_15_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .15", 40, 0, 200), "jM", "weight")
	xt2_15_r = xt2_15_r.Clone()
	xt2_15_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .15")
	xt2_15_r.SetXTitle("Softdrop Mass")
	x2_15_r.Add(xt2_15_r)

	xt2_20_r = Rdf_Xqq20_Retrain.Histo1D(("xt2_20_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .20", 40, 0, 200), "jM", "weight")
	xt2_20_r = xt2_20_r.Clone()
	xt2_20_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .20")
	xt2_20_r.SetXTitle("Softdrop Mass")
	x2_20_r.Add(xt2_20_r)

	xt2_25_r = Rdf_Xqq25_Retrain.Histo1D(("xt2_25_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .25", 40, 0, 200), "jM", "weight")
	xt2_25_r = xt2_25_r.Clone()
	xt2_25_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .25")
	xt2_25_r.SetXTitle("Softdrop Mass")
	x2_25_r.Add(xt2_25_r)

	xt2_30_r = Rdf_Xqq30_Retrain.Histo1D(("xt2_30_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .30", 40, 0, 200), "jM", "weight")
	xt2_30_r = xt2_30_r.Clone()
	xt2_30_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .30")
	xt2_30_r.SetXTitle("Softdrop Mass")
	x2_30_r.Add(xt2_30_r)

	xt2_35_r = Rdf_Xqq35_Retrain.Histo1D(("xt2_35_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .35", 40, 0, 200), "jM", "weight")
	xt2_35_r = xt2_35_r.Clone()
	xt2_35_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .35")
	xt2_35_r.SetXTitle("Softdrop Mass")
	x2_35_r.Add(xt2_35_r)

	xt2_40_r = Rdf_Xqq40_Retrain.Histo1D(("xt2_40_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .40", 40, 0, 200), "jM", "weight")
	xt2_40_r = xt2_40_r.Clone()
	xt2_40_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .40")
	xt2_40_r.SetXTitle("Softdrop Mass")
	x2_40_r.Add(xt2_40_r)

	xt2_45_r = Rdf_Xqq45_Retrain.Histo1D(("xt2_45_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .45", 40, 0, 200), "jM", "weight")
	xt2_45_r = xt2_45_r.Clone()
	xt2_45_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .45")
	xt2_45_r.SetXTitle("Softdrop Mass")
	x2_45_r.Add(xt2_45_r)

	xt2_50_r = Rdf_Xqq50_Retrain.Histo1D(("xt2_50_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .50", 40, 0, 200), "jM", "weight")
	xt2_50_r = xt2_50_r.Clone()
	xt2_50_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .50")
	xt2_50_r.SetXTitle("Softdrop Mass")
	x2_50_r.Add(xt2_50_r)

	xt2_55_r = Rdf_Xqq55_Retrain.Histo1D(("xt2_55_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .55", 40, 0, 200), "jM", "weight")
	xt2_55_r = xt2_55_r.Clone()
	xt2_55_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .55")
	xt2_55_r.SetXTitle("Softdrop Mass")
	x2_55_r.Add(xt2_55_r)

	xt2_60_r = Rdf_Xqq60_Retrain.Histo1D(("xt2_60_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .60", 40, 0, 200), "jM", "weight")
	xt2_60_r = xt2_60_r.Clone()
	xt2_60_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .60")
	xt2_60_r.SetXTitle("Softdrop Mass")
	x2_60_r.Add(xt2_60_r)

	xt2_65_r = Rdf_Xqq65_Retrain.Histo1D(("xt2_65_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .65", 40, 0, 200), "jM", "weight")
	xt2_65_r = xt2_65_r.Clone()
	xt2_65_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .65")
	xt2_65_r.SetXTitle("Softdrop Mass")
	x2_65_r.Add(xt2_65_r)

	xt2_70_r = Rdf_Xqq70_Retrain.Histo1D(("xt2_70_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .70", 40, 0, 200), "jM", "weight")
	xt2_70_r = xt2_70_r.Clone()
	xt2_70_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .70")
	xt2_70_r.SetXTitle("Softdrop Mass")
	x2_70_r.Add(xt2_70_r)

	xt2_75_r = Rdf_Xqq75_Retrain.Histo1D(("xt2_75_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .75", 40, 0, 200), "jM", "weight")
	xt2_75_r = xt2_75_r.Clone()
	xt2_75_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .75")
	xt2_75_r.SetXTitle("Softdrop Mass")
	x2_75_r.Add(xt2_75_r)

	xt2_80_r = Rdf_Xqq80_Retrain.Histo1D(("xt2_80_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .80", 40, 0, 200), "jM", "weight")
	xt2_80_r = xt2_80_r.Clone()
	xt2_80_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .80")
	xt2_80_r.SetXTitle("Softdrop Mass")
	x2_80_r.Add(xt2_80_r)

	xt2_85_r = Rdf_Xqq85_Retrain.Histo1D(("xt2_85_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .85", 40, 0, 200), "jM", "weight")
	xt2_85_r = xt2_85_r.Clone()
	xt2_85_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .85")
	xt2_85_r.SetXTitle("Softdrop Mass")
	x2_85_r.Add(xt2_85_r)

	xt2_90_r = Rdf_Xqq90_Retrain.Histo1D(("xt2_90_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .90", 40, 0, 200), "jM", "weight")
	xt2_90_r = xt2_90_r.Clone()
	xt2_90_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .90")
	xt2_90_r.SetXTitle("Softdrop Mass")
	x2_90_r.Add(xt2_90_r)
	
	xt2_91_r = Rdf_Xqq91_Retrain.Histo1D(("xt2_91_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .91", 40, 0, 200), "jM", "weight")
	xt2_91_r = xt2_91_r.Clone()
	xt2_91_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .91")
	xt2_91_r.SetXTitle("Softdrop Mass")
	x2_91_r.Add(xt2_91_r)
	
	xt2_92 = Rdf_Xqq92_Retrain.Histo1D(("xt2_92", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .92", 40, 0, 200), "jM", "weight")
	xt2_92 = xt2_92.Clone()
	xt2_92.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .92")
	xt2_92.SetXTitle("Softdrop Mass")
	x2_92_r.Add(xt2_92)
	
	xt2_93_r = Rdf_Xqq93_Retrain.Histo1D(("xt2_93_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .93", 40, 0, 200), "jM", "weight")
	xt2_93_r = xt2_93_r.Clone()
	xt2_93_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .93")
	xt2_93_r.SetXTitle("Softdrop Mass")
	x2_93_r.Add(xt2_93_r)
	
	xt2_94_r = Rdf_Xqq94_Retrain.Histo1D(("xt2_94_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .94", 40, 0, 200), "jM", "weight")
	xt2_94_r = xt2_94_r.Clone()
	xt2_94_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .94")
	xt2_94_r.SetXTitle("Softdrop Mass")
	x2_94_r.Add(xt2_94_r)
	
	xt2_95_r = Rdf_Xqq95_Retrain.Histo1D(("xt2_95_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .95", 40, 0, 200), "jM", "weight")
	xt2_95_r = xt2_95_r.Clone()
	xt2_95_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .95")
	xt2_95_r.SetXTitle("Softdrop Mass")
	x2_95_r.Add(xt2_95_r)
	
	xt2_96_r = Rdf_Xqq96_Retrain.Histo1D(("xt2_96_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .96", 40, 0, 200), "jM", "weight")
	xt2_96_r = xt2_96_r.Clone()
	xt2_96_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .96")
	xt2_96_r.SetXTitle("Softdrop Mass")
	x2_96_r.Add(xt2_96_r)
	
	xt2_97_r = Rdf_Xqq97_Retrain.Histo1D(("xt2_97_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .97", 40, 0, 200), "jM", "weight")
	xt2_97_r = xt2_97_r.Clone()
	xt2_97_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .97")
	xt2_97_r.SetXTitle("Softdrop Mass")
	x2_97_r.Add(xt2_97_r)
	
	xt2_98_r = Rdf_Xqq98_Retrain.Histo1D(("xt2_98_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .98", 40, 0, 200), "jM", "weight")
	xt2_98_r = xt2_98_r.Clone()
	xt2_98_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .98")
	xt2_98_r.SetXTitle("Softdrop Mass")
	x2_98_r.Add(xt2_98_r)
	
	xt2_99_r = Rdf_Xqq99_Retrain.Histo1D(("xt2_99_r", "Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .99", 40, 0, 200), "jM", "weight")
	xt2_99_r = xt2_99_r.Clone()
	xt2_99_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .99")
	xt2_99_r.SetXTitle("Softdrop Mass")
	x2_99_r.Add(xt2_99_r)
	
	xt6_1_r = Rdf_AllQQ1_Retrain.Histo1D(("xt6_1_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .1", 40, 0, 200), "jM", "weight")
	xt6_1_r = xt6_1_r.Clone()
	xt6_1_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .1")
	xt6_1_r.SetXTitle("Softdrop Mass")
	x6_1_r.Add(xt6_1_r)

	xt6_2_r = Rdf_AllQQ2_Retrain.Histo1D(("xt6_2_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .2", 40, 0, 200), "jM", "weight")
	xt6_2_r = xt6_2_r.Clone()
	xt6_2_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .2")
	xt6_2_r.SetXTitle("Softdrop Mass")
	x6_2_r.Add(xt6_2_r)

	xt6_3_r = Rdf_AllQQ3_Retrain.Histo1D(("xt6_3_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .3", 40, 0, 200), "jM", "weight")
	xt6_3_r = xt6_3_r.Clone()
	xt6_3_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .3")
	xt6_3_r.SetXTitle("Softdrop Mass")
	x6_3_r.Add(xt6_3_r)

	xt6_4_r = Rdf_AllQQ4_Retrain.Histo1D(("xt6_4_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .4", 40, 0, 200), "jM", "weight")
	xt6_4_r = xt6_4_r.Clone()
	xt6_4_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .4")
	xt6_4_r.SetXTitle("Softdrop Mass")
	x6_4_r.Add(xt6_4_r)

	xt6_5_r = Rdf_AllQQ5_Retrain.Histo1D(("xt6_5_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .5", 40, 0, 200), "jM", "weight")
	xt6_5_r = xt6_5_r.Clone()
	xt6_5_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .5")
	xt6_5_r.SetXTitle("Softdrop Mass")
	x6_5_r.Add(xt6_5_r)

	xt6_6_r = Rdf_AllQQ6_Retrain.Histo1D(("xt6_6_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .6", 40, 0, 200), "jM", "weight")
	xt6_6_r = xt6_6_r.Clone()
	xt6_6_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .6")
	xt6_6_r.SetXTitle("Softdrop Mass")
	x6_6_r.Add(xt6_6_r)

	xt6_7_r = Rdf_AllQQ7_Retrain.Histo1D(("xt6_7_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .7", 40, 0, 200), "jM", "weight")
	xt6_7_r = xt6_7_r.Clone()
	xt6_7_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .7")
	xt6_7_r.SetXTitle("Softdrop Mass")
	x6_7_r.Add(xt6_7_r)

	xt6_8_r = Rdf_AllQQ8_Retrain.Histo1D(("xt6_8_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .8", 40, 0, 200), "jM", "weight")
	xt6_8_r = xt6_8_r.Clone()
	xt6_8_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .8")
	xt6_8_r.SetXTitle("Softdrop Mass")
	x6_8_r.Add(xt6_8_r)

	xt6_9_r = Rdf_AllQQ9_Retrain.Histo1D(("xt6_9_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .9", 40, 0, 200), "jM", "weight")
	xt6_9_r = xt6_9_r.Clone()
	xt6_9_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .9")
	xt6_9_r.SetXTitle("Softdrop Mass")
	x6_9_r.Add(xt6_9_r)

	xt6_10_r = Rdf_AllQQ10_Retrain.Histo1D(("xt6_10_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .10", 40, 0, 200), "jM", "weight")
	xt6_10_r = xt6_10_r.Clone()
	xt6_10_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .10")
	xt6_10_r.SetXTitle("Softdrop Mass")
	x6_10_r.Add(xt6_10_r)

	xt6_11_r = Rdf_AllQQ11_Retrain.Histo1D(("xt6_11_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .11", 40, 0, 200), "jM", "weight")
	xt6_11_r = xt6_11_r.Clone()
	xt6_11_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .11")
	xt6_11_r.SetXTitle("Softdrop Mass")
	x6_11_r.Add(xt6_11_r)

	xt6_12_r = Rdf_AllQQ12_Retrain.Histo1D(("xt6_12_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .12", 40, 0, 200), "jM", "weight")
	xt6_12_r = xt6_12_r.Clone()
	xt6_12_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .12")
	xt6_12_r.SetXTitle("Softdrop Mass")
	x6_12_r.Add(xt6_12_r)

	xt6_13_r = Rdf_AllQQ13_Retrain.Histo1D(("xt6_13_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .13", 40, 0, 200), "jM", "weight")
	xt6_13_r = xt6_13_r.Clone()
	xt6_13_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .13")
	xt6_13_r.SetXTitle("Softdrop Mass")
	x6_13_r.Add(xt6_13_r)

	xt6_14_r = Rdf_AllQQ14_Retrain.Histo1D(("xt6_14_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .14", 40, 0, 200), "jM", "weight")
	xt6_14_r = xt6_14_r.Clone()
	xt6_14_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .14")
	xt6_14_r.SetXTitle("Softdrop Mass")
	x6_14_r.Add(xt6_14_r)

	xt6_15_r = Rdf_AllQQ15_Retrain.Histo1D(("xt6_15", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .15", 40, 0, 200), "jM", "weight")
	xt6_15_r = xt6_15_r.Clone()
	xt6_15_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .15")
	xt6_15_r.SetXTitle("Softdrop Mass")
	x6_15_r.Add(xt6_15_r)

	xt6_20_r = Rdf_AllQQ20_Retrain.Histo1D(("xt6_20_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .20", 40, 0, 200), "jM", "weight")
	xt6_20_r = xt6_20_r.Clone()
	xt6_20_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .20")
	xt6_20_r.SetXTitle("Softdrop Mass")
	x6_20_r.Add(xt6_20_r)

	xt6_25_r = Rdf_AllQQ25_Retrain.Histo1D(("xt6_25_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .25", 40, 0, 200), "jM", "weight")
	xt6_25_r = xt6_25_r.Clone()
	xt6_25_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .25")
	xt6_25_r.SetXTitle("Softdrop Mass")
	x6_25_r.Add(xt6_25_r)

	xt6_30_r = Rdf_AllQQ30_Retrain.Histo1D(("xt6_30_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .30", 40, 0, 200), "jM", "weight")
	xt6_30_r = xt6_30_r.Clone()
	xt6_30_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .30")
	xt6_30_r.SetXTitle("Softdrop Mass")
	x6_30_r.Add(xt6_30_r)

	xt6_35_r = Rdf_AllQQ35_Retrain.Histo1D(("xt6_35_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .35", 40, 0, 200), "jM", "weight")
	xt6_35_r = xt6_35_r.Clone()
	xt6_35_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .35")
	xt6_35_r.SetXTitle("Softdrop Mass")
	x6_35_r.Add(xt6_35_r)

	xt6_40_r = Rdf_AllQQ40_Retrain.Histo1D(("xt6_40_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .40", 40, 0, 200), "jM", "weight")
	xt6_40_r = xt6_40_r.Clone()
	xt6_40_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .40")
	xt6_40_r.SetXTitle("Softdrop Mass")
	x6_40_r.Add(xt6_40_r)

	xt6_45_r = Rdf_AllQQ45_Retrain.Histo1D(("xt6_45_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .45", 40, 0, 200), "jM", "weight")
	xt6_45_r = xt6_45_r.Clone()
	xt6_45_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .45")
	xt6_45_r.SetXTitle("Softdrop Mass")
	x6_45_r.Add(xt6_45_r)

	xt6_50_r = Rdf_AllQQ50_Retrain.Histo1D(("xt6_50_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .50", 40, 0, 200), "jM", "weight")
	xt6_50_r = xt6_50_r.Clone()
	xt6_50_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .50")
	xt6_50_r.SetXTitle("Softdrop Mass")
	x6_50_r.Add(xt6_50_r)

	xt6_55_r = Rdf_AllQQ55_Retrain.Histo1D(("xt6_55_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .55", 40, 0, 200), "jM", "weight")
	xt6_55_r = xt6_55_r.Clone()
	xt6_55_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .55")
	xt6_55_r.SetXTitle("Softdrop Mass")
	x6_55_r.Add(xt6_55_r)

	xt6_60_r = Rdf_AllQQ60_Retrain.Histo1D(("xt6_60_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .60", 40, 0, 200), "jM", "weight")
	xt6_60_r = xt6_60_r.Clone()
	xt6_60_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .60")
	xt6_60_r.SetXTitle("Softdrop Mass")
	x6_60_r.Add(xt6_60_r)

	xt6_65_r = Rdf_AllQQ65_Retrain.Histo1D(("xt6_65_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .65", 40, 0, 200), "jM", "weight")
	xt6_65_r = xt6_65_r.Clone()
	xt6_65_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .65")
	xt6_65_r.SetXTitle("Softdrop Mass")
	x6_65_r.Add(xt6_65_r)

	xt6_70_r = Rdf_AllQQ70_Retrain.Histo1D(("xt6_70_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .70", 40, 0, 200), "jM", "weight")
	xt6_70_r = xt6_70_r.Clone()
	xt6_70_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .70")
	xt6_70_r.SetXTitle("Softdrop Mass")
	x6_70_r.Add(xt6_70_r)

	xt6_75_r = Rdf_AllQQ75_Retrain.Histo1D(("xt6_75_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .75", 40, 0, 200), "jM", "weight")
	xt6_75_r = xt6_75_r.Clone()
	xt6_75_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .75")
	xt6_75_r.SetXTitle("Softdrop Mass")
	x6_75_r.Add(xt6_75_r)

	xt6_80_r = Rdf_AllQQ80_Retrain.Histo1D(("xt6_80_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .80", 40, 0, 200), "jM", "weight")
	xt6_80_r = xt6_80_r.Clone()
	xt6_80_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .80")
	xt6_80_r.SetXTitle("Softdrop Mass")
	x6_80_r.Add(xt6_80_r)

	xt6_85_r = Rdf_AllQQ85_Retrain.Histo1D(("xt6_85_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .85", 40, 0, 200), "jM", "weight")
	xt6_85_r = xt6_85_r.Clone()
	xt6_85_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .85")
	xt6_85_r.SetXTitle("Softdrop Mass")
	x6_85_r.Add(xt6_85_r)

	xt6_90_r = Rdf_AllQQ90_Retrain.Histo1D(("xt6_90_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .90", 40, 0, 200), "jM", "weight")
	xt6_90_r = xt6_90_r.Clone()
	xt6_90_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .90")
	xt6_90_r.SetXTitle("Softdrop Mass")
	x6_90_r.Add(xt6_90_r)
	
	xt6_91_r = Rdf_AllQQ91_Retrain.Histo1D(("xt6_91_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .91", 40, 0, 200), "jM", "weight")
	xt6_91_r = xt6_91_r.Clone()
	xt6_91_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .91")
	xt6_91_r.SetXTitle("Softdrop Mass")
	x6_91_r.Add(xt6_91_r)
	
	xt6_92_r = Rdf_AllQQ92_Retrain.Histo1D(("xt6_92_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .92", 40, 0, 200), "jM", "weight")
	xt6_92_r = xt6_92_r.Clone()
	xt6_92_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .92")
	xt6_92_r.SetXTitle("Softdrop Mass")
	x6_92_r.Add(xt6_92_r)
	
	xt6_93_r = Rdf_AllQQ93_Retrain.Histo1D(("xt6_93_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .93", 40, 0, 200), "jM", "weight")
	xt6_93_r = xt6_93_r.Clone()
	xt6_93_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .93")
	xt6_93_r.SetXTitle("Softdrop Mass")
	x6_93_r.Add(xt6_93_r)
	
	xt6_94_r = Rdf_AllQQ94_Retrain.Histo1D(("xt6_94_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .94", 40, 0, 200), "jM", "weight")
	xt6_94_r = xt6_94_r.Clone()
	xt6_94_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .94")
	xt6_94_r.SetXTitle("Softdrop Mass")
	x6_94_r.Add(xt6_94_r)
	
	xt6_95_r = Rdf_AllQQ95_Retrain.Histo1D(("xt6_95_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .95", 40, 0, 200), "jM", "weight")
	xt6_95_r = xt6_95_r.Clone()
	xt6_95_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .95")
	xt6_95_r.SetXTitle("Softdrop Mass")
	x6_95_r.Add(xt6_95_r)

	xt6_96_r = Rdf_AllQQ96_Retrain.Histo1D(("xt6_96_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .96", 40, 0, 200), "jM", "weight")
	xt6_96_r = xt6_96_r.Clone()
	xt6_96_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .96")
	xt6_96_r.SetXTitle("Softdrop Mass")
	x6_96_r.Add(xt6_96_r)
	
	xt6_97_r = Rdf_AllQQ97_Retrain.Histo1D(("xt6_97_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .97", 40, 0, 200), "jM", "weight")
	xt6_97_r = xt6_97_r.Clone()
	xt6_97_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .97")
	xt6_97_r.SetXTitle("Softdrop Mass")
	x6_97_r.Add(xt6_97_r)
	
	xt6_98_r = Rdf_AllQQ98_Retrain.Histo1D(("xt6_98_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .98", 40, 0, 200), "jM", "weight")
	xt6_98_r = xt6_98_r.Clone()
	xt6_98_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .98")
	xt6_98_r.SetXTitle("Softdrop Mass")
	x6_98_r.Add(xt6_98_r)
	
	xt6_99_r = Rdf_AllQQ99_Retrain.Histo1D(("xt6_99_r", "Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .99", 40, 0, 200), "jM", "weight")
	xt6_99_r = xt6_99_r.Clone()
	xt6_99_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .99")
	xt6_99_r.SetXTitle("Softdrop Mass")
	x6_99_r.Add(xt6_99_r)



	xt2_10_rlow = Rdf_Xqq10_RetrainLowPT.Histo1D(("xt2_10_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .10", 40, 0, 200), "jM", "weight")
	xt2_10_rlow = xt2_10_rlow.Clone()
	xt2_10_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .10")
	xt2_10_rlow.SetXTitle("Softdrop Mass")
	x2_10_rlow.Add(xt2_10_rlow)

	xt2_15_rlow = Rdf_Xqq15_RetrainLowPT.Histo1D(("xt2_15_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .15", 40, 0, 200), "jM", "weight")
	xt2_15_rlow = xt2_15_rlow.Clone()
	xt2_15_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .15")
	xt2_15_rlow.SetXTitle("Softdrop Mass")
	x2_15_rlow.Add(xt2_15_rlow)

	xt2_20_rlow = Rdf_Xqq20_RetrainLowPT.Histo1D(("xt2_20_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .20", 40, 0, 200), "jM", "weight")
	xt2_20_rlow = xt2_20_rlow.Clone()
	xt2_20_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .20")
	xt2_20_rlow.SetXTitle("Softdrop Mass")
	x2_20_rlow.Add(xt2_20_rlow)

	xt2_25_rlow = Rdf_Xqq25_RetrainLowPT.Histo1D(("xt2_25_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .25", 40, 0, 200), "jM", "weight")
	xt2_25_rlow = xt2_25_rlow.Clone()
	xt2_25_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .25")
	xt2_25_rlow.SetXTitle("Softdrop Mass")
	x2_25_rlow.Add(xt2_25_rlow)

	xt2_30_rlow = Rdf_Xqq30_RetrainLowPT.Histo1D(("xt2_30_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .30", 40, 0, 200), "jM", "weight")
	xt2_30_rlow = xt2_30_rlow.Clone()
	xt2_30_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .30")
	xt2_30_rlow.SetXTitle("Softdrop Mass")
	x2_30_rlow.Add(xt2_30_rlow)

	xt2_35_rlow = Rdf_Xqq35_RetrainLowPT.Histo1D(("xt2_35_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .35", 40, 0, 200), "jM", "weight")
	xt2_35_rlow = xt2_35_rlow.Clone()
	xt2_35_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .35")
	xt2_35_rlow.SetXTitle("Softdrop Mass")
	x2_35_rlow.Add(xt2_35_rlow)

	xt2_40_rlow = Rdf_Xqq40_RetrainLowPT.Histo1D(("xt2_40_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .40", 40, 0, 200), "jM", "weight")
	xt2_40_rlow = xt2_40_rlow.Clone()
	xt2_40_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .40")
	xt2_40_rlow.SetXTitle("Softdrop Mass")
	x2_40_rlow.Add(xt2_40_rlow)

	xt2_45_rlow = Rdf_Xqq45_RetrainLowPT.Histo1D(("xt2_45_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .45", 40, 0, 200), "jM", "weight")
	xt2_45_rlow = xt2_45_rlow.Clone()
	xt2_45_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .45")
	xt2_45_rlow.SetXTitle("Softdrop Mass")
	x2_45_rlow.Add(xt2_45_rlow)

	xt2_50_rlow = Rdf_Xqq50_RetrainLowPT.Histo1D(("xt2_50_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .50", 40, 0, 200), "jM", "weight")
	xt2_50_rlow = xt2_50_rlow.Clone()
	xt2_50_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .50")
	xt2_50_rlow.SetXTitle("Softdrop Mass")
	x2_50_rlow.Add(xt2_50_rlow)

	xt2_55_rlow = Rdf_Xqq55_RetrainLowPT.Histo1D(("xt2_55_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .55", 40, 0, 200), "jM", "weight")
	xt2_55_rlow = xt2_55_rlow.Clone()
	xt2_55_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .55")
	xt2_55_rlow.SetXTitle("Softdrop Mass")
	x2_55_rlow.Add(xt2_55_rlow)

	xt2_60_rlow = Rdf_Xqq60_RetrainLowPT.Histo1D(("xt2_60_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .60", 40, 0, 200), "jM", "weight")
	xt2_60_rlow = xt2_60_rlow.Clone()
	xt2_60_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .60")
	xt2_60_rlow.SetXTitle("Softdrop Mass")
	x2_60_rlow.Add(xt2_60_rlow)

	xt2_65_rlow = Rdf_Xqq65_RetrainLowPT.Histo1D(("xt2_65_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .65", 40, 0, 200), "jM", "weight")
	xt2_65_rlow = xt2_65_rlow.Clone()
	xt2_65_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .65")
	xt2_65_rlow.SetXTitle("Softdrop Mass")
	x2_65_rlow.Add(xt2_65_rlow)

	xt2_70_rlow = Rdf_Xqq70_RetrainLowPT.Histo1D(("xt2_70_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .70", 40, 0, 200), "jM", "weight")
	xt2_70_rlow = xt2_70_rlow.Clone()
	xt2_70_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .70")
	xt2_70_rlow.SetXTitle("Softdrop Mass")
	x2_70_rlow.Add(xt2_70_rlow)

	xt2_75_rlow = Rdf_Xqq75_RetrainLowPT.Histo1D(("xt2_75_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .75", 40, 0, 200), "jM", "weight")
	xt2_75_rlow = xt2_75_rlow.Clone()
	xt2_75_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .75")
	xt2_75_rlow.SetXTitle("Softdrop Mass")
	x2_75_rlow.Add(xt2_75_rlow)

	xt2_80_rlow = Rdf_Xqq80_RetrainLowPT.Histo1D(("xt2_80_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .80", 40, 0, 200), "jM", "weight")
	xt2_80_rlow = xt2_80_rlow.Clone()
	xt2_80_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .80")
	xt2_80_rlow.SetXTitle("Softdrop Mass")
	x2_80_rlow.Add(xt2_80_rlow)

	xt2_85_rlow = Rdf_Xqq85_RetrainLowPT.Histo1D(("xt2_85_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .85", 40, 0, 200), "jM", "weight")
	xt2_85_rlow = xt2_85_rlow.Clone()
	xt2_85_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .85")
	xt2_85_rlow.SetXTitle("Softdrop Mass")
	x2_85_rlow.Add(xt2_85_rlow)

	xt2_90_rlow = Rdf_Xqq90_RetrainLowPT.Histo1D(("xt2_90_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .90", 40, 0, 200), "jM", "weight")
	xt2_90_rlow = xt2_90_rlow.Clone()
	xt2_90_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .90")
	xt2_90_rlow.SetXTitle("Softdrop Mass")
	x2_90_rlow.Add(xt2_90_rlow)
	
	xt2_91_rlow = Rdf_Xqq91_RetrainLowPT.Histo1D(("xt2_91_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .91", 40, 0, 200), "jM", "weight")
	xt2_91_rlow = xt2_91_rlow.Clone()
	xt2_91_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .91")
	xt2_91_rlow.SetXTitle("Softdrop Mass")
	x2_91_rlow.Add(xt2_91_rlow)
	
	xt2_92 = Rdf_Xqq92_RetrainLowPT.Histo1D(("xt2_92", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .92", 40, 0, 200), "jM", "weight")
	xt2_92 = xt2_92.Clone()
	xt2_92.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .92")
	xt2_92.SetXTitle("Softdrop Mass")
	x2_92_rlow.Add(xt2_92)
	
	xt2_93_rlow = Rdf_Xqq93_RetrainLowPT.Histo1D(("xt2_93_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .93", 40, 0, 200), "jM", "weight")
	xt2_93_rlow = xt2_93_rlow.Clone()
	xt2_93_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .93")
	xt2_93_rlow.SetXTitle("Softdrop Mass")
	x2_93_rlow.Add(xt2_93_rlow)
	
	xt2_94_rlow = Rdf_Xqq94_RetrainLowPT.Histo1D(("xt2_94_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .94", 40, 0, 200), "jM", "weight")
	xt2_94_rlow = xt2_94_rlow.Clone()
	xt2_94_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .94")
	xt2_94_rlow.SetXTitle("Softdrop Mass")
	x2_94_rlow.Add(xt2_94_rlow)
	
	xt2_95_rlow = Rdf_Xqq95_RetrainLowPT.Histo1D(("xt2_95_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .95", 40, 0, 200), "jM", "weight")
	xt2_95_rlow = xt2_95_rlow.Clone()
	xt2_95_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .95")
	xt2_95_rlow.SetXTitle("Softdrop Mass")
	x2_95_rlow.Add(xt2_95_rlow)
	
	xt2_96_rlow = Rdf_Xqq96_RetrainLowPT.Histo1D(("xt2_96_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .96", 40, 0, 200), "jM", "weight")
	xt2_96_rlow = xt2_96_rlow.Clone()
	xt2_96_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .96")
	xt2_96_rlow.SetXTitle("Softdrop Mass")
	x2_96_rlow.Add(xt2_96_rlow)
	
	xt2_97_rlow = Rdf_Xqq97_RetrainLowPT.Histo1D(("xt2_97_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .97", 40, 0, 200), "jM", "weight")
	xt2_97_rlow = xt2_97_rlow.Clone()
	xt2_97_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .97")
	xt2_97_rlow.SetXTitle("Softdrop Mass")
	x2_97_rlow.Add(xt2_97_rlow)
	
	xt2_98_rlow = Rdf_Xqq98_RetrainLowPT.Histo1D(("xt2_98_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .98", 40, 0, 200), "jM", "weight")
	xt2_98_rlow = xt2_98_rlow.Clone()
	xt2_98_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .98")
	xt2_98_rlow.SetXTitle("Softdrop Mass")
	x2_98_rlow.Add(xt2_98_rlow)
	
	xt2_99_rlow = Rdf_Xqq99_RetrainLowPT.Histo1D(("xt2_99_rlow", "Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .99", 40, 0, 200), "jM", "weight")
	xt2_99_rlow = xt2_99_rlow.Clone()
	xt2_99_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .99")
	xt2_99_rlow.SetXTitle("Softdrop Mass")
	x2_99_rlow.Add(xt2_99_rlow)
	
	xt6_10_rlow = Rdf_AllQQ10_RetrainLowPT.Histo1D(("xt6_10_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .10", 40, 0, 200), "jM", "weight")
	xt6_10_rlow = xt6_10_rlow.Clone()
	xt6_10_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .10")
	xt6_10_rlow.SetXTitle("Softdrop Mass")
	x6_10_rlow.Add(xt6_10_rlow)

	xt6_15 = Rdf_AllQQ15_RetrainLowPT.Histo1D(("xt6_15", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .15", 40, 0, 200), "jM", "weight")
	xt6_15 = xt6_15.Clone()
	xt6_15.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .15")
	xt6_15.SetXTitle("Softdrop Mass")
	x6_15_rlow.Add(xt6_15)

	xt6_20_rlow = Rdf_AllQQ20_RetrainLowPT.Histo1D(("xt6_20_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .20", 40, 0, 200), "jM", "weight")
	xt6_20_rlow = xt6_20_rlow.Clone()
	xt6_20_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .20")
	xt6_20_rlow.SetXTitle("Softdrop Mass")
	x6_20_rlow.Add(xt6_20_rlow)

	xt6_25_rlow = Rdf_AllQQ25_RetrainLowPT.Histo1D(("xt6_25_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .25", 40, 0, 200), "jM", "weight")
	xt6_25_rlow = xt6_25_rlow.Clone()
	xt6_25_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .25")
	xt6_25_rlow.SetXTitle("Softdrop Mass")
	x6_25_rlow.Add(xt6_25_rlow)

	xt6_30_rlow = Rdf_AllQQ30_RetrainLowPT.Histo1D(("xt6_30_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .30", 40, 0, 200), "jM", "weight")
	xt6_30_rlow = xt6_30_rlow.Clone()
	xt6_30_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .30")
	xt6_30_rlow.SetXTitle("Softdrop Mass")
	x6_30_rlow.Add(xt6_30_rlow)

	xt6_35_rlow = Rdf_AllQQ35_RetrainLowPT.Histo1D(("xt6_35_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .35", 40, 0, 200), "jM", "weight")
	xt6_35_rlow = xt6_35_rlow.Clone()
	xt6_35_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .35")
	xt6_35_rlow.SetXTitle("Softdrop Mass")
	x6_35_rlow.Add(xt6_35_rlow)

	xt6_40_rlow = Rdf_AllQQ40_RetrainLowPT.Histo1D(("xt6_40_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .40", 40, 0, 200), "jM", "weight")
	xt6_40_rlow = xt6_40_rlow.Clone()
	xt6_40_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .40")
	xt6_40_rlow.SetXTitle("Softdrop Mass")
	x6_40_rlow.Add(xt6_40_rlow)

	xt6_45_rlow = Rdf_AllQQ45_RetrainLowPT.Histo1D(("xt6_45_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .45", 40, 0, 200), "jM", "weight")
	xt6_45_rlow = xt6_45_rlow.Clone()
	xt6_45_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .45")
	xt6_45_rlow.SetXTitle("Softdrop Mass")
	x6_45_rlow.Add(xt6_45_rlow)

	xt6_50_rlow = Rdf_AllQQ50_RetrainLowPT.Histo1D(("xt6_50_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .50", 40, 0, 200), "jM", "weight")
	xt6_50_rlow = xt6_50_rlow.Clone()
	xt6_50_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .50")
	xt6_50_rlow.SetXTitle("Softdrop Mass")
	x6_50_rlow.Add(xt6_50_rlow)

	xt6_55_rlow = Rdf_AllQQ55_RetrainLowPT.Histo1D(("xt6_55_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .55", 40, 0, 200), "jM", "weight")
	xt6_55_rlow = xt6_55_rlow.Clone()
	xt6_55_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .55")
	xt6_55_rlow.SetXTitle("Softdrop Mass")
	x6_55_rlow.Add(xt6_55_rlow)

	xt6_60_rlow = Rdf_AllQQ60_RetrainLowPT.Histo1D(("xt6_60_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .60", 40, 0, 200), "jM", "weight")
	xt6_60_rlow = xt6_60_rlow.Clone()
	xt6_60_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .60")
	xt6_60_rlow.SetXTitle("Softdrop Mass")
	x6_60_rlow.Add(xt6_60_rlow)

	xt6_65_rlow = Rdf_AllQQ65_RetrainLowPT.Histo1D(("xt6_65_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .65", 40, 0, 200), "jM", "weight")
	xt6_65_rlow = xt6_65_rlow.Clone()
	xt6_65_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .65")
	xt6_65_rlow.SetXTitle("Softdrop Mass")
	x6_65_rlow.Add(xt6_65_rlow)

	xt6_70_rlow = Rdf_AllQQ70_RetrainLowPT.Histo1D(("xt6_70_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .70", 40, 0, 200), "jM", "weight")
	xt6_70_rlow = xt6_70_rlow.Clone()
	xt6_70_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .70")
	xt6_70_rlow.SetXTitle("Softdrop Mass")
	x6_70_rlow.Add(xt6_70_rlow)

	xt6_75_rlow = Rdf_AllQQ75_RetrainLowPT.Histo1D(("xt6_75_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .75", 40, 0, 200), "jM", "weight")
	xt6_75_rlow = xt6_75_rlow.Clone()
	xt6_75_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .75")
	xt6_75_rlow.SetXTitle("Softdrop Mass")
	x6_75_rlow.Add(xt6_75_rlow)

	xt6_80_rlow = Rdf_AllQQ80_RetrainLowPT.Histo1D(("xt6_80_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .80", 40, 0, 200), "jM", "weight")
	xt6_80_rlow = xt6_80_rlow.Clone()
	xt6_80_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .80")
	xt6_80_rlow.SetXTitle("Softdrop Mass")
	x6_80_rlow.Add(xt6_80_rlow)

	xt6_85_rlow = Rdf_AllQQ85_RetrainLowPT.Histo1D(("xt6_85_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .85", 40, 0, 200), "jM", "weight")
	xt6_85_rlow = xt6_85_rlow.Clone()
	xt6_85_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .85")
	xt6_85_rlow.SetXTitle("Softdrop Mass")
	x6_85_rlow.Add(xt6_85_rlow)

	xt6_90_rlow = Rdf_AllQQ90_RetrainLowPT.Histo1D(("xt6_90_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .90", 40, 0, 200), "jM", "weight")
	xt6_90_rlow = xt6_90_rlow.Clone()
	xt6_90_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .90")
	xt6_90_rlow.SetXTitle("Softdrop Mass")
	x6_90_rlow.Add(xt6_90_rlow)
	
	xt6_91_rlow = Rdf_AllQQ91_RetrainLowPT.Histo1D(("xt6_91_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .91", 40, 0, 200), "jM", "weight")
	xt6_91_rlow = xt6_91_rlow.Clone()
	xt6_91_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .91")
	xt6_91_rlow.SetXTitle("Softdrop Mass")
	x6_91_rlow.Add(xt6_91_rlow)
	
	xt6_92_rlow = Rdf_AllQQ92_RetrainLowPT.Histo1D(("xt6_92_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .92", 40, 0, 200), "jM", "weight")
	xt6_92_rlow = xt6_92_rlow.Clone()
	xt6_92_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .92")
	xt6_92_rlow.SetXTitle("Softdrop Mass")
	x6_92_rlow.Add(xt6_92_rlow)
	
	xt6_93_rlow = Rdf_AllQQ93_RetrainLowPT.Histo1D(("xt6_93_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .93", 40, 0, 200), "jM", "weight")
	xt6_93_rlow = xt6_93_rlow.Clone()
	xt6_93_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .93")
	xt6_93_rlow.SetXTitle("Softdrop Mass")
	x6_93_rlow.Add(xt6_93_rlow)
	
	xt6_94_rlow = Rdf_AllQQ94_RetrainLowPT.Histo1D(("xt6_94_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .94", 40, 0, 200), "jM", "weight")
	xt6_94_rlow = xt6_94_rlow.Clone()
	xt6_94_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .94")
	xt6_94_rlow.SetXTitle("Softdrop Mass")
	x6_94_rlow.Add(xt6_94_rlow)
	
	xt6_95_rlow = Rdf_AllQQ95_RetrainLowPT.Histo1D(("xt6_95_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .95", 40, 0, 200), "jM", "weight")
	xt6_95_rlow = xt6_95_rlow.Clone()
	xt6_95_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .95")
	xt6_95_rlow.SetXTitle("Softdrop Mass")
	x6_95_rlow.Add(xt6_95_rlow)

	xt6_96_rlow = Rdf_AllQQ96_RetrainLowPT.Histo1D(("xt6_96_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .96", 40, 0, 200), "jM", "weight")
	xt6_96_rlow = xt6_96_rlow.Clone()
	xt6_96_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .96")
	xt6_96_rlow.SetXTitle("Softdrop Mass")
	x6_96_rlow.Add(xt6_96_rlow)
	
	xt6_97_rlow = Rdf_AllQQ97_RetrainLowPT.Histo1D(("xt6_97_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .97", 40, 0, 200), "jM", "weight")
	xt6_97_rlow = xt6_97_rlow.Clone()
	xt6_97_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .97")
	xt6_97_rlow.SetXTitle("Softdrop Mass")
	x6_97_rlow.Add(xt6_97_rlow)
	
	xt6_98_rlow = Rdf_AllQQ98_RetrainLowPT.Histo1D(("xt6_98_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .98", 40, 0, 200), "jM", "weight")
	xt6_98_rlow = xt6_98_rlow.Clone()
	xt6_98_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .98")
	xt6_98_rlow.SetXTitle("Softdrop Mass")
	x6_98_rlow.Add(xt6_98_rlow)
	
	xt6_99_rlow = Rdf_AllQQ99_RetrainLowPT.Histo1D(("xt6_99_rlow", "Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .99", 40, 0, 200), "jM", "weight")
	xt6_99_rlow = xt6_99_rlow.Clone()
	xt6_99_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .99")
	xt6_99_rlow.SetXTitle("Softdrop Mass")
	x6_99_rlow.Add(xt6_99_rlow)











#	Rdf_Pass = Rdf_Final.Filter("n2ddt<0", "N2DDT Passing AllQQ >= 0.95 Cut")
#	pass_events += float(Rdf_Pass.Count().GetValue())
#	pass_pass += float(Rdf_Pass.Count().GetValue())
#	pass_pass_weight += float(Rdf_Pass.Count().GetValue())*float(sample[1])


#	Rdf_Fail = Rdf_Final.Filter("n2ddt>0", "N2DDT Failing AllQQ < 0.95 Cut")
#	fail_events += float(Rdf_Fail.Count().GetValue())
#	fail_pass += float(Rdf_Fail.Count().GetValue())
#	fail_pass_weight += float(Rdf_Fail.Count().GetValue())*float(sample[1])
	
	Rdf_Pass = Rdf_Final.Filter("AllQQ >= 0.95", "AllQQ >= 0.95")
	pass_events += float(Rdf_Pass.Count().GetValue())
	pass_pass += float(Rdf_Pass.Count().GetValue())
	pass_pass_weight += float(Rdf_Pass.Count().GetValue())*float(sample[1])


	Rdf_Fail = Rdf_Final.Filter("AllQQ < 0.95", "AllQQ < 0.95")
	fail_events += float(Rdf_Fail.Count().GetValue())
	fail_pass += float(Rdf_Fail.Count().GetValue())
	fail_pass_weight += float(Rdf_Fail.Count().GetValue())*float(sample[1])

	Rdf_Pass_r = Rdf_Final.Filter("AllQQ_Retrain >= 0.15", "Retrain AllQQ >= 0.15")
	pass_events_r += float(Rdf_Pass_r.Count().GetValue())
	pass_pass_r += float(Rdf_Pass_r.Count().GetValue())
	pass_pass_weight_r += float(Rdf_Pass_r.Count().GetValue())*float(sample[1])


	Rdf_Fail_r = Rdf_Final.Filter("AllQQ_Retrain < 0.15", "Retrain AllQQ < 0.15")
	fail_events_r += float(Rdf_Fail_r.Count().GetValue())
	fail_pass_r += float(Rdf_Fail_r.Count().GetValue())
	fail_pass_weight_r += float(Rdf_Fail_r.Count().GetValue())*float(sample[1])


	t1 = Rdf_Final.Histo1D(("t1",  ';N^{2}_{1}', 50, 0, 0.5), "N2", "weight")
	t1 = t1.Clone()
	t1.SetTitle("N2")
	t1.SetXTitle("N2")
	h1.Add(t1)

	t2 = Rdf_Final.Histo1D(("t2", "Softdrop Mass", 40, 0, 200), "jM", "weight")
	t2 = t2.Clone()
	t2.SetTitle("Softdrop Mass")
	t2.SetXTitle("Softdrop Mass")
	h2.Add(t2)

        t2_1 = Rdf_Final.Histo1D(("t2_1", "Thin Softdrop Mass", 200, 0, 200), "jM", "weight")
        t2_1 = t2_1.Clone()
        t2_1.SetTitle("Thin Softdrop Mass")
        t2_1.SetXTitle("Softdrop Mass")
        h2_1.Add(t2_1)

        t2_2 = Rdf_Final.Histo1D(("t2_2", "Thin (Uncorrected) Softdrop Mass", 200, 0, 200), "jM_uncorr", "weight")
        t2_2 = t2_2.Clone()
        t2_2.SetTitle("Thin (Uncorrected) Softdrop Mass")
        t2_2.SetXTitle("Softdrop Mass")
        h2_2.Add(t2_2)

	t4 = Rdf_Final.Histo1D(("t4", "Photon pT", 100, 0, 1000), "pPt", "weight")
	t4 = t4.Clone()
	t4.SetTitle("Photon pT")
	t4.SetXTitle("pT")
	h4.Add(t4)
		
	t5 = Rdf_Final.Histo1D(("t5", "Jet pT", 100, 0, 1000), "jPt", "weight")
	t5 = t5.Clone()
	t5.SetTitle("Jet pT")
	t5.SetXTitle("pT")
	h5.Add(t5)

        t5_1 = Rdf_Final.Histo1D(("t5_1", "Thin Jet pT", 400, 0, 2000), "jPt", "weight")
        t5_1 = t5_1.Clone()
        t5_1.SetTitle("Thin Jet pT")
        t5_1.SetXTitle("pT")
        h5_1.Add(t5_1)

	t6 = Rdf_Final.Histo1D(("t6", "Jet Eta", 70, -3, 3), "jEta", "weight")
	t6 = t6.Clone()
	t6.SetTitle("Jet Eta")
	t6.SetXTitle("Eta")
	h6.Add(t6)


	t7 = Rdf_Final.Histo1D(("t7", "Rho", 28, -8, -1), "Rho", "weight")
	t7 = t7.Clone()
	t7.SetTitle("Rho")
	t7.SetXTitle("Rho")
	h7.Add(t7)

	t8 = Rdf_Final.Histo1D(("t8", "Photon Eta", 60, -3, -3), "pEta", "weight")
	t8 = t8.Clone()
	t8.SetTitle("Photon Eta")
	t8.SetXTitle("Eta")
	h8.Add(t8)
		
#	t9 = Rdf_Final.Histo1D(("t9", "N2DDT", 100, -.5, .5), "n2ddt", "weight")
#	t9 = t9.Clone()
#	t9.SetTitle("N2DDT")
#	t9.SetXTitle("N2DDT")
#	h9.Add(t9)
	
	q1 = Rdf_Pass.Histo1D(("q1", "Passing AllQQ >= 0.95 Softdrop Mass", 40, 0, 200), "jM", "weight")
	q1 = q1.Clone()
	q1.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass")
	q1.SetXTitle("Softdrop Mass")
	p1.Add(q1)
	
        q1_1 = Rdf_Pass.Histo1D(("q1_1", "Thin Passing AllQQ >= 0.95 Softdrop Mass", 200, 0, 200), "jM", "weight")
        q1_1 = q1_1.Clone()
        q1_1.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass")
        q1_1.SetXTitle("Softdrop Mass")
        p1_1.Add(q1_1)

        q1_2 = Rdf_Pass.Histo1D(("q1_2", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass", 200, 0, 200), "jM_uncorr", "weight")
        q1_2 = q1_2.Clone()
        q1_2.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass")
        q1_2.SetXTitle("Softdrop Mass")
        p1_2.Add(q1_2)
	
	q2 = Rdf_Pass.Histo1D(("q2", "Passing AllQQ >= 0.95 Photon pT", 100, 0, 1000), "pPt", "weight")
	q2 = q2.Clone()
	q2.SetTitle("Passing AllQQ >= 0.95 Photon pT")
	q2.SetXTitle("Photon pT")
	p2.Add(q2)
		
	q3 = Rdf_Pass.Histo1D(("q3", "Passing AllQQ >= 0.95 Jet pT", 100, 0, 1000), "jPt", "weight")
	q3 = q3.Clone()
	q3.SetTitle("Passing AllQQ >= 0.95 Jet pT")
	q3.SetXTitle("Jet pT")
	p3.Add(q3)
	
	q3_1 = Rdf_Pass.Histo1D(("q3_1", "Thin Passing AllQQ >= 0.95 Jet pT", 400, 0, 2000), "jPt", "weight")
	q3_1 = q3_1.Clone()
	q3_1.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT")
	q3_1.SetXTitle("Jet pT")
	p3_1.Add(q3_1)
		
	q4 = Rdf_Pass.Histo1D(("q4", "Passing AllQQ >= 0.95 Rho", 28, -8, -1), "Rho", "weight")
	q4 = q4.Clone()
	q4.SetTitle("Passing AllQQ >= 0.95 Rho")
	q4.SetXTitle("Rho")
	p4.Add(q4)
		
	q5 = Rdf_Pass.Histo1D(("q5", "Passing AllQQ >= 0.95 Photon Eta", 70, -3, 3), "pEta", "weight")
	q5 = q5.Clone()
	q5.SetTitle("Passing AllQQ >= 0.95 Photon Eta")
	q5.SetXTitle("Photon Eta")
	p5.Add(q5)
		
	q6 = Rdf_Pass.Histo1D(("q6", "Passing AllQQ >= 0.95 Jet Eta", 70, -3, 3), "jEta", "weight")
	q6 = q6.Clone()
	q6.SetTitle("Passing AllQQ >= 0.95 Jet Eta")
	q6.SetXTitle("Jet Eta")
	p6.Add(q6)
		
	u1 = Rdf_Fail.Histo1D(("u1", "Failing AllQQ < 0.95 Softdrop Mass", 40, 0, 200), "jM", "weight")
	u1 = u1.Clone()
	u1.SetTitle("Failing AllQQ < 0.95 Softdrop Mass")
	u1.SetXTitle("Softdrop Mass")
	f1.Add(u1)

        u1_1 = Rdf_Fail.Histo1D(("u1_1", "Failing AllQQ < 0.95 Softdrop Mass", 200, 0, 200), "jM", "weight")
        u1_1 = u1_1.Clone()
        u1_1.SetTitle("Failing AllQQ < 0.95 Softdrop Mass")
        u1_1.SetXTitle("Softdrop Mass")
        f1_1.Add(u1_1)
	
        u1_2 = Rdf_Fail.Histo1D(("u1_2", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass", 200, 0, 200), "jM_uncorr", "weight")
        u1_2 = u1_2.Clone()
        u1_2.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass")
        u1_2.SetXTitle("Softdrop Mass")
        f1_2.Add(u1_2)
	
	u2 = Rdf_Fail.Histo1D(("u2", "Failing AllQQ < 0.95 Photon pT", 100, 0, 1000), "pPt", "weight")
	u2 = u2.Clone()
	u2.SetTitle("Failing AllQQ < 0.95 Photon pT")
	u2.SetXTitle("Photon pT")
	f2.Add(u2)
		
	u3 = Rdf_Fail.Histo1D(("u3", "Failing AllQQ < 0.95 Jet pT", 100, 0, 1000), "jPt", "weight")
	u3 = u3.Clone()
	u3.SetTitle("Failing AllQQ < 0.95 Jet pT")
	u3.SetXTitle("Jet pT")
	f3.Add(u3)
	
	u3_1 = Rdf_Fail.Histo1D(("u3_1", "Thin Failing AllQQ < 0.95 Jet pT", 400, 0, 2000), "jPt", "weight")
	u3_1 = u3_1.Clone()
	u3_1.SetTitle("Thin Failing AllQQ < 0.95 Jet pT")
	u3_1.SetXTitle("Jet pT")
	f3_1.Add(u3_1)
		
	u4 = Rdf_Fail.Histo1D(("u4", "Failing AllQQ < 0.95 Rho", 28, -8, -1), "Rho", "weight")
	u4 = u4.Clone()
	u4.SetTitle("Failing AllQQ < 0.95 Rho")
	u4.SetXTitle("Rho")
	f4.Add(u4)
		
	u5 = Rdf_Fail.Histo1D(("u5", "Failing AllQQ < 0.95 Photon Eta", 70, -3, 3), "pEta", "weight")
	u5 = u5.Clone()
#		u5.Scale(1/9.0)
	u5.SetTitle("Failing AllQQ < 0.95 Photon Eta")
	u5.SetXTitle("Photon Eta")
	f5.Add(u5)
		
	u6 = Rdf_Fail.Histo1D(("u6", "Failing AllQQ < 0.95 Jet Eta", 70, -3, 3), "jEta", "weight")
	u6 = u6.Clone()
#		u6.Scale(1/9.0)
	u6.SetTitle("Failing AllQQ < 0.95 Jet Eta")
	u6.SetXTitle("Jet Eta")
	f6.Add(u6)
	



	# Retrain
	q1_r = Rdf_Pass_r.Histo1D(("q1_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass", 40, 0, 200), "jM", "weight")
	q1_r = q1_r.Clone()
	q1_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass")
	q1_r.SetXTitle("Softdrop Mass")
	p1_r.Add(q1_r)
	
        q1_1_r = Rdf_Pass_r.Histo1D(("q1_1_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass", 200, 0, 200), "jM", "weight")
        q1_1_r = q1_1_r.Clone()
        q1_1_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass")
        q1_1_r.SetXTitle("Softdrop Mass")
        p1_1_r.Add(q1_1_r)

        q1_2_r = Rdf_Pass_r.Histo1D(("q1_2_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass", 200, 0, 200), "jM_uncorr", "weight")
        q1_2_r = q1_2_r.Clone()
        q1_2_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass")
        q1_2_r.SetXTitle("Softdrop Mass")
        p1_2_r.Add(q1_2_r)
	
	q2_r = Rdf_Pass_r.Histo1D(("q2_r", "Passing Retrain AllQQ >= 0.15 Photon pT", 100, 0, 1000), "pPt", "weight")
	q2_r = q2_r.Clone()
	q2_r.SetTitle("Passing Retrain AllQQ >= 0.15 Photon pT")
	q2_r.SetXTitle("Photon pT")
	p2_r.Add(q2_r)
		
	q3_r = Rdf_Pass_r.Histo1D(("q3_r", "Passing Retrain AllQQ >= 0.15 Jet pT", 100, 0, 1000), "jPt", "weight")
	q3_r = q3_r.Clone()
	q3_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
	q3_r.SetXTitle("Jet pT")
	p3_r.Add(q3_r)
	
	q3_1_r = Rdf_Pass_r.Histo1D(("q3_1_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT", 400, 0, 2000), "jPt", "weight")
	q3_1_r = q3_1_r.Clone()
	q3_1_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT")
	q3_1_r.SetXTitle("Jet pT")
	p3_1_r.Add(q3_1_r)
		
	q4_r = Rdf_Pass_r.Histo1D(("q4_r", "Passing Retrain AllQQ >= 0.15 Rho", 28, -8, -1), "Rho", "weight")
	q4_r = q4_r.Clone()
	q4_r.SetTitle("Passing Retrain AllQQ >= 0.15 Rho")
	q4_r.SetXTitle("Rho")
	p4_r.Add(q4_r)
		
	q5_r = Rdf_Pass_r.Histo1D(("q5_r", "Passing Retrain AllQQ >= 0.15 Photon Eta", 70, -3, 3), "pEta", "weight")
	q5_r = q5_r.Clone()
	q5_r.SetTitle("Passing Retrain AllQQ >= 0.15 Photon Eta")
	q5_r.SetXTitle("Photon Eta")
	p5_r.Add(q5_r)
		
	q6_r = Rdf_Pass_r.Histo1D(("q6_r", "Passing Retrain AllQQ >= 0.15 Jet Eta", 70, -3, 3), "jEta", "weight")
	q6_r = q6_r.Clone()
	q6_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet Eta")
	q6_r.SetXTitle("Jet Eta")
	p6_r.Add(q6_r)
		
	u1_r = Rdf_Fail_r.Histo1D(("u1_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass", 40, 0, 200), "jM", "weight")
	u1_r = u1_r.Clone()
	u1_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass")
	u1_r.SetXTitle("Softdrop Mass")
	f1_r.Add(u1_r)

        u1_1_r = Rdf_Fail_r.Histo1D(("u1_1_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass", 200, 0, 200), "jM", "weight")
        u1_1_r = u1_1_r.Clone()
        u1_1_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass")
        u1_1_r.SetXTitle("Softdrop Mass")
        f1_1_r.Add(u1_1_r)
	
        u1_2_r = Rdf_Fail_r.Histo1D(("u1_2_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass", 200, 0, 200), "jM_uncorr", "weight")
        u1_2_r = u1_2_r.Clone()
        u1_2_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass")
        u1_2_r.SetXTitle("Softdrop Mass")
        f1_2_r.Add(u1_2_r)
	
	u2_r = Rdf_Fail_r.Histo1D(("u2_r", "Failing Retrain AllQQ < 0.15 Photon pT", 100, 0, 1000), "pPt", "weight")
	u2_r = u2_r.Clone()
	u2_r.SetTitle("Failing Retrain AllQQ < 0.15 Photon pT")
	u2_r.SetXTitle("Photon pT")
	f2_r.Add(u2_r)
		
	u3_r = Rdf_Fail_r.Histo1D(("u3_r", "Failing Retrain AllQQ < 0.15 Jet pT", 100, 0, 1000), "jPt", "weight")
	u3_r = u3_r.Clone()
	u3_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT")
	u3_r.SetXTitle("Jet pT")
	f3_r.Add(u3_r)
	
	u3_1_r = Rdf_Fail_r.Histo1D(("u3_1_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT", 400, 0, 2000), "jPt", "weight")
	u3_1_r = u3_1_r.Clone()
	u3_1_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT")
	u3_1_r.SetXTitle("Jet pT")
	f3_1_r.Add(u3_1_r)
		
	u4_r = Rdf_Fail_r.Histo1D(("u4_r", "Failing Retrain AllQQ < 0.15 Rho", 28, -8, -1), "Rho", "weight")
	u4_r = u4_r.Clone()
	u4_r.SetTitle("Failing Retrain AllQQ < 0.15 Rho")
	u4_r.SetXTitle("Rho")
	f4_r.Add(u4_r)
		
	u5_r = Rdf_Fail_r.Histo1D(("u5_r", "Failing Retrain AllQQ < 0.15 Photon Eta", 70, -3, 3), "pEta", "weight")
	u5_r = u5_r.Clone()
#		u5.Scale_r(1/9.0)
	u5_r.SetTitle("Failing Retrain AllQQ < 0.15 Photon Eta")
	u5_r.SetXTitle("Photon Eta")
	f5_r.Add(u5_r)
		
	u6_r = Rdf_Fail_r.Histo1D(("u6_r", "Failing Retrain AllQQ < 0.15 Jet Eta", 70, -3, 3), "jEta", "weight")
	u6_r = u6_r.Clone()
#		u6.Scale_r(1/9.0)
	u6_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet Eta")
	u6_r.SetXTitle("Jet Eta")
	f6_r.Add(u6_r)



	
#	j11 =  Rdf_Final.Histo2D(("n2_n2ddt", "N2 vs. N2DDT", 50, 0, 0.5, 100, -.5, .5), "N2", "n2ddt", "weight")
#	j11 = j11.Clone()
#	h11.Add(j11)

		
	j14 = Rdf_Final.Histo2D(("n2_soft", "N2 vs. Softdrop Mass", 100, 0, 1, 40, 0, 200), "N2", "jM", "weight")
	j14 = j14.Clone()
	h14.Add(j14)
	
	j14_1 = Rdf_Final.Histo2D(("soft_n2", "Softdrop Mass vs. N2", 40, 0, 200, 100, 0, 1), "jM", "N2", "weight")
	j14_1 = j14_1.Clone()
	h14_1.Add(j14_1)

#	j15 = Rdf_Final.Histo2D(("n2ddt_soft", "N2DDT vs. Softdrop Mass", 100, -.5, .5, 40, 0, 200), "n2ddt", "jM", "weight")
#	j15 = j15.Clone()
#	h15.Add(j15)
		
#	j15_1 = Rdf_Final.Histo2D(("soft_n2ddt", "Softdrop Mass vs. N2DDT", 40, 0, 200, 100, -.5, .5), "jM", "n2ddt", "weight")
#	j15_1 = j15_1.Clone()
#	h15_1.Add(j15_1)

	j16 = Rdf_Final.Histo2D(("rho_soft", "Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200), "Rho", "jM", "weight")
	j16 = j16.Clone()
	h16.Add(j16)
	
	j16_1 = Rdf_Final_noRho.Histo2D(("rho_soft_1", "Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200), "Rho", "jM", "weight")
	j16_1 = j16_1.Clone()
	h16_1.Add(j16_1)
	
	j17 = Rdf_Pass.Histo2D(("rho_soft_pass", "Passing AllQQ >= 0.95 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200), "Rho", "jM", "weight")
	j17 = j17.Clone()
	h17.Add(j17)
	
	j18 = Rdf_Fail.Histo2D(("rho_soft_fail", "Failing AllQQ < 0.95 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200), "Rho", "jM", "weight")
	j18 = j18.Clone()
	h18.Add(j18)
	
	j19 = Rdf_Final.Histo2D(("n2_pt", "N2 vs. Jet pT", 100, 0, 1, 400, 0, 2000), "N2", "jPt", "weight")
	j19 = j19.Clone()
	h19.Add(j19)
	
	j19_1 = Rdf_Final.Histo2D(("pt_n2", "Jet pT vs. N2", 400, 0, 2000, 100, 0, 1), "jPt", "N2", "weight")
	j19_1 = j19_1.Clone()
	h19_1.Add(j19_1)

#	j20 = Rdf_Final.Histo2D(("n2ddt_pt", "N2DDT vs. Jet pT", 100, -.5, .5, 400, 0, 2000), "n2ddt", "jPt", "weight")
#	j20 = j20.Clone()
#	h20.Add(j20)
		
#	j20_1 = Rdf_Final.Histo2D(("pt_n2ddt", "Jet pT vs. N2DDT", 100, 0, 1000, 100, -.5, .5), "jPt", "n2ddt", "weight")
#	j20_1 = j20_1.Clone()
#	h20_1.Add(j20_1)

        j21 = Rdf_Pass.Histo2D(("pt_soft_pass", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200), "jPt", "jM", "weight")
        j21 = j21.Clone()
        h21.Add(j21)


        j21_1 = Rdf_Final.Histo2D(("pt_soft_tot", "Total Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200), "jPt", "jM", "weight")
        j21_1 = j21_1.Clone()
        h21_1.Add(j21_1)


        j23 = Rdf_Fail.Histo2D(("pt_soft_fail", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200), "jPt", "jM", "weight")
        j23 = j23.Clone()
        h23.Add(j23)

		

	j24 = Rdf_Pass.Histo2D(("pt_rho_pass", "Passing AllQQ >= 0.95 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1), "jPt", "Rho", "weight")
	j24 = j24.Clone()
	h24.Add(j24)

	j25 = Rdf_Fail.Histo2D(("pt_rho_fail", "Failing AllQQ < 0.95 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1), "jPt", "Rho", "weight")
	j25 = j25.Clone()
	h25.Add(j25)


        j29_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide4", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200), "jPt", "jM", "weight")
        j29_w = j29_w.Clone()
        h29_w.Add(j29_w)

        j30_w = Rdf_Final.Histo2D(("pt_soft_tot_wide4", "Total Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200), "jPt", "jM", "weight")
        j30_w = j30_w.Clone()
        h30_w.Add(j30_w)

        j31_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide4", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200), "jPt", "jM", "weight")
        j31_w = j31_w.Clone()
        h31_w.Add(j31_w)
	
        j32_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide4_wide", "Wide Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200), "jPt", "jM", "weight")
        j32_w = j32_w.Clone()
        h32_w.Add(j32_w)

        j33_w = Rdf_Final.Histo2D(("pt_soft_tot_wide4_wide", "Wide Total Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200), "jPt", "jM", "weight")
        j33_w = j33_w.Clone()
        h33_w.Add(j33_w)

        j34_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide4_wide", "Wide Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200), "jPt", "jM", "weight")
        j34_w = j34_w.Clone()
        h34_w.Add(j34_w)

        j35_w = Rdf_Pass.Histo2D(("pt_rho_pass_wide4_thin", "Passing AllQQ >= 0.95 Jet pT vs. Rho", 15, widebins4, 28, -8, -1), "jPt", "Rho", "weight")
        j35_w = j35_w.Clone()
        h35_w.Add(j35_w)

        j36_w = Rdf_Final.Histo2D(("pt_rho_tot_wide4_thin", "Total Jet pT vs. Rho", 15, widebins4, 28, -8, -1), "jPt", "Rho", "weight")
        j36_w = j36_w.Clone()
        h36_w.Add(j36_w)

        j37_w = Rdf_Fail.Histo2D(("pt_rho_fail_wide4_thin", "Failing AllQQ < 0.95 Jet pT vs. Rho", 15, widebins4, 28, -8, -1), "jPt", "Rho", "weight")
        j37_w = j37_w.Clone()
        h37_w.Add(j37_w)
	
        j38_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide5_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200), "jPt", "jM", "weight")
        j38_w = j38_w.Clone()
        h38_w.Add(j38_w)

        j39_w = Rdf_Final.Histo2D(("pt_soft_tot_wide5_wide", "Total Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200), "jPt", "jM", "weight")
        j39_w = j39_w.Clone()
        h39_w.Add(j39_w)

        j40_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide5_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200), "jPt", "jM", "weight")
        j40_w = j40_w.Clone()
        h40_w.Add(j40_w)
        
	j41_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide6_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200), "jPt", "jM", "weight")
        j41_w = j41_w.Clone()
        h41_w.Add(j41_w)

        j42_w = Rdf_Final.Histo2D(("pt_soft_tot_wide6_wide", "Total Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200), "jPt", "jM", "weight")
        j42_w = j42_w.Clone()
        h42_w.Add(j42_w)

        j43_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide6_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200), "jPt", "jM", "weight")
        j43_w = j43_w.Clone()
        h43_w.Add(j43_w)

        j44_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide7_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200), "jPt", "jM", "weight")
        j44_w = j44_w.Clone()
        h44_w.Add(j44_w)

        j45_w = Rdf_Final.Histo2D(("pt_soft_tot_wide7_wide", "Total Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200), "jPt", "jM", "weight")
        j45_w = j45_w.Clone()
        h45_w.Add(j45_w)

        j46_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide7_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200), "jPt", "jM", "weight")
        j46_w = j46_w.Clone()
        h46_w.Add(j46_w)

        j47_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w = j47_w.Clone()
        h47_w.Add(j47_w)

        j48_w = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j48_w = j48_w.Clone()
        h48_w.Add(j48_w)

        j49_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide8_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w = j49_w.Clone()
        h49_w.Add(j49_w)
	
	# New 2018 pT bins
        j59_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w = j59_w.Clone()
        h59_w.Add(j59_w)

        j60_w = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j60_w = j60_w.Clone()
        h60_w.Add(j60_w)

        j61_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide12_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w = j61_w.Clone()
        h61_w.Add(j61_w)

        j62_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w = j62_w.Clone()
        h62_w.Add(j62_w)

        j63_w = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide", "Total Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j63_w = j63_w.Clone()
        h63_w.Add(j63_w)

        j64_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide13_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w = j64_w.Clone()
        h64_w.Add(j64_w)

        j65_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w = j65_w.Clone()
        h65_w.Add(j65_w)

        j66_w = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide", "Total Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j66_w = j66_w.Clone()
        h66_w.Add(j66_w)

        j67_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide14_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w = j67_w.Clone()
        h67_w.Add(j67_w)

        j68_w = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w = j68_w.Clone()
        h68_w.Add(j68_w)

        j69_w = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide", "Total Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j69_w = j69_w.Clone()
        h69_w.Add(j69_w)

        j70_w = Rdf_Fail.Histo2D(("pt_soft_fail_wide15_wide", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w = j70_w.Clone()
        h70_w.Add(j70_w)


	# New Histograms
        j71 = Rdf_Pass.Histo2D(("pho_pt_jet_pt_pass", "Passing Photon pT vs. Jet pT", 90, 100, 1000, 90, 100, 1000), "pPt", "jPt", "weight")
        j71 = j71.Clone()
        h71.Add(j71)
        
	j72 = Rdf_Final.Histo2D(("pho_pt_jet_pt_total", "Photon pT vs. Jet pT", 90, 100, 1000, 90, 100, 1000), "pPt", "jPt", "weight")
        j72 = j72.Clone()
        h72.Add(j72)
        
	j73 = Rdf_Fail.Histo2D(("pho_pt_jet_pt_fail", "Failing Photon pT vs. Jet pT", 90, 100, 1000, 90, 100, 1000), "pPt", "jPt", "weight")
        j73 = j73.Clone()
        h73.Add(j73)

	# Widebins with alternate passing scores
        j47_w_PN80 = Rdf_AllQQ80.Histo2D(("pt_soft_pass_wide8_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN80 = j47_w_PN80.Clone()
        h47_w_PN80.Add(j47_w_PN80)

        j49_w_PN80 = Rdf_AllQQ80_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN80", "Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN80 = j49_w_PN80.Clone()
        h49_w_PN80.Add(j49_w_PN80)
        
	j47_w_PN85 = Rdf_AllQQ85.Histo2D(("pt_soft_pass_wide8_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN85 = j47_w_PN85.Clone()
        h47_w_PN85.Add(j47_w_PN85)

        j49_w_PN85 = Rdf_AllQQ85_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN85", "Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN85 = j49_w_PN85.Clone()
        h49_w_PN85.Add(j49_w_PN85)

        j47_w_PN90 = Rdf_AllQQ90.Histo2D(("pt_soft_pass_wide8_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN90 = j47_w_PN90.Clone()
        h47_w_PN90.Add(j47_w_PN90)

        j49_w_PN90 = Rdf_AllQQ90_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN90", "Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN90 = j49_w_PN90.Clone()
        h49_w_PN90.Add(j49_w_PN90)

        j47_w_PN91 = Rdf_AllQQ91.Histo2D(("pt_soft_pass_wide8_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN91 = j47_w_PN91.Clone()
        h47_w_PN91.Add(j47_w_PN91)

        j49_w_PN91 = Rdf_AllQQ91_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN91", "Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN91 = j49_w_PN91.Clone()
        h49_w_PN91.Add(j49_w_PN91)

        j47_w_PN92 = Rdf_AllQQ92.Histo2D(("pt_soft_pass_wide8_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN92 = j47_w_PN92.Clone()
        h47_w_PN92.Add(j47_w_PN92)

        j49_w_PN92 = Rdf_AllQQ92_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN92", "Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN92 = j49_w_PN92.Clone()
        h49_w_PN92.Add(j49_w_PN92)

        j47_w_PN93 = Rdf_AllQQ93.Histo2D(("pt_soft_pass_wide8_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN93 = j47_w_PN93.Clone()
        h47_w_PN93.Add(j47_w_PN93)

        j49_w_PN93 = Rdf_AllQQ93_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN93", "Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN93 = j49_w_PN93.Clone()
        h49_w_PN93.Add(j49_w_PN93)

        j47_w_PN94 = Rdf_AllQQ94.Histo2D(("pt_soft_pass_wide8_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_PN94 = j47_w_PN94.Clone()
        h47_w_PN94.Add(j47_w_PN94)

        j49_w_PN94 = Rdf_AllQQ94_Fail.Histo2D(("pt_soft_fail_wide8_wide_PN94", "Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_PN94 = j49_w_PN94.Clone()
        h49_w_PN94.Add(j49_w_PN94)

        j59_w_PN80 = Rdf_AllQQ80.Histo2D(("pt_soft_pass_wide12_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN80 = j59_w_PN80.Clone()
        h59_w_PN80.Add(j59_w_PN80)

        j61_w_PN80 = Rdf_AllQQ80_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN80", "Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN80 = j61_w_PN80.Clone()
        h61_w_PN80.Add(j61_w_PN80)
        
	j59_w_PN85 = Rdf_AllQQ85.Histo2D(("pt_soft_pass_wide12_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN85 = j59_w_PN85.Clone()
        h59_w_PN85.Add(j59_w_PN85)

        j61_w_PN85 = Rdf_AllQQ85_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN85", "Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN85 = j61_w_PN85.Clone()
        h61_w_PN85.Add(j61_w_PN85)

        j59_w_PN90 = Rdf_AllQQ90.Histo2D(("pt_soft_pass_wide12_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN90 = j59_w_PN90.Clone()
        h59_w_PN90.Add(j59_w_PN90)

        j61_w_PN90 = Rdf_AllQQ90_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN90", "Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN90 = j61_w_PN90.Clone()
        h61_w_PN90.Add(j61_w_PN90)

        j59_w_PN91 = Rdf_AllQQ91.Histo2D(("pt_soft_pass_wide12_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN91 = j59_w_PN91.Clone()
        h59_w_PN91.Add(j59_w_PN91)

        j61_w_PN91 = Rdf_AllQQ91_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN91", "Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN91 = j61_w_PN91.Clone()
        h61_w_PN91.Add(j61_w_PN91)

        j59_w_PN92 = Rdf_AllQQ92.Histo2D(("pt_soft_pass_wide12_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN92 = j59_w_PN92.Clone()
        h59_w_PN92.Add(j59_w_PN92)

        j61_w_PN92 = Rdf_AllQQ92_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN92", "Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN92 = j61_w_PN92.Clone()
        h61_w_PN92.Add(j61_w_PN92)

        j59_w_PN93 = Rdf_AllQQ93.Histo2D(("pt_soft_pass_wide12_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN93 = j59_w_PN93.Clone()
        h59_w_PN93.Add(j59_w_PN93)

        j61_w_PN93 = Rdf_AllQQ93_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN93", "Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN93 = j61_w_PN93.Clone()
        h61_w_PN93.Add(j61_w_PN93)

        j59_w_PN94 = Rdf_AllQQ94.Histo2D(("pt_soft_pass_wide12_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j59_w_PN94 = j59_w_PN94.Clone()
        h59_w_PN94.Add(j59_w_PN94)

        j61_w_PN94 = Rdf_AllQQ94_Fail.Histo2D(("pt_soft_fail_wide12_wide_PN94", "Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight")
        j61_w_PN94 = j61_w_PN94.Clone()
        h61_w_PN94.Add(j61_w_PN94)


        j62_w_PN80 = Rdf_AllQQ80.Histo2D(("pt_soft_pass_wide13_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN80 = j62_w_PN80.Clone()
        h62_w_PN80.Add(j62_w_PN80)

        j64_w_PN80 = Rdf_AllQQ80_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN80", "Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN80 = j64_w_PN80.Clone()
        h64_w_PN80.Add(j64_w_PN80)
        
	j62_w_PN85 = Rdf_AllQQ85.Histo2D(("pt_soft_pass_wide13_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN85 = j62_w_PN85.Clone()
        h62_w_PN85.Add(j62_w_PN85)

        j64_w_PN85 = Rdf_AllQQ85_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN85", "Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN85 = j64_w_PN85.Clone()
        h64_w_PN85.Add(j64_w_PN85)

        j62_w_PN90 = Rdf_AllQQ90.Histo2D(("pt_soft_pass_wide13_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN90 = j62_w_PN90.Clone()
        h62_w_PN90.Add(j62_w_PN90)

        j64_w_PN90 = Rdf_AllQQ90_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN90", "Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN90 = j64_w_PN90.Clone()
        h64_w_PN90.Add(j64_w_PN90)

        j62_w_PN91 = Rdf_AllQQ91.Histo2D(("pt_soft_pass_wide13_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN91 = j62_w_PN91.Clone()
        h62_w_PN91.Add(j62_w_PN91)

        j64_w_PN91 = Rdf_AllQQ91_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN91", "Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN91 = j64_w_PN91.Clone()
        h64_w_PN91.Add(j64_w_PN91)

        j62_w_PN92 = Rdf_AllQQ92.Histo2D(("pt_soft_pass_wide13_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN92 = j62_w_PN92.Clone()
        h62_w_PN92.Add(j62_w_PN92)

        j64_w_PN92 = Rdf_AllQQ92_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN92", "Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN92 = j64_w_PN92.Clone()
        h64_w_PN92.Add(j64_w_PN92)

        j62_w_PN93 = Rdf_AllQQ93.Histo2D(("pt_soft_pass_wide13_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN93 = j62_w_PN93.Clone()
        h62_w_PN93.Add(j62_w_PN93)

        j64_w_PN93 = Rdf_AllQQ93_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN93", "Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN93 = j64_w_PN93.Clone()
        h64_w_PN93.Add(j64_w_PN93)

        j62_w_PN94 = Rdf_AllQQ94.Histo2D(("pt_soft_pass_wide13_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j62_w_PN94 = j62_w_PN94.Clone()
        h62_w_PN94.Add(j62_w_PN94)

        j64_w_PN94 = Rdf_AllQQ94_Fail.Histo2D(("pt_soft_fail_wide13_wide_PN94", "Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight")
        j64_w_PN94 = j64_w_PN94.Clone()
        h64_w_PN94.Add(j64_w_PN94)

        j65_w_PN80 = Rdf_AllQQ80.Histo2D(("pt_soft_pass_wide14_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN80 = j65_w_PN80.Clone()
        h65_w_PN80.Add(j65_w_PN80)

        j67_w_PN80 = Rdf_AllQQ80_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN80", "Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN80 = j67_w_PN80.Clone()
        h67_w_PN80.Add(j67_w_PN80)
        
	j65_w_PN85 = Rdf_AllQQ85.Histo2D(("pt_soft_pass_wide14_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN85 = j65_w_PN85.Clone()
        h65_w_PN85.Add(j65_w_PN85)

        j67_w_PN85 = Rdf_AllQQ85_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN85", "Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN85 = j67_w_PN85.Clone()
        h67_w_PN85.Add(j67_w_PN85)

        j65_w_PN90 = Rdf_AllQQ90.Histo2D(("pt_soft_pass_wide14_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN90 = j65_w_PN90.Clone()
        h65_w_PN90.Add(j65_w_PN90)

        j67_w_PN90 = Rdf_AllQQ90_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN90", "Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN90 = j67_w_PN90.Clone()
        h67_w_PN90.Add(j67_w_PN90)

        j65_w_PN91 = Rdf_AllQQ91.Histo2D(("pt_soft_pass_wide14_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN91 = j65_w_PN91.Clone()
        h65_w_PN91.Add(j65_w_PN91)

        j67_w_PN91 = Rdf_AllQQ91_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN91", "Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN91 = j67_w_PN91.Clone()
        h67_w_PN91.Add(j67_w_PN91)

        j65_w_PN92 = Rdf_AllQQ92.Histo2D(("pt_soft_pass_wide14_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN92 = j65_w_PN92.Clone()
        h65_w_PN92.Add(j65_w_PN92)

        j67_w_PN92 = Rdf_AllQQ92_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN92", "Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN92 = j67_w_PN92.Clone()
        h67_w_PN92.Add(j67_w_PN92)

        j65_w_PN93 = Rdf_AllQQ93.Histo2D(("pt_soft_pass_wide14_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN93 = j65_w_PN93.Clone()
        h65_w_PN93.Add(j65_w_PN93)

        j67_w_PN93 = Rdf_AllQQ93_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN93", "Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN93 = j67_w_PN93.Clone()
        h67_w_PN93.Add(j67_w_PN93)

        j65_w_PN94 = Rdf_AllQQ94.Histo2D(("pt_soft_pass_wide14_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j65_w_PN94 = j65_w_PN94.Clone()
        h65_w_PN94.Add(j65_w_PN94)

        j67_w_PN94 = Rdf_AllQQ94_Fail.Histo2D(("pt_soft_fail_wide14_wide_PN94", "Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight")
        j67_w_PN94 = j67_w_PN94.Clone()
        h67_w_PN94.Add(j67_w_PN94)

        j68_w_PN80 = Rdf_AllQQ80.Histo2D(("pt_soft_pass_wide15_wide_PN80", "Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN80 = j68_w_PN80.Clone()
        h68_w_PN80.Add(j68_w_PN80)

        j70_w_PN80 = Rdf_AllQQ80_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN80", "Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN80 = j70_w_PN80.Clone()
        h70_w_PN80.Add(j70_w_PN80)
        
	j68_w_PN85 = Rdf_AllQQ85.Histo2D(("pt_soft_pass_wide15_wide_PN85", "Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN85 = j68_w_PN85.Clone()
        h68_w_PN85.Add(j68_w_PN85)

        j70_w_PN85 = Rdf_AllQQ85_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN85", "Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN85 = j70_w_PN85.Clone()
        h70_w_PN85.Add(j70_w_PN85)

        j68_w_PN90 = Rdf_AllQQ90.Histo2D(("pt_soft_pass_wide15_wide_PN90", "Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN90 = j68_w_PN90.Clone()
        h68_w_PN90.Add(j68_w_PN90)

        j70_w_PN90 = Rdf_AllQQ90_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN90", "Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN90 = j70_w_PN90.Clone()
        h70_w_PN90.Add(j70_w_PN90)

        j68_w_PN91 = Rdf_AllQQ91.Histo2D(("pt_soft_pass_wide15_wide_PN91", "Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN91 = j68_w_PN91.Clone()
        h68_w_PN91.Add(j68_w_PN91)

        j70_w_PN91 = Rdf_AllQQ91_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN91", "Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN91 = j70_w_PN91.Clone()
        h70_w_PN91.Add(j70_w_PN91)

        j68_w_PN92 = Rdf_AllQQ92.Histo2D(("pt_soft_pass_wide15_wide_PN92", "Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN92 = j68_w_PN92.Clone()
        h68_w_PN92.Add(j68_w_PN92)

        j70_w_PN92 = Rdf_AllQQ92_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN92", "Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN92 = j70_w_PN92.Clone()
        h70_w_PN92.Add(j70_w_PN92)

        j68_w_PN93 = Rdf_AllQQ93.Histo2D(("pt_soft_pass_wide15_wide_PN93", "Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN93 = j68_w_PN93.Clone()
        h68_w_PN93.Add(j68_w_PN93)

        j70_w_PN93 = Rdf_AllQQ93_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN93", "Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN93 = j70_w_PN93.Clone()
        h70_w_PN93.Add(j70_w_PN93)

        j68_w_PN94 = Rdf_AllQQ94.Histo2D(("pt_soft_pass_wide15_wide_PN94", "Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j68_w_PN94 = j68_w_PN94.Clone()
        h68_w_PN94.Add(j68_w_PN94)

        j70_w_PN94 = Rdf_AllQQ94_Fail.Histo2D(("pt_soft_fail_wide15_wide_PN94", "Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight")
        j70_w_PN94 = j70_w_PN94.Clone()
        h70_w_PN94.Add(j70_w_PN94)



	# Retrain
	j17_r = Rdf_Pass_r.Histo2D(("rho_soft_pass_r", "Passing Retrain AllQQ >= 0.15 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200), "Rho", "jM", "weight")
	j17_r = j17_r.Clone()
	h17_r.Add(j17_r)
	
	j18_r = Rdf_Fail_r.Histo2D(("rho_soft_fail_r", "Failing Retrain AllQQ < 0.15 Rho vs. Softdrop Mass", 28, -8, -1, 40, 0, 200), "Rho", "jM", "weight")
	j18_r = j18_r.Clone()
	h18_r.Add(j18_r)
	
        j21_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200), "jPt", "jM", "weight")
        j21_r = j21_r.Clone()
        h21_r.Add(j21_r)

        j23_r = Rdf_Fail_r.Histo2D(("pt_soft_fail_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 100, 0, 1000, 40, 0, 200), "jPt", "jM", "weight")
        j23_r = j23_r.Clone()
        h23_r.Add(j23_r)

	j24_r = Rdf_Pass_r.Histo2D(("pt_rho_pass_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1), "jPt", "Rho", "weight")
	j24_r = j24_r.Clone()
	h24_r.Add(j24_r)

	j25_r = Rdf_Fail_r.Histo2D(("pt_rho_fail_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Rho", 100, 0, 1000, 28, -8, -1), "jPt", "Rho", "weight")
	j25_r = j25_r.Clone()
	h25_r.Add(j25_r)

        j29_w_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide4_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200), "jPt", "jM", "weight")
        j29_w_r = j29_w_r.Clone()
        h29_w_r.Add(j29_w_r)

        j31_w_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide4_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 200, 0, 200), "jPt", "jM", "weight")
        j31_w_r = j31_w_r.Clone()
        h31_w_r.Add(j31_w_r)
	
        j32_w_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide4_wide_r", "Wide Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200), "jPt", "jM", "weight")
        j32_w_r = j32_w_r.Clone()
        h32_w_r.Add(j32_w_r)

        j34_w_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide4_wide_r", "Wide Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 15, widebins4, 40, 0, 200), "jPt", "jM", "weight")
        j34_w_r = j34_w_r.Clone()
        h34_w_r.Add(j34_w_r)

        j35_w_r = Rdf_Pass_r.Histo2D(("pt_rho_pass_wide4_thin_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Rho", 15, widebins4, 28, -8, -1), "jPt", "Rho", "weight")
        j35_w_r = j35_w_r.Clone()
        h35_w_r.Add(j35_w_r)

        j37_w_r = Rdf_Fail_r.Histo2D(("pt_rho_pass_wide4_thin_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Rho", 15, widebins4, 28, -8, -1), "jPt", "Rho", "weight")
        j37_w_r = j37_w_r.Clone()
        h37_w_r.Add(j37_w_r)
	
        j38_w_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide5_wide_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200), "jPt", "jM", "weight")
        j38_w_r = j38_w_r.Clone()
        h38_w_r.Add(j38_w_r)

        j40_w_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide5_wide_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 19, widebins5, 40, 0, 200), "jPt", "jM", "weight")
        j40_w_r = j40_w_r.Clone()
        h40_w_r.Add(j40_w_r)
        
	j41_w_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide6_wide_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200), "jPt", "jM", "weight")
        j41_w_r = j41_w_r.Clone()
        h41_w_r.Add(j41_w_r)

        j43_w_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide6_wide_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 17, widebins6, 40, 0, 200), "jPt", "jM", "weight")
        j43_w_r = j43_w_r.Clone()
        h43_w_r.Add(j43_w_r)

        j44_w_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide7_wide_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200), "jPt", "jM", "weight")
        j44_w_r = j44_w_r.Clone()
        h44_w_r.Add(j44_w_r)

        j46_w_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide7_wide_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 10, widebins7, 40, 0, 200), "jPt", "jM", "weight")
        j46_w_r = j46_w_r.Clone()
        h46_w_r.Add(j46_w_r)

        j47_w_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j47_w_r = j47_w_r.Clone()
        h47_w_r.Add(j47_w_r)

        j49_w_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight")
        j49_w_r = j49_w_r.Clone()
        h49_w_r.Add(j49_w_r)





	j47 = Rdf_Final.Histo1D(("j47", "Number of Good Reconstructed Primary Verticies", 70, 0, 70), "PV_Good", "weight")
	j47 = j47.Clone()
	h47.Add(j47)

        j50 = Rdf_Final.Histo1D(("j50", "AK4 Jet Eta", 70, -3, 3), "j4eta", "weight")
        j50 = j50.Clone()
        h50.Add(j50)
        j51 = Rdf_Final.Histo1D(("j51", "AK4 Jet Phi", 80, -4, 4), "j4phi", "weight")
        j51 = j51.Clone()
        h51.Add(j51)
        j52 = Rdf_Final.Histo1D(("j52", "AK4 nJet", 25, 0, 25), "nJet", "weight")
        j52 = j52.Clone()
        h52.Add(j52)
        j53 = Rdf_Final.Histo1D(("j53", "AK4 BTag", 200, -1, 1), "jBtag", "weight")
        j53 = j53.Clone()
        h53.Add(j53)

        j54 = Rdf_Final.Histo1D(("j54", "MET pT", 200, 0, 200), "METpt", "weight")
        j54 = j54.Clone()
        h54.Add(j54)
        j55 = Rdf_Final.Histo1D(("j55", "MET ET", 200, 0, 200), "MET_Et", "weight")
        j55 = j55.Clone()
        h55.Add(j55)
        j56 = Rdf_Final.Histo1D(("j56", "PuppiMET pT", 200, 0, 200), "PuppiMETpt", "weight")
        j56 = j56.Clone()
        h56.Add(j56)
        j57 = Rdf_Final.Histo1D(("j57", "PuppiMET ET", 200, 0, 200), "PuppiMET_sumEt", "weight")
        j57 = j57.Clone()
        h57.Add(j57)

        j58 = Rdf_MET.Histo1D(("j58", "AK4 Jet Eta with PUPPI MET cut", 70, -3, 3), "j4eta", "weight")
        j58 = j58.Clone()
        h58.Add(j58)
        j59 = Rdf_MET.Histo1D(("j59", "AK4 Jet Phi with PUPPI MET cut", 80, -4, 4), "j4phi", "weight")
        j59 = j59.Clone()
        h59.Add(j59)
        j60 = Rdf_MET.Histo1D(("j60", "AK4 nJet with PUPPI MET cut", 25, 0, 25), "nJet", "weight")
        j60 = j60.Clone()
        h60.Add(j60)
        j61 = Rdf_MET.Histo1D(("j61", "AK4 BTag with PUPPI MET cut", 200, -1, 1), "jBtag", "weight")
        j61 = j61.Clone()
        h61.Add(j61)
        
	j65 = Rdf_Final.Histo2D(("j65", "Eta vs. Photon pT", 70, -3, 3, 100, 0, 1000), "pEta", "jPt", "weight")
	j65 = j65.Clone()
	h65.Add(j65)
	
	j80 = Rdf_Final.Histo1D(("j80", "AK4 HT", 1000, 0, 5000), "jHT", "weight")
        j80 = j80.Clone()
        h80.Add(j80)
	
	j81 = Rdf_Final.Histo1D(("j81", "AK8 HT", 1000, 0, 5000), "jHT_AK8", "weight")
        j81 = j81.Clone()
        h81.Add(j81)
	
	j90 = Rdf_Final.Histo1D(("j90", "AK4 Jet pT", 200, 0, 2000), "jPt_AK4", "weight")
        j90 = j90.Clone()
        h90.Add(j90)
	
	# Systematics Histograms
        if sample[3] == "mc" or sample[3] == "GJ" or sample[3] == "QCD":
		t2_puUp = Rdf_Final.Histo1D(("t2_puUp", "Softdrop Mass PileUp Up", 40, 0, 200), "jM", "weight_Up")
		t2_puUp = t2_puUp.Clone()
		t2_puUp.SetTitle("Softdrop Mass PileUp Up")
		t2_puUp.SetXTitle("Softdrop Mass")
		h2_puUp.Add(t2_puUp)

        	t2_1_puUp = Rdf_Final.Histo1D(("t2_1_puUp", "Thin Softdrop Mass PileUp Up", 200, 0, 200), "jM", "weight_Up")
        	t2_1_puUp = t2_1_puUp.Clone()
        	t2_1_puUp.SetTitle("Thin Softdrop Mass PileUp Up")
        	t2_1_puUp.SetXTitle("Softdrop Mass")
        	h2_1_puUp.Add(t2_1_puUp)

        	t2_2_puUp = Rdf_Final.Histo1D(("t2_2_puUp", "Thin (Uncorrected) Softdrop Mass PileUp Up", 200, 0, 200), "jM_uncorr", "weight_Up")
        	t2_2_puUp = t2_2_puUp.Clone()
        	t2_2_puUp.SetTitle("Thin (Uncorrected) Softdrop Mass PileUp Up")
        	t2_2_puUp.SetXTitle("Softdrop Mass")
        	h2_2_puUp.Add(t2_2_puUp)
		
		t5_puUp = Rdf_Final.Histo1D(("t5_puUp", "Jet pT PileUp Up", 100, 0, 1000), "jPt", "weight_Up")
		t5_puUp = t5_puUp.Clone()
		t5_puUp.SetTitle("Jet pT PileUp Up")
		t5_puUp.SetXTitle("pT")
		h5_puUp.Add(t5_puUp)

        	t5_1_puUp = Rdf_Final.Histo1D(("t5_1_puUp", "Thin Jet pT PileUp Up", 400, 0, 2000), "jPt", "weight_Up")
        	t5_1_puUp = t5_1_puUp.Clone()
        	t5_1_puUp.SetTitle("Thin Jet pT PileUp Up")
        	t5_1_puUp.SetXTitle("pT")
        	h5_1_puUp.Add(t5_1_puUp)

		t6_puUp = Rdf_Final.Histo1D(("t6_puUp", "Number of Good Reconstructed Primary Verticies PileUp Up", 70, 0, 70), "PV_Good", "weight_Up")
		t6_puUp = t6_puUp.Clone()
		h6_puUp.Add(t6_puUp)

		t2_puDown = Rdf_Final.Histo1D(("t2_puDown", "Softdrop Mass PileUp Down", 40, 0, 200), "jM", "weight_Down")
		t2_puDown = t2_puDown.Clone()
		t2_puDown.SetTitle("Softdrop Mass PileUp Down")
		t2_puDown.SetXTitle("Softdrop Mass")
		h2_puDown.Add(t2_puDown)

        	t2_1_puDown = Rdf_Final.Histo1D(("t2_1_puDown", "Thin Softdrop Mass PileUp Down", 200, 0, 200), "jM", "weight_Down")
        	t2_1_puDown = t2_1_puDown.Clone()
        	t2_1_puDown.SetTitle("Thin Softdrop Mass PileUp Down")
        	t2_1_puDown.SetXTitle("Softdrop Mass")
        	h2_1_puDown.Add(t2_1_puDown)

        	t2_2_puDown = Rdf_Final.Histo1D(("t2_2_puDown", "Thin (Uncorrected) Softdrop Mass PileUp Down", 200, 0, 200), "jM_uncorr", "weight_Down")
        	t2_2_puDown = t2_2_puDown.Clone()
        	t2_2_puDown.SetTitle("Thin (Uncorrected) Softdrop Mass PileUp Down")
        	t2_2_puDown.SetXTitle("Softdrop Mass")
        	h2_2_puDown.Add(t2_2_puDown)
		
		t5_puDown = Rdf_Final.Histo1D(("t5_puDown", "Jet pT PileUp Down", 100, 0, 1000), "jPt", "weight_Down")
		t5_puDown = t5_puDown.Clone()
		t5_puDown.SetTitle("Jet pT PileUp Down")
		t5_puDown.SetXTitle("pT")
		h5_puDown.Add(t5_puDown)

        	t5_1_puDown = Rdf_Final.Histo1D(("t5_1_puDown", "Thin Jet pT PileUp Down", 400, 0, 2000), "jPt", "weight_Down")
        	t5_1_puDown = t5_1_puDown.Clone()
        	t5_1_puDown.SetTitle("Thin Jet pT PileUp Down")
        	t5_1_puDown.SetXTitle("pT")
        	h5_1_puDown.Add(t5_1_puDown)
		
		t6_puDown = Rdf_Final.Histo1D(("t6_puDown", "Number of Good Reconstructed Primary Verticies PileUp Down", 70, 0, 70), "PV_Good", "weight_Down")
		t6_puDown = t6_puDown.Clone()
		h6_puDown.Add(t6_puDown)
		
		t2_jerUp = Rdf_Final.Histo1D(("t2_jerUp", "Softdrop Mass JER Up", 40, 0, 200), "jM_jerUp", "weight")
		t2_jerUp = t2_jerUp.Clone()
		t2_jerUp.SetTitle("Softdrop Mass JER Up")
		t2_jerUp.SetXTitle("Softdrop Mass")
		h2_jerUp.Add(t2_jerUp)

        	t2_1_jerUp = Rdf_Final.Histo1D(("t2_1_jerUp", "Thin Softdrop Mass JER Up", 200, 0, 200), "jM_jerUp", "weight")
        	t2_1_jerUp = t2_1_jerUp.Clone()
        	t2_1_jerUp.SetTitle("Thin Softdrop Mass JER Up")
        	t2_1_jerUp.SetXTitle("Softdrop Mass")
        	h2_1_jerUp.Add(t2_1_jerUp)

        	t2_2_jerUp = Rdf_Final.Histo1D(("t2_2_jerUp", "Thin (Uncorrected) Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jerUp", "weight")
        	t2_2_jerUp = t2_2_jerUp.Clone()
        	t2_2_jerUp.SetTitle("Thin (Uncorrected) Softdrop Mass JER Up")
        	t2_2_jerUp.SetXTitle("Softdrop Mass")
        	h2_2_jerUp.Add(t2_2_jerUp)
		
		t5_jerUp = Rdf_Final.Histo1D(("t5_jerUp", "Jet pT JER Up", 100, 0, 1000), "jPt_jerUp", "weight")
		t5_jerUp = t5_jerUp.Clone()
		t5_jerUp.SetTitle("Jet pT JER Up")
		t5_jerUp.SetXTitle("pT")
		h5_jerUp.Add(t5_jerUp)

        	t5_1_jerUp = Rdf_Final.Histo1D(("t5_1_jerUp", "Thin Jet pT JER Up", 400, 0, 2000), "jPt_jerUp", "weight")
        	t5_1_jerUp = t5_1_jerUp.Clone()
        	t5_1_jerUp.SetTitle("Thin Jet pT JER Up")
        	t5_1_jerUp.SetXTitle("pT")
        	h5_1_jerUp.Add(t5_1_jerUp)

		t2_jerDown = Rdf_Final.Histo1D(("t2_jerDown", "Softdrop Mass JER Down", 40, 0, 200), "jM_jerDown", "weight")
		t2_jerDown = t2_jerDown.Clone()
		t2_jerDown.SetTitle("Softdrop Mass JER Down")
		t2_jerDown.SetXTitle("Softdrop Mass")
		h2_jerDown.Add(t2_jerDown)

        	t2_1_jerDown = Rdf_Final.Histo1D(("t2_1_jerDown", "Thin Softdrop Mass JER Down", 200, 0, 200), "jM_jerDown", "weight")
        	t2_1_jerDown = t2_1_jerDown.Clone()
        	t2_1_jerDown.SetTitle("Thin Softdrop Mass JER Down")
        	t2_1_jerDown.SetXTitle("Softdrop Mass")
        	h2_1_jerDown.Add(t2_1_jerDown)

        	t2_2_jerDown = Rdf_Final.Histo1D(("t2_2_jerDown", "Thin (Uncorrected) Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jerDown", "weight")
        	t2_2_jerDown = t2_2_jerDown.Clone()
        	t2_2_jerDown.SetTitle("Thin (Uncorrected) Softdrop Mass JER Down")
        	t2_2_jerDown.SetXTitle("Softdrop Mass")
        	h2_2_jerDown.Add(t2_2_jerDown)
		
		t5_jerDown = Rdf_Final.Histo1D(("t5_jerDown", "Jet pT JER Down", 100, 0, 1000), "jPt_jerDown", "weight")
		t5_jerDown = t5_jerDown.Clone()
		t5_jerDown.SetTitle("Jet pT JER Down")
		t5_jerDown.SetXTitle("pT")
		h5_jerDown.Add(t5_jerDown)

        	t5_1_jerDown = Rdf_Final.Histo1D(("t5_1_jerDown", "Thin Jet pT JER Down", 400, 0, 2000), "jPt_jerDown", "weight")
        	t5_1_jerDown = t5_1_jerDown.Clone()
        	t5_1_jerDown.SetTitle("Thin Jet pT JER Down")
        	t5_1_jerDown.SetXTitle("pT")
        	h5_1_jerDown.Add(t5_1_jerDown)
		
		
		t2_jesUp = Rdf_Final.Histo1D(("t2_jesUp", "Softdrop Mass JES Up", 40, 0, 200), "jM_jesUp", "weight")
		t2_jesUp = t2_jesUp.Clone()
		t2_jesUp.SetTitle("Softdrop Mass JES Up")
		t2_jesUp.SetXTitle("Softdrop Mass")
		h2_jesUp.Add(t2_jesUp)

        	t2_1_jesUp = Rdf_Final.Histo1D(("t2_1_jesUp", "Thin Softdrop Mass JES Up", 200, 0, 200), "jM_jesUp", "weight")
        	t2_1_jesUp = t2_1_jesUp.Clone()
        	t2_1_jesUp.SetTitle("Thin Softdrop Mass JES Up")
        	t2_1_jesUp.SetXTitle("Softdrop Mass")
        	h2_1_jesUp.Add(t2_1_jesUp)

        	t2_2_jesUp = Rdf_Final.Histo1D(("t2_2_jesUp", "Thin (Uncorrected) Softdrop Mass JES Up", 200, 0, 200), "jM_uncorr_jesUp", "weight")
        	t2_2_jesUp = t2_2_jesUp.Clone()
        	t2_2_jesUp.SetTitle("Thin (Uncorrected) Softdrop Mass JES Up")
        	t2_2_jesUp.SetXTitle("Softdrop Mass")
        	h2_2_jesUp.Add(t2_2_jesUp)
		
		t5_jesUp = Rdf_Final.Histo1D(("t5_jesUp", "Jet pT JES Up", 100, 0, 1000), "jPt_jesUp", "weight")
		t5_jesUp = t5_jesUp.Clone()
		t5_jesUp.SetTitle("Jet pT JES Up")
		t5_jesUp.SetXTitle("pT")
		h5_jesUp.Add(t5_jesUp)

        	t5_1_jesUp = Rdf_Final.Histo1D(("t5_1_jesUp", "Thin Jet pT JES Up", 400, 0, 2000), "jPt_jesUp", "weight")
        	t5_1_jesUp = t5_1_jesUp.Clone()
        	t5_1_jesUp.SetTitle("Thin Jet pT JES Up")
        	t5_1_jesUp.SetXTitle("pT")
        	h5_1_jesUp.Add(t5_1_jesUp)

		t2_jesDown = Rdf_Final.Histo1D(("t2_jesDown", "Softdrop Mass JES Down", 40, 0, 200), "jM_jesDown", "weight")
		t2_jesDown = t2_jesDown.Clone()
		t2_jesDown.SetTitle("Softdrop Mass JES Down")
		t2_jesDown.SetXTitle("Softdrop Mass")
		h2_jesDown.Add(t2_jesDown)

        	t2_1_jesDown = Rdf_Final.Histo1D(("t2_1_jesDown", "Thin Softdrop Mass JES Down", 200, 0, 200), "jM_jesDown", "weight")
        	t2_1_jesDown = t2_1_jesDown.Clone()
        	t2_1_jesDown.SetTitle("Thin Softdrop Mass JES Down")
        	t2_1_jesDown.SetXTitle("Softdrop Mass")
        	h2_1_jesDown.Add(t2_1_jesDown)

        	t2_2_jesDown = Rdf_Final.Histo1D(("t2_2_jesDown", "Thin (Uncorrected) Softdrop Mass JES Down", 200, 0, 200), "jM_uncorr_jesDown", "weight")
        	t2_2_jesDown = t2_2_jesDown.Clone()
        	t2_2_jesDown.SetTitle("Thin (Uncorrected) Softdrop Mass JES Down")
        	t2_2_jesDown.SetXTitle("Softdrop Mass")
        	h2_2_jesDown.Add(t2_2_jesDown)
		
		t5_jesDown = Rdf_Final.Histo1D(("t5_jesDown", "Jet pT JES Down", 100, 0, 1000), "jPt_jesDown", "weight")
		t5_jesDown = t5_jesDown.Clone()
		t5_jesDown.SetTitle("Jet pT JES Down")
		t5_jesDown.SetXTitle("pT")
		h5_jesDown.Add(t5_jesDown)

        	t5_1_jesDown = Rdf_Final.Histo1D(("t5_1_jesDown", "Thin Jet pT JES Down", 400, 0, 2000), "jPt_jesDown", "weight")
        	t5_1_jesDown = t5_1_jesDown.Clone()
        	t5_1_jesDown.SetTitle("Thin Jet pT JES Down")
        	t5_1_jesDown.SetXTitle("pT")
        	h5_1_jesDown.Add(t5_1_jesDown)
		
		
		q1_puUp = Rdf_Pass.Histo1D(("q1_puUp", "Passing AllQQ >= 0.95 Softdrop Mass PileUp Up", 40, 0, 200), "jM", "weight_Up")
		q1_puUp = q1_puUp.Clone()
		q1_puUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass PileUp Up")
		q1_puUp.SetXTitle("Softdrop Mass")
		p1_puUp.Add(q1_puUp)
	
	        q1_1_puUp = Rdf_Pass.Histo1D(("q1_1_puUp", "Thin Passing AllQQ >= 0.95 Softdrop Mass PileUp Up", 200, 0, 200), "jM", "weight_Up")
	        q1_1_puUp = q1_1_puUp.Clone()
	        q1_1_puUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass PileUp Up")
       		q1_1_puUp.SetXTitle("Softdrop Mass")
        	p1_1_puUp.Add(q1_1_puUp)

        	q1_2_puUp = Rdf_Pass.Histo1D(("q1_2_puUp", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass PileUp Up", 200, 0, 200), "jM_uncorr", "weight_Up")
        	q1_2_puUp = q1_2_puUp.Clone()
        	q1_2_puUp.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass PileUp Up")
        	q1_2_puUp.SetXTitle("Softdrop Mass")
        	p1_2_puUp.Add(q1_2_puUp)
		
		q3_puUp = Rdf_Pass.Histo1D(("q3_puUp", "Passing AllQQ >= 0.95 Jet pT PileUp Up", 100, 0, 1000), "jPt", "weight_Up")
		q3_puUp = q3_puUp.Clone()
		q3_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT")
		q3_puUp.SetXTitle("Jet pT")
		p3_puUp.Add(q3_puUp)
	
		q3_1_puUp = Rdf_Pass.Histo1D(("q3_1_puUp", "Thin Passing AllQQ >= 0.95 Jet pT PileUp Up", 400, 0, 2000), "jPt", "weight_Up")
		q3_1_puUp = q3_1_puUp.Clone()
		q3_1_puUp.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT PileUp Up")
		q3_1_puUp.SetXTitle("Jet pT")
		p3_1_puUp.Add(q3_1_puUp)
		
		u1_puUp = Rdf_Fail.Histo1D(("u1_puUp", "Failing AllQQ < 0.95 Softdrop Mass PileUp Up", 40, 0, 200), "jM", "weight_Up")
		u1_puUp = u1_puUp.Clone()
		u1_puUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Up")
		u1_puUp.SetXTitle("Softdrop Mass PileUp Up")
		f1_puUp.Add(u1_puUp)

	        u1_1_puUp = Rdf_Fail.Histo1D(("u1_1_puUp", "Failing AllQQ < 0.95 Softdrop Mass PileUp Up", 200, 0, 200), "jM", "weight_Up")
	        u1_1_puUp = u1_1_puUp.Clone()
	        u1_1_puUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Up")
	        u1_1_puUp.SetXTitle("Softdrop Mass")
	        f1_1_puUp.Add(u1_1_puUp)
	
	        u1_2_puUp = Rdf_Fail.Histo1D(("u1_2_puUp", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass PileUp Up", 200, 0, 200), "jM_uncorr", "weight_Up")
	        u1_2_puUp = u1_2_puUp.Clone()
	        u1_2_puUp.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass PileUp Up")
	        u1_2_puUp.SetXTitle("Softdrop Mass")
	        f1_2_puUp.Add(u1_2_puUp)

		u3_puUp = Rdf_Fail.Histo1D(("u3_puUp", "Failing AllQQ < 0.95 Jet pT PileUp Up", 100, 0, 1000), "jPt", "weight_Up")
		u3_puUp = u3_puUp.Clone()
		u3_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT PileUp Up")
		u3_puUp.SetXTitle("Jet pT")
		f3_puUp.Add(u3_puUp)
	
		u3_1_puUp = Rdf_Fail.Histo1D(("u3_1_puUp", "Thin Failing AllQQ < 0.95 Jet pT PileUp Up", 400, 0, 2000), "jPt", "weight_Up")
		u3_1_puUp = u3_1_puUp.Clone()
		u3_1_puUp.SetTitle("Thin Failing AllQQ < 0.95 Jet pT PileUp Up")
		u3_1_puUp.SetXTitle("Jet pT")
		f3_1_puUp.Add(u3_1_puUp)


		q1_puDown = Rdf_Pass.Histo1D(("q1_puDown", "Passing AllQQ >= 0.95 Softdrop Mass PileUp Down", 40, 0, 200), "jM", "weight_Down")
		q1_puDown = q1_puDown.Clone()
		q1_puDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass PileUp Down")
		q1_puDown.SetXTitle("Softdrop Mass")
		p1_puDown.Add(q1_puDown)
	
	        q1_1_puDown = Rdf_Pass.Histo1D(("q1_1_puDown", "Thin Passing AllQQ >= 0.95 Softdrop Mass PileUp Down", 200, 0, 200), "jM", "weight_Down")
	        q1_1_puDown = q1_1_puDown.Clone()
	        q1_1_puDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass PileUp Down")
       		q1_1_puDown.SetXTitle("Softdrop Mass")
        	p1_1_puDown.Add(q1_1_puDown)

        	q1_2_puDown = Rdf_Pass.Histo1D(("q1_2_puDown", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass PileUp Down", 200, 0, 200), "jM_uncorr", "weight_Down")
        	q1_2_puDown = q1_2_puDown.Clone()
        	q1_2_puDown.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass PileUp Down")
        	q1_2_puDown.SetXTitle("Softdrop Mass")
        	p1_2_puDown.Add(q1_2_puDown)
		
		q3_puDown = Rdf_Pass.Histo1D(("q3_puDown", "Passing AllQQ >= 0.95 Jet pT PileUp Down", 100, 0, 1000), "jPt", "weight_Down")
		q3_puDown = q3_puDown.Clone()
		q3_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT")
		q3_puDown.SetXTitle("Jet pT")
		p3_puDown.Add(q3_puDown)
	
		q3_1_puDown = Rdf_Pass.Histo1D(("q3_1_puDown", "Thin Passing AllQQ >= 0.95 Jet pT PileUp Down", 400, 0, 2000), "jPt", "weight_Down")
		q3_1_puDown = q3_1_puDown.Clone()
		q3_1_puDown.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT PileUp Down")
		q3_1_puDown.SetXTitle("Jet pT")
		p3_1_puDown.Add(q3_1_puDown)
		
		u1_puDown = Rdf_Fail.Histo1D(("u1_puDown", "Failing AllQQ < 0.95 Softdrop Mass PileUp Down", 40, 0, 200), "jM", "weight_Down")
		u1_puDown = u1_puDown.Clone()
		u1_puDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Down")
		u1_puDown.SetXTitle("Softdrop Mass PileUp Down")
		f1_puDown.Add(u1_puDown)

	        u1_1_puDown = Rdf_Fail.Histo1D(("u1_1_puDown", "Failing AllQQ < 0.95 Softdrop Mass PileUp Down", 200, 0, 200), "jM", "weight_Down")
	        u1_1_puDown = u1_1_puDown.Clone()
	        u1_1_puDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Down")
	        u1_1_puDown.SetXTitle("Softdrop Mass")
	        f1_1_puDown.Add(u1_1_puDown)
	
	        u1_2_puDown = Rdf_Fail.Histo1D(("u1_2_puDown", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass PileUp Down", 200, 0, 200), "jM_uncorr", "weight_Down")
	        u1_2_puDown = u1_2_puDown.Clone()
	        u1_2_puDown.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass PileUp Down")
	        u1_2_puDown.SetXTitle("Softdrop Mass")
	        f1_2_puDown.Add(u1_2_puDown)

		u3_puDown = Rdf_Fail.Histo1D(("u3_puDown", "Failing AllQQ < 0.95 Jet pT PileUp Down", 100, 0, 1000), "jPt", "weight_Down")
		u3_puDown = u3_puDown.Clone()
		u3_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT PileUp Down")
		u3_puDown.SetXTitle("Jet pT")
		f3_puDown.Add(u3_puDown)
	
		u3_1_puDown = Rdf_Fail.Histo1D(("u3_1_puDown", "Thin Failing AllQQ < 0.95 Jet pT PileUp Down", 400, 0, 2000), "jPt", "weight_Down")
		u3_1_puDown = u3_1_puDown.Clone()
		u3_1_puDown.SetTitle("Thin Failing AllQQ < 0.95 Jet pT PileUp Down")
		u3_1_puDown.SetXTitle("Jet pT")
		f3_1_puDown.Add(u3_1_puDown)


		q1_jerUp = Rdf_Pass.Histo1D(("q1_jerUp", "Passing AllQQ >= 0.95 Softdrop Mass JER Up", 40, 0, 200), "jM_jerUp", "weight")
		q1_jerUp = q1_jerUp.Clone()
		q1_jerUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Up")
		q1_jerUp.SetXTitle("Softdrop Mass")
		p1_jerUp.Add(q1_jerUp)
	
	        q1_1_jerUp = Rdf_Pass.Histo1D(("q1_1_jerUp", "Thin Passing AllQQ >= 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_jerUp", "weight")
	        q1_1_jerUp = q1_1_jerUp.Clone()
	        q1_1_jerUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Up")
       		q1_1_jerUp.SetXTitle("Softdrop Mass")
        	p1_1_jerUp.Add(q1_1_jerUp)

        	q1_2_jerUp = Rdf_Pass.Histo1D(("q1_2_jerUp", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jerUp", "weight")
        	q1_2_jerUp = q1_2_jerUp.Clone()
        	q1_2_jerUp.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Up")
        	q1_2_jerUp.SetXTitle("Softdrop Mass")
        	p1_2_jerUp.Add(q1_2_jerUp)
		
		q3_jerUp = Rdf_Pass.Histo1D(("q3_jerUp", "Passing AllQQ >= 0.95 Jet pT JER Up", 100, 0, 1000), "jPt_jerUp", "weight")
		q3_jerUp = q3_jerUp.Clone()
		q3_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT")
		q3_jerUp.SetXTitle("Jet pT")
		p3_jerUp.Add(q3_jerUp)
	
		q3_1_jerUp = Rdf_Pass.Histo1D(("q3_1_jerUp", "Thin Passing AllQQ >= 0.95 Jet pT JER Up", 400, 0, 2000), "jPt_jerUp", "weight")
		q3_1_jerUp = q3_1_jerUp.Clone()
		q3_1_jerUp.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JER Up")
		q3_1_jerUp.SetXTitle("Jet pT")
		p3_1_jerUp.Add(q3_1_jerUp)
		
		u1_jerUp = Rdf_Fail.Histo1D(("u1_jerUp", "Failing AllQQ < 0.95 Softdrop Mass JER Up", 40, 0, 200), "jM_jerUp", "weight")
		u1_jerUp = u1_jerUp.Clone()
		u1_jerUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Up")
		u1_jerUp.SetXTitle("Softdrop Mass JER Up")
		f1_jerUp.Add(u1_jerUp)

	        u1_1_jerUp = Rdf_Fail.Histo1D(("u1_1_jerUp", "Failing AllQQ < 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_jerUp", "weight")
	        u1_1_jerUp = u1_1_jerUp.Clone()
	        u1_1_jerUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Up")
	        u1_1_jerUp.SetXTitle("Softdrop Mass")
	        f1_1_jerUp.Add(u1_1_jerUp)
	
	        u1_2_jerUp = Rdf_Fail.Histo1D(("u1_2_jerUp", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jerUp", "weight")
	        u1_2_jerUp = u1_2_jerUp.Clone()
	        u1_2_jerUp.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Up")
	        u1_2_jerUp.SetXTitle("Softdrop Mass")
	        f1_2_jerUp.Add(u1_2_jerUp)

		u3_jerUp = Rdf_Fail.Histo1D(("u3_jerUp", "Failing AllQQ < 0.95 Jet pT JER Up", 100, 0, 1000), "jPt_jerUp", "weight")
		u3_jerUp = u3_jerUp.Clone()
		u3_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT JER Up")
		u3_jerUp.SetXTitle("Jet pT")
		f3_jerUp.Add(u3_jerUp)
	
		u3_1_jerUp = Rdf_Fail.Histo1D(("u3_1_jerUp", "Thin Failing AllQQ < 0.95 Jet pT JER Up", 400, 0, 2000), "jPt_jerUp", "weight")
		u3_1_jerUp = u3_1_jerUp.Clone()
		u3_1_jerUp.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JER Up")
		u3_1_jerUp.SetXTitle("Jet pT")
		f3_1_jerUp.Add(u3_1_jerUp)


		q1_jerDown = Rdf_Pass.Histo1D(("q1_jerDown", "Passing AllQQ >= 0.95 Softdrop Mass JER Down", 40, 0, 200), "jM_jerDown", "weight")
		q1_jerDown = q1_jerDown.Clone()
		q1_jerDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Down")
		q1_jerDown.SetXTitle("Softdrop Mass")
		p1_jerDown.Add(q1_jerDown)
	
	        q1_1_jerDown = Rdf_Pass.Histo1D(("q1_1_jerDown", "Thin Passing AllQQ >= 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_jerDown", "weight")
	        q1_1_jerDown = q1_1_jerDown.Clone()
	        q1_1_jerDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Down")
       		q1_1_jerDown.SetXTitle("Softdrop Mass")
        	p1_1_jerDown.Add(q1_1_jerDown)

        	q1_2_jerDown = Rdf_Pass.Histo1D(("q1_2_jerDown", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jerDown", "weight")
        	q1_2_jerDown = q1_2_jerDown.Clone()
        	q1_2_jerDown.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Down")
        	q1_2_jerDown.SetXTitle("Softdrop Mass")
        	p1_2_jerDown.Add(q1_2_jerDown)
		
		q3_jerDown = Rdf_Pass.Histo1D(("q3_jerDown", "Passing AllQQ >= 0.95 Jet pT JER Down", 100, 0, 1000), "jPt_jerDown", "weight")
		q3_jerDown = q3_jerDown.Clone()
		q3_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT")
		q3_jerDown.SetXTitle("Jet pT")
		p3_jerDown.Add(q3_jerDown)
	
		q3_1_jerDown = Rdf_Pass.Histo1D(("q3_1_jerDown", "Thin Passing AllQQ >= 0.95 Jet pT JER Down", 400, 0, 2000), "jPt_jerDown", "weight")
		q3_1_jerDown = q3_1_jerDown.Clone()
		q3_1_jerDown.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JER Down")
		q3_1_jerDown.SetXTitle("Jet pT")
		p3_1_jerDown.Add(q3_1_jerDown)
		
		u1_jerDown = Rdf_Fail.Histo1D(("u1_jerDown", "Failing AllQQ < 0.95 Softdrop Mass JER Down", 40, 0, 200), "jM_jerDown", "weight")
		u1_jerDown = u1_jerDown.Clone()
		u1_jerDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Down")
		u1_jerDown.SetXTitle("Softdrop Mass JER Down")
		f1_jerDown.Add(u1_jerDown)

	        u1_1_jerDown = Rdf_Fail.Histo1D(("u1_1_jerDown", "Failing AllQQ < 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_jerDown", "weight")
	        u1_1_jerDown = u1_1_jerDown.Clone()
	        u1_1_jerDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Down")
	        u1_1_jerDown.SetXTitle("Softdrop Mass")
	        f1_1_jerDown.Add(u1_1_jerDown)
	
	        u1_2_jerDown = Rdf_Fail.Histo1D(("u1_2_jerDown", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jerDown", "weight")
	        u1_2_jerDown = u1_2_jerDown.Clone()
	        u1_2_jerDown.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Down")
	        u1_2_jerDown.SetXTitle("Softdrop Mass")
	        f1_2_jerDown.Add(u1_2_jerDown)

		u3_jerDown = Rdf_Fail.Histo1D(("u3_jerDown", "Failing AllQQ < 0.95 Jet pT JER Down", 100, 0, 1000), "jPt_jerDown", "weight")
		u3_jerDown = u3_jerDown.Clone()
		u3_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT JER Down")
		u3_jerDown.SetXTitle("Jet pT")
		f3_jerDown.Add(u3_jerDown)
	
		u3_1_jerDown = Rdf_Fail.Histo1D(("u3_1_jerDown", "Thin Failing AllQQ < 0.95 Jet pT JER Down", 400, 0, 2000), "jPt_jerDown", "weight")
		u3_1_jerDown = u3_1_jerDown.Clone()
		u3_1_jerDown.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JER Down")
		u3_1_jerDown.SetXTitle("Jet pT")
		f3_1_jerDown.Add(u3_1_jerDown)


		q1_jesUp = Rdf_Pass.Histo1D(("q1_jesUp", "Passing AllQQ >= 0.95 Softdrop Mass JER Up", 40, 0, 200), "jM_jesUp", "weight")
		q1_jesUp = q1_jesUp.Clone()
		q1_jesUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Up")
		q1_jesUp.SetXTitle("Softdrop Mass")
		p1_jesUp.Add(q1_jesUp)
	
	        q1_1_jesUp = Rdf_Pass.Histo1D(("q1_1_jesUp", "Thin Passing AllQQ >= 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_jesUp", "weight")
	        q1_1_jesUp = q1_1_jesUp.Clone()
	        q1_1_jesUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Up")
       		q1_1_jesUp.SetXTitle("Softdrop Mass")
        	p1_1_jesUp.Add(q1_1_jesUp)

        	q1_2_jesUp = Rdf_Pass.Histo1D(("q1_2_jesUp", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jesUp", "weight")
        	q1_2_jesUp = q1_2_jesUp.Clone()
        	q1_2_jesUp.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Up")
        	q1_2_jesUp.SetXTitle("Softdrop Mass")
        	p1_2_jesUp.Add(q1_2_jesUp)
		
		q3_jesUp = Rdf_Pass.Histo1D(("q3_jesUp", "Passing AllQQ >= 0.95 Jet pT JER Up", 100, 0, 1000), "jPt_jesUp", "weight")
		q3_jesUp = q3_jesUp.Clone()
		q3_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT")
		q3_jesUp.SetXTitle("Jet pT")
		p3_jesUp.Add(q3_jesUp)
	
		q3_1_jesUp = Rdf_Pass.Histo1D(("q3_1_jesUp", "Thin Passing AllQQ >= 0.95 Jet pT JER Up", 400, 0, 2000), "jPt_jesUp", "weight")
		q3_1_jesUp = q3_1_jesUp.Clone()
		q3_1_jesUp.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JER Up")
		q3_1_jesUp.SetXTitle("Jet pT")
		p3_1_jesUp.Add(q3_1_jesUp)
		
		u1_jesUp = Rdf_Fail.Histo1D(("u1_jesUp", "Failing AllQQ < 0.95 Softdrop Mass JER Up", 40, 0, 200), "jM_jesUp", "weight")
		u1_jesUp = u1_jesUp.Clone()
		u1_jesUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Up")
		u1_jesUp.SetXTitle("Softdrop Mass JER Up")
		f1_jesUp.Add(u1_jesUp)

	        u1_1_jesUp = Rdf_Fail.Histo1D(("u1_1_jesUp", "Failing AllQQ < 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_jesUp", "weight")
	        u1_1_jesUp = u1_1_jesUp.Clone()
	        u1_1_jesUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Up")
	        u1_1_jesUp.SetXTitle("Softdrop Mass")
	        f1_1_jesUp.Add(u1_1_jesUp)
	
	        u1_2_jesUp = Rdf_Fail.Histo1D(("u1_2_jesUp", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jesUp", "weight")
	        u1_2_jesUp = u1_2_jesUp.Clone()
	        u1_2_jesUp.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Up")
	        u1_2_jesUp.SetXTitle("Softdrop Mass")
	        f1_2_jesUp.Add(u1_2_jesUp)

		u3_jesUp = Rdf_Fail.Histo1D(("u3_jesUp", "Failing AllQQ < 0.95 Jet pT JER Up", 100, 0, 1000), "jPt_jesUp", "weight")
		u3_jesUp = u3_jesUp.Clone()
		u3_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT JER Up")
		u3_jesUp.SetXTitle("Jet pT")
		f3_jesUp.Add(u3_jesUp)
	
		u3_1_jesUp = Rdf_Fail.Histo1D(("u3_1_jesUp", "Thin Failing AllQQ < 0.95 Jet pT JER Up", 400, 0, 2000), "jPt_jesUp", "weight")
		u3_1_jesUp = u3_1_jesUp.Clone()
		u3_1_jesUp.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JER Up")
		u3_1_jesUp.SetXTitle("Jet pT")
		f3_1_jesUp.Add(u3_1_jesUp)


		q1_jesDown = Rdf_Pass.Histo1D(("q1_jesDown", "Passing AllQQ >= 0.95 Softdrop Mass JER Down", 40, 0, 200), "jM_jesDown", "weight")
		q1_jesDown = q1_jesDown.Clone()
		q1_jesDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Down")
		q1_jesDown.SetXTitle("Softdrop Mass")
		p1_jesDown.Add(q1_jesDown)
	
	        q1_1_jesDown = Rdf_Pass.Histo1D(("q1_1_jesDown", "Thin Passing AllQQ >= 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_jesDown", "weight")
	        q1_1_jesDown = q1_1_jesDown.Clone()
	        q1_1_jesDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Down")
       		q1_1_jesDown.SetXTitle("Softdrop Mass")
        	p1_1_jesDown.Add(q1_1_jesDown)

        	q1_2_jesDown = Rdf_Pass.Histo1D(("q1_2_jesDown", "Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jesDown", "weight")
        	q1_2_jesDown = q1_2_jesDown.Clone()
        	q1_2_jesDown.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Down")
        	q1_2_jesDown.SetXTitle("Softdrop Mass")
        	p1_2_jesDown.Add(q1_2_jesDown)
		
		q3_jesDown = Rdf_Pass.Histo1D(("q3_jesDown", "Passing AllQQ >= 0.95 Jet pT JER Down", 100, 0, 1000), "jPt_jesDown", "weight")
		q3_jesDown = q3_jesDown.Clone()
		q3_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT")
		q3_jesDown.SetXTitle("Jet pT")
		p3_jesDown.Add(q3_jesDown)
	
		q3_1_jesDown = Rdf_Pass.Histo1D(("q3_1_jesDown", "Thin Passing AllQQ >= 0.95 Jet pT JER Down", 400, 0, 2000), "jPt_jesDown", "weight")
		q3_1_jesDown = q3_1_jesDown.Clone()
		q3_1_jesDown.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JER Down")
		q3_1_jesDown.SetXTitle("Jet pT")
		p3_1_jesDown.Add(q3_1_jesDown)
		
		u1_jesDown = Rdf_Fail.Histo1D(("u1_jesDown", "Failing AllQQ < 0.95 Softdrop Mass JER Down", 40, 0, 200), "jM_jesDown", "weight")
		u1_jesDown = u1_jesDown.Clone()
		u1_jesDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Down")
		u1_jesDown.SetXTitle("Softdrop Mass JER Down")
		f1_jesDown.Add(u1_jesDown)

	        u1_1_jesDown = Rdf_Fail.Histo1D(("u1_1_jesDown", "Failing AllQQ < 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_jesDown", "weight")
	        u1_1_jesDown = u1_1_jesDown.Clone()
	        u1_1_jesDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Down")
	        u1_1_jesDown.SetXTitle("Softdrop Mass")
	        f1_1_jesDown.Add(u1_1_jesDown)
	
	        u1_2_jesDown = Rdf_Fail.Histo1D(("u1_2_jesDown", "Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jesDown", "weight")
	        u1_2_jesDown = u1_2_jesDown.Clone()
	        u1_2_jesDown.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Down")
	        u1_2_jesDown.SetXTitle("Softdrop Mass")
	        f1_2_jesDown.Add(u1_2_jesDown)

		u3_jesDown = Rdf_Fail.Histo1D(("u3_jesDown", "Failing AllQQ < 0.95 Jet pT JER Down", 100, 0, 1000), "jPt_jesDown", "weight")
		u3_jesDown = u3_jesDown.Clone()
		u3_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT JER Down")
		u3_jesDown.SetXTitle("Jet pT")
		f3_jesDown.Add(u3_jesDown)
	
		u3_1_jesDown = Rdf_Fail.Histo1D(("u3_1_jesDown", "Thin Failing AllQQ < 0.95 Jet pT JER Down", 400, 0, 2000), "jPt_jesDown", "weight")
		u3_1_jesDown = u3_1_jesDown.Clone()
		u3_1_jesDown.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JER Down")
		u3_1_jesDown.SetXTitle("Jet pT")
		f3_1_jesDown.Add(u3_1_jesDown)



		j41_w_puUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j41_w_puUp = j41_w_puUp.Clone()
	        h41_w_puUp.Add(j41_w_puUp)

	        j42_w_puUp = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j42_w_puUp = j42_w_puUp.Clone()
	        h42_w_puUp.Add(j42_w_puUp)

	        j43_w_puUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide8_wide_puUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j43_w_puUp = j43_w_puUp.Clone()
	        h43_w_puUp.Add(j43_w_puUp)

		j41_w_puDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Down")
	        j41_w_puDown = j41_w_puDown.Clone()
	        h41_w_puDown.Add(j41_w_puDown)

	        j42_w_puDown = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Down")
	        j42_w_puDown = j42_w_puDown.Clone()
	        h42_w_puDown.Add(j42_w_puDown)

	        j43_w_puDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide8_wide_puDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Down")
	        j43_w_puDown = j43_w_puDown.Clone()
	        h43_w_puDown.Add(j43_w_puDown)


		j41_w_jerUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200), "jPt_jerUp", "jM_jerUp", "weight")
	        j41_w_jerUp = j41_w_jerUp.Clone()
	        h41_w_jerUp.Add(j41_w_jerUp)

	        j42_w_jerUp = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200), "jPt_jerUp", "jM_jerUp", "weight")
	        j42_w_jerUp = j42_w_jerUp.Clone()
	        h42_w_jerUp.Add(j42_w_jerUp)

	        j43_w_jerUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide8_wide_jerUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200), "jPt_jerUp", "jM_jerUp", "weight")
	        j43_w_jerUp = j43_w_jerUp.Clone()
	        h43_w_jerUp.Add(j43_w_jerUp)

		j41_w_jerDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200), "jPt_jerDown", "jM_jerDown", "weight")
	        j41_w_jerDown = j41_w_jerDown.Clone()
	        h41_w_jerDown.Add(j41_w_jerDown)

	        j42_w_jerDown = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200), "jPt_jerDown", "jM_jerDown", "weight")
	        j42_w_jerDown = j42_w_jerDown.Clone()
	        h42_w_jerDown.Add(j42_w_jerDown)

	        j43_w_jerDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide8_wide_jerDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200), "jPt_jerDown", "jM_jerDown", "weight")
	        j43_w_jerDown = j43_w_jerDown.Clone()
	        h43_w_jerDown.Add(j43_w_jerDown)
		
		j41_w_jesUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200), "jPt_jesUp", "jM_jesUp", "weight")
	        j41_w_jesUp = j41_w_jesUp.Clone()
	        h41_w_jesUp.Add(j41_w_jesUp)

	        j42_w_jesUp = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200), "jPt_jesUp", "jM_jesUp", "weight")
	        j42_w_jesUp = j42_w_jesUp.Clone()
	        h42_w_jesUp.Add(j42_w_jesUp)

	        j43_w_jesUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide8_wide_jesUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200), "jPt_jesUp", "jM_jesUp", "weight")
	        j43_w_jesUp = j43_w_jesUp.Clone()
	        h43_w_jesUp.Add(j43_w_jesUp)

		j41_w_jesDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide8_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200), "jPt_jesDown", "jM_jesDown", "weight")
	        j41_w_jesDown = j41_w_jesDown.Clone()
	        h41_w_jesDown.Add(j41_w_jesDown)

	        j42_w_jesDown = Rdf_Final.Histo2D(("pt_soft_tot_wide8_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200), "jPt_jesDown", "jM_jesDown", "weight")
	        j42_w_jesDown = j42_w_jesDown.Clone()
	        h42_w_jesDown.Add(j42_w_jesDown)

	        j43_w_jesDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide8_wide_jesDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200), "jPt_jesDown", "jM_jesDown", "weight")
	        j43_w_jesDown = j43_w_jesDown.Clone()
	        h43_w_jesDown.Add(j43_w_jesDown)

		# New 2018 pT Bins
		j59_w_puUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j59_w_puUp = j59_w_puUp.Clone()
	        h59_w_puUp.Add(j59_w_puUp)

	        j60_w_puUp = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j60_w_puUp = j60_w_puUp.Clone()
	        h60_w_puUp.Add(j60_w_puUp)

	        j61_w_puUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide12_wide_puUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j61_w_puUp = j61_w_puUp.Clone()
	        h61_w_puUp.Add(j61_w_puUp)
		
		j62_w_puUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j62_w_puUp = j62_w_puUp.Clone()
	        h62_w_puUp.Add(j62_w_puUp)

	        j63_w_puUp = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j63_w_puUp = j63_w_puUp.Clone()
	        h63_w_puUp.Add(j63_w_puUp)

	        j64_w_puUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide13_wide_puUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j64_w_puUp = j64_w_puUp.Clone()
	        h64_w_puUp.Add(j64_w_puUp)
	
		j65_w_puUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j65_w_puUp = j65_w_puUp.Clone()
	        h65_w_puUp.Add(j65_w_puUp)

	        j66_w_puUp = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j66_w_puUp = j66_w_puUp.Clone()
	        h66_w_puUp.Add(j66_w_puUp)

	        j67_w_puUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide14_wide_puUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j67_w_puUp = j67_w_puUp.Clone()
	        h67_w_puUp.Add(j67_w_puUp)
		
		j68_w_puUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide_puUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j68_w_puUp = j68_w_puUp.Clone()
	        h68_w_puUp.Add(j68_w_puUp)

	        j69_w_puUp = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide_puUp", "Total Jet pT vs. Softdrop Mass PileUp Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j69_w_puUp = j69_w_puUp.Clone()
	        h69_w_puUp.Add(j69_w_puUp)

	        j70_w_puUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide15_wide_puUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j70_w_puUp = j70_w_puUp.Clone()
	        h70_w_puUp.Add(j70_w_puUp)

		j59_w_puDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j59_w_puDown = j59_w_puDown.Clone()
	        h59_w_puDown.Add(j59_w_puDown)

	        j60_w_puDown = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j60_w_puDown = j60_w_puDown.Clone()
	        h60_w_puDown.Add(j60_w_puDown)

	        j61_w_puDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide12_wide_puDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j61_w_puDown = j61_w_puDown.Clone()
	        h61_w_puDown.Add(j61_w_puDown)
		
		j62_w_puDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j62_w_puDown = j62_w_puDown.Clone()
	        h62_w_puDown.Add(j62_w_puDown)

	        j63_w_puDown = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j63_w_puDown = j63_w_puDown.Clone()
	        h63_w_puDown.Add(j63_w_puDown)

	        j64_w_puDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide13_wide_puDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j64_w_puDown = j64_w_puDown.Clone()
	        h64_w_puDown.Add(j64_w_puDown)
	
		j65_w_puDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j65_w_puDown = j65_w_puDown.Clone()
	        h65_w_puDown.Add(j65_w_puDown)

	        j66_w_puDown = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j66_w_puDown = j66_w_puDown.Clone()
	        h66_w_puDown.Add(j66_w_puDown)

	        j67_w_puDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide14_wide_puDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j67_w_puDown = j67_w_puDown.Clone()
	        h67_w_puDown.Add(j67_w_puDown)
		
		j68_w_puDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide_puDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j68_w_puDown = j68_w_puDown.Clone()
	        h68_w_puDown.Add(j68_w_puDown)

	        j69_w_puDown = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide_puDown", "Total Jet pT vs. Softdrop Mass PileUp Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j69_w_puDown = j69_w_puDown.Clone()
	        h69_w_puDown.Add(j69_w_puDown)

	        j70_w_puDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide15_wide_puDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j70_w_puDown = j70_w_puDown.Clone()
	        h70_w_puDown.Add(j70_w_puDown)


		j59_w_jerUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j59_w_jerUp = j59_w_jerUp.Clone()
	        h59_w_jerUp.Add(j59_w_jerUp)

	        j60_w_jerUp = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j60_w_jerUp = j60_w_jerUp.Clone()
	        h60_w_jerUp.Add(j60_w_jerUp)

	        j61_w_jerUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide12_wide_jerUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j61_w_jerUp = j61_w_jerUp.Clone()
	        h61_w_jerUp.Add(j61_w_jerUp)
		
		j62_w_jerUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j62_w_jerUp = j62_w_jerUp.Clone()
	        h62_w_jerUp.Add(j62_w_jerUp)

	        j63_w_jerUp = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j63_w_jerUp = j63_w_jerUp.Clone()
	        h63_w_jerUp.Add(j63_w_jerUp)

	        j64_w_jerUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide13_wide_jerUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j64_w_jerUp = j64_w_jerUp.Clone()
	        h64_w_jerUp.Add(j64_w_jerUp)
	
		j65_w_jerUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j65_w_jerUp = j65_w_jerUp.Clone()
	        h65_w_jerUp.Add(j65_w_jerUp)

	        j66_w_jerUp = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j66_w_jerUp = j66_w_jerUp.Clone()
	        h66_w_jerUp.Add(j66_w_jerUp)

	        j67_w_jerUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide14_wide_jerUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j67_w_jerUp = j67_w_jerUp.Clone()
	        h67_w_jerUp.Add(j67_w_jerUp)
		
		j68_w_jerUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide_jerUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j68_w_jerUp = j68_w_jerUp.Clone()
	        h68_w_jerUp.Add(j68_w_jerUp)

	        j69_w_jerUp = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide_jerUp", "Total Jet pT vs. Softdrop Mass JER Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j69_w_jerUp = j69_w_jerUp.Clone()
	        h69_w_jerUp.Add(j69_w_jerUp)

	        j70_w_jerUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide15_wide_jerUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j70_w_jerUp = j70_w_jerUp.Clone()
	        h70_w_jerUp.Add(j70_w_jerUp)

		j59_w_jerDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j59_w_jerDown = j59_w_jerDown.Clone()
	        h59_w_jerDown.Add(j59_w_jerDown)

	        j60_w_jerDown = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j60_w_jerDown = j60_w_jerDown.Clone()
	        h60_w_jerDown.Add(j60_w_jerDown)

	        j61_w_jerDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide12_wide_jerDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j61_w_jerDown = j61_w_jerDown.Clone()
	        h61_w_jerDown.Add(j61_w_jerDown)
		
		j62_w_jerDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j62_w_jerDown = j62_w_jerDown.Clone()
	        h62_w_jerDown.Add(j62_w_jerDown)

	        j63_w_jerDown = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j63_w_jerDown = j63_w_jerDown.Clone()
	        h63_w_jerDown.Add(j63_w_jerDown)

	        j64_w_jerDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide13_wide_jerDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j64_w_jerDown = j64_w_jerDown.Clone()
	        h64_w_jerDown.Add(j64_w_jerDown)
	
		j65_w_jerDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j65_w_jerDown = j65_w_jerDown.Clone()
	        h65_w_jerDown.Add(j65_w_jerDown)

	        j66_w_jerDown = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j66_w_jerDown = j66_w_jerDown.Clone()
	        h66_w_jerDown.Add(j66_w_jerDown)

	        j67_w_jerDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide14_wide_jerDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j67_w_jerDown = j67_w_jerDown.Clone()
	        h67_w_jerDown.Add(j67_w_jerDown)
		
		j68_w_jerDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide_jerDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j68_w_jerDown = j68_w_jerDown.Clone()
	        h68_w_jerDown.Add(j68_w_jerDown)

	        j69_w_jerDown = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide_jerDown", "Total Jet pT vs. Softdrop Mass JER Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j69_w_jerDown = j69_w_jerDown.Clone()
	        h69_w_jerDown.Add(j69_w_jerDown)

	        j70_w_jerDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide15_wide_jerDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j70_w_jerDown = j70_w_jerDown.Clone()
	        h70_w_jerDown.Add(j70_w_jerDown)

		j59_w_jesUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j59_w_jesUp = j59_w_jesUp.Clone()
	        h59_w_jesUp.Add(j59_w_jesUp)

	        j60_w_jesUp = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j60_w_jesUp = j60_w_jesUp.Clone()
	        h60_w_jesUp.Add(j60_w_jesUp)

	        j61_w_jesUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide12_wide_jesUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j61_w_jesUp = j61_w_jesUp.Clone()
	        h61_w_jesUp.Add(j61_w_jesUp)
		
		j62_w_jesUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j62_w_jesUp = j62_w_jesUp.Clone()
	        h62_w_jesUp.Add(j62_w_jesUp)

	        j63_w_jesUp = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j63_w_jesUp = j63_w_jesUp.Clone()
	        h63_w_jesUp.Add(j63_w_jesUp)

	        j64_w_jesUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide13_wide_jesUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j64_w_jesUp = j64_w_jesUp.Clone()
	        h64_w_jesUp.Add(j64_w_jesUp)
	
		j65_w_jesUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j65_w_jesUp = j65_w_jesUp.Clone()
	        h65_w_jesUp.Add(j65_w_jesUp)

	        j66_w_jesUp = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j66_w_jesUp = j66_w_jesUp.Clone()
	        h66_w_jesUp.Add(j66_w_jesUp)

	        j67_w_jesUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide14_wide_jesUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j67_w_jesUp = j67_w_jesUp.Clone()
	        h67_w_jesUp.Add(j67_w_jesUp)
		
		j68_w_jesUp = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide_jesUp", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j68_w_jesUp = j68_w_jesUp.Clone()
	        h68_w_jesUp.Add(j68_w_jesUp)

	        j69_w_jesUp = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide_jesUp", "Total Jet pT vs. Softdrop Mass JES Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j69_w_jesUp = j69_w_jesUp.Clone()
	        h69_w_jesUp.Add(j69_w_jesUp)

	        j70_w_jesUp = Rdf_Fail.Histo2D(("pt_soft_pass_wide15_wide_jesUp", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j70_w_jesUp = j70_w_jesUp.Clone()
	        h70_w_jesUp.Add(j70_w_jesUp)

		j59_w_jesDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide12_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j59_w_jesDown = j59_w_jesDown.Clone()
	        h59_w_jesDown.Add(j59_w_jesDown)

	        j60_w_jesDown = Rdf_Final.Histo2D(("pt_soft_tot_wide12_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j60_w_jesDown = j60_w_jesDown.Clone()
	        h60_w_jesDown.Add(j60_w_jesDown)

	        j61_w_jesDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide12_wide_jesDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins12, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j61_w_jesDown = j61_w_jesDown.Clone()
	        h61_w_jesDown.Add(j61_w_jesDown)
		
		j62_w_jesDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide13_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j62_w_jesDown = j62_w_jesDown.Clone()
	        h62_w_jesDown.Add(j62_w_jesDown)

	        j63_w_jesDown = Rdf_Final.Histo2D(("pt_soft_tot_wide13_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j63_w_jesDown = j63_w_jesDown.Clone()
	        h63_w_jesDown.Add(j63_w_jesDown)

	        j64_w_jesDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide13_wide_jesDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins13, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j64_w_jesDown = j64_w_jesDown.Clone()
	        h64_w_jesDown.Add(j64_w_jesDown)
	
		j65_w_jesDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide14_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j65_w_jesDown = j65_w_jesDown.Clone()
	        h65_w_jesDown.Add(j65_w_jesDown)

	        j66_w_jesDown = Rdf_Final.Histo2D(("pt_soft_tot_wide14_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j66_w_jesDown = j66_w_jesDown.Clone()
	        h66_w_jesDown.Add(j66_w_jesDown)

	        j67_w_jesDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide14_wide_jesDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down", 8, widebins14, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j67_w_jesDown = j67_w_jesDown.Clone()
	        h67_w_jesDown.Add(j67_w_jesDown)
		
		j68_w_jesDown = Rdf_Pass.Histo2D(("pt_soft_pass_wide15_wide_jesDown", "Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j68_w_jesDown = j68_w_jesDown.Clone()
	        h68_w_jesDown.Add(j68_w_jesDown)

	        j69_w_jesDown = Rdf_Final.Histo2D(("pt_soft_tot_wide15_wide_jesDown", "Total Jet pT vs. Softdrop Mass JES Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j69_w_jesDown = j69_w_jesDown.Clone()
	        h69_w_jesDown.Add(j69_w_jesDown)

	        j70_w_jesDown = Rdf_Fail.Histo2D(("pt_soft_pass_wide15_wide_jesDown", "Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down", 7, widebins15, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j70_w_jesDown = j70_w_jesDown.Clone()
	        h70_w_jesDown.Add(j70_w_jesDown)




		# Retrain
		q1_puUp_r = Rdf_Pass_r.Histo1D(("q1_puUp_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up", 40, 0, 200), "jM", "weight_Up")
		q1_puUp_r = q1_puUp_r.Clone()
		q1_puUp.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up")
		q1_puUp.SetXTitle("Softdrop Mass")
		p1_puUp_r.Add(q1_puUp_r)
	
	        q1_1_puUp_r = Rdf_Pass_r.Histo1D(("q1_1_puUp_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up", 200, 0, 200), "jM", "weight_Up")
	        q1_1_puUp_r = q1_1_puUp_r.Clone()
	        q1_1_puUp.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up")
       		q1_1_puUp.SetXTitle("Softdrop Mass")
        	p1_1_puUp_r.Add(q1_1_puUp_r)

        	q1_2_puUp_r = Rdf_Pass_r.Histo1D(("q1_2_puUp_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up", 200, 0, 200), "jM_uncorr", "weight_Up")
        	q1_2_puUp_r = q1_2_puUp_r.Clone()
        	q1_2_puUp.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up")
        	q1_2_puUp.SetXTitle("Softdrop Mass")
        	p1_2_puUp_r.Add(q1_2_puUp_r)
		
		q3_puUp_r = Rdf_Pass_r.Histo1D(("q3_puUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT PileUp Up", 100, 0, 1000), "jPt", "weight_Up")
		q3_puUp_r = q3_puUp_r.Clone()
		q3_puUp.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
		q3_puUp.SetXTitle("Jet pT")
		p3_puUp_r.Add(q3_puUp_r)
	
		q3_1_puUp_r = Rdf_Pass_r.Histo1D(("q3_1_puUp_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Up", 400, 0, 2000), "jPt", "weight_Up")
		q3_1_puUp_r = q3_1_puUp_r.Clone()
		q3_1_puUp.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Up")
		q3_1_puUp.SetXTitle("Jet pT")
		p3_1_puUp_r.Add(q3_1_puUp_r)
		
		u1_puUp_r = Rdf_Fail_r.Histo1D(("u1_puUp_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up", 40, 0, 200), "jM", "weight_Up")
		u1_puUp_r = u1_puUp_r.Clone()
		u1_puUp.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up")
		u1_puUp.SetXTitle("Softdrop Mass PileUp Up")
		f1_puUp_r.Add(u1_puUp_r)

	        u1_1_puUp_r = Rdf_Fail_r.Histo1D(("u1_1_puUp_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up", 200, 0, 200), "jM", "weight_Up")
	        u1_1_puUp_r = u1_1_puUp_r.Clone()
	        u1_1_puUp.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up")
	        u1_1_puUp.SetXTitle("Softdrop Mass")
	        f1_1_puUp_r.Add(u1_1_puUp_r)
	
	        u1_2_puUp_r = Rdf_Fail_r.Histo1D(("u1_2_puUp_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up", 200, 0, 200), "jM_uncorr", "weight_Up")
	        u1_2_puUp_r = u1_2_puUp_r.Clone()
	        u1_2_puUp.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up")
	        u1_2_puUp.SetXTitle("Softdrop Mass")
	        f1_2_puUp_r.Add(u1_2_puUp_r)

		u3_puUp_r = Rdf_Fail_r.Histo1D(("u3_puUp_r", "Failing Retrain AllQQ < 0.15 Jet pT PileUp Up", 100, 0, 1000), "jPt", "weight_Up")
		u3_puUp_r = u3_puUp_r.Clone()
		u3_puUp.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT PileUp Up")
		u3_puUp.SetXTitle("Jet pT")
		f3_puUp_r.Add(u3_puUp_r)
	
		u3_1_puUp_r = Rdf_Fail_r.Histo1D(("u3_1_puUp_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Up", 400, 0, 2000), "jPt", "weight_Up")
		u3_1_puUp_r = u3_1_puUp_r.Clone()
		u3_1_puUp.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Up")
		u3_1_puUp.SetXTitle("Jet pT")
		f3_1_puUp_r.Add(u3_1_puUp_r)


		q1_puDown_r = Rdf_Pass_r.Histo1D(("q1_puDown_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down", 40, 0, 200), "jM", "weight_Down")
		q1_puDown_r = q1_puDown_r.Clone()
		q1_puDown.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down")
		q1_puDown.SetXTitle("Softdrop Mass")
		p1_puDown_r.Add(q1_puDown_r)
	
	        q1_1_puDown_r = Rdf_Pass_r.Histo1D(("q1_1_puDown_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down", 200, 0, 200), "jM", "weight_Down")
	        q1_1_puDown_r = q1_1_puDown_r.Clone()
	        q1_1_puDown.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down")
       		q1_1_puDown.SetXTitle("Softdrop Mass")
        	p1_1_puDown_r.Add(q1_1_puDown_r)

        	q1_2_puDown_r = Rdf_Pass_r.Histo1D(("q1_2_puDown_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down", 200, 0, 200), "jM_uncorr", "weight_Down")
        	q1_2_puDown_r = q1_2_puDown_r.Clone()
        	q1_2_puDown.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down")
        	q1_2_puDown.SetXTitle("Softdrop Mass")
        	p1_2_puDown_r.Add(q1_2_puDown_r)
		
		q3_puDown_r = Rdf_Pass_r.Histo1D(("q3_puDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT PileUp Down", 100, 0, 1000), "jPt", "weight_Down")
		q3_puDown_r = q3_puDown_r.Clone()
		q3_puDown.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
		q3_puDown.SetXTitle("Jet pT")
		p3_puDown_r.Add(q3_puDown_r)
	
		q3_1_puDown_r = Rdf_Pass_r.Histo1D(("q3_1_puDown_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Down", 400, 0, 2000), "jPt", "weight_Down")
		q3_1_puDown_r = q3_1_puDown_r.Clone()
		q3_1_puDown.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Down")
		q3_1_puDown.SetXTitle("Jet pT")
		p3_1_puDown_r.Add(q3_1_puDown_r)
		
		u1_puDown_r = Rdf_Fail_r.Histo1D(("u1_puDown_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down", 40, 0, 200), "jM", "weight_Down")
		u1_puDown_r = u1_puDown_r.Clone()
		u1_puDown.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down")
		u1_puDown.SetXTitle("Softdrop Mass PileUp Down")
		f1_puDown_r.Add(u1_puDown_r)

	        u1_1_puDown_r = Rdf_Fail_r.Histo1D(("u1_1_puDown_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down", 200, 0, 200), "jM", "weight_Down")
	        u1_1_puDown_r = u1_1_puDown_r.Clone()
	        u1_1_puDown.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down")
	        u1_1_puDown.SetXTitle("Softdrop Mass")
	        f1_1_puDown_r.Add(u1_1_puDown_r)
	
	        u1_2_puDown_r = Rdf_Fail_r.Histo1D(("u1_2_puDown_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down", 200, 0, 200), "jM_uncorr", "weight_Down")
	        u1_2_puDown_r = u1_2_puDown_r.Clone()
	        u1_2_puDown.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down")
	        u1_2_puDown.SetXTitle("Softdrop Mass")
	        f1_2_puDown_r.Add(u1_2_puDown_r)

		u3_puDown_r = Rdf_Fail_r.Histo1D(("u3_puDown_r", "Failing Retrain AllQQ < 0.15 Jet pT PileUp Down", 100, 0, 1000), "jPt", "weight_Down")
		u3_puDown_r = u3_puDown_r.Clone()
		u3_puDown.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT PileUp Down")
		u3_puDown.SetXTitle("Jet pT")
		f3_puDown_r.Add(u3_puDown_r)
	
		u3_1_puDown_r = Rdf_Fail_r.Histo1D(("u3_1_puDown_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Down", 400, 0, 2000), "jPt", "weight_Down")
		u3_1_puDown_r = u3_1_puDown_r.Clone()
		u3_1_puDown.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Down")
		u3_1_puDown.SetXTitle("Jet pT")
		f3_1_puDown_r.Add(u3_1_puDown_r)


		q1_jerUp_r = Rdf_Pass_r.Histo1D(("q1_jerUp_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up", 40, 0, 200), "jM_jerUp", "weight")
		q1_jerUp_r = q1_jerUp_r.Clone()
		q1_jerUp.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
		q1_jerUp.SetXTitle("Softdrop Mass")
		p1_jerUp_r.Add(q1_jerUp_r)
	
	        q1_1_jerUp_r = Rdf_Pass_r.Histo1D(("q1_1_jerUp_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_jerUp", "weight")
	        q1_1_jerUp_r = q1_1_jerUp_r.Clone()
	        q1_1_jerUp.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
       		q1_1_jerUp.SetXTitle("Softdrop Mass")
        	p1_1_jerUp_r.Add(q1_1_jerUp_r)

        	q1_2_jerUp_r = Rdf_Pass_r.Histo1D(("q1_2_jerUp_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jerUp", "weight")
        	q1_2_jerUp_r = q1_2_jerUp_r.Clone()
        	q1_2_jerUp.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
        	q1_2_jerUp.SetXTitle("Softdrop Mass")
        	p1_2_jerUp_r.Add(q1_2_jerUp_r)
		
		q3_jerUp_r = Rdf_Pass_r.Histo1D(("q3_jerUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT JER Up", 100, 0, 1000), "jPt_jerUp", "weight")
		q3_jerUp_r = q3_jerUp_r.Clone()
		q3_jerUp.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
		q3_jerUp.SetXTitle("Jet pT")
		p3_jerUp_r.Add(q3_jerUp_r)
	
		q3_1_jerUp_r = Rdf_Pass_r.Histo1D(("q3_1_jerUp_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Up", 400, 0, 2000), "jPt_jerUp", "weight")
		q3_1_jerUp_r = q3_1_jerUp_r.Clone()
		q3_1_jerUp.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Up")
		q3_1_jerUp.SetXTitle("Jet pT")
		p3_1_jerUp_r.Add(q3_1_jerUp_r)
		
		u1_jerUp_r = Rdf_Fail_r.Histo1D(("u1_jerUp_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up", 40, 0, 200), "jM_jerUp", "weight")
		u1_jerUp_r = u1_jerUp_r.Clone()
		u1_jerUp.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
		u1_jerUp.SetXTitle("Softdrop Mass JER Up")
		f1_jerUp_r.Add(u1_jerUp_r)

	        u1_1_jerUp_r = Rdf_Fail_r.Histo1D(("u1_1_jerUp_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_jerUp", "weight")
	        u1_1_jerUp_r = u1_1_jerUp_r.Clone()
	        u1_1_jerUp.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
	        u1_1_jerUp.SetXTitle("Softdrop Mass")
	        f1_1_jerUp_r.Add(u1_1_jerUp_r)
	
	        u1_2_jerUp_r = Rdf_Fail_r.Histo1D(("u1_2_jerUp_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jerUp", "weight")
	        u1_2_jerUp_r = u1_2_jerUp_r.Clone()
	        u1_2_jerUp.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
	        u1_2_jerUp.SetXTitle("Softdrop Mass")
	        f1_2_jerUp_r.Add(u1_2_jerUp_r)

		u3_jerUp_r = Rdf_Fail_r.Histo1D(("u3_jerUp_r", "Failing Retrain AllQQ < 0.15 Jet pT JER Up", 100, 0, 1000), "jPt_jerUp", "weight")
		u3_jerUp_r = u3_jerUp_r.Clone()
		u3_jerUp.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JER Up")
		u3_jerUp.SetXTitle("Jet pT")
		f3_jerUp_r.Add(u3_jerUp_r)
	
		u3_1_jerUp_r = Rdf_Fail_r.Histo1D(("u3_1_jerUp_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JER Up", 400, 0, 2000), "jPt_jerUp", "weight")
		u3_1_jerUp_r = u3_1_jerUp_r.Clone()
		u3_1_jerUp.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JER Up")
		u3_1_jerUp.SetXTitle("Jet pT")
		f3_1_jerUp_r.Add(u3_1_jerUp_r)


		q1_jerDown_r = Rdf_Pass_r.Histo1D(("q1_jerDown_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down", 40, 0, 200), "jM_jerDown", "weight")
		q1_jerDown_r = q1_jerDown_r.Clone()
		q1_jerDown.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
		q1_jerDown.SetXTitle("Softdrop Mass")
		p1_jerDown_r.Add(q1_jerDown_r)
	
	        q1_1_jerDown_r = Rdf_Pass_r.Histo1D(("q1_1_jerDown_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_jerDown", "weight")
	        q1_1_jerDown_r = q1_1_jerDown_r.Clone()
	        q1_1_jerDown.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
       		q1_1_jerDown.SetXTitle("Softdrop Mass")
        	p1_1_jerDown_r.Add(q1_1_jerDown_r)

        	q1_2_jerDown_r = Rdf_Pass_r.Histo1D(("q1_2_jerDown_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jerDown", "weight")
        	q1_2_jerDown_r = q1_2_jerDown_r.Clone()
        	q1_2_jerDown.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
        	q1_2_jerDown.SetXTitle("Softdrop Mass")
        	p1_2_jerDown_r.Add(q1_2_jerDown_r)
		
		q3_jerDown_r = Rdf_Pass_r.Histo1D(("q3_jerDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT JER Down", 100, 0, 1000), "jPt_jerDown", "weight")
		q3_jerDown_r = q3_jerDown_r.Clone()
		q3_jerDown.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
		q3_jerDown.SetXTitle("Jet pT")
		p3_jerDown_r.Add(q3_jerDown_r)
	
		q3_1_jerDown_r = Rdf_Pass_r.Histo1D(("q3_1_jerDown_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Down", 400, 0, 2000), "jPt_jerDown", "weight")
		q3_1_jerDown_r = q3_1_jerDown_r.Clone()
		q3_1_jerDown.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Down")
		q3_1_jerDown.SetXTitle("Jet pT")
		p3_1_jerDown_r.Add(q3_1_jerDown_r)
		
		u1_jerDown_r = Rdf_Fail_r.Histo1D(("u1_jerDown_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down", 40, 0, 200), "jM_jerDown", "weight")
		u1_jerDown_r = u1_jerDown_r.Clone()
		u1_jerDown.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
		u1_jerDown.SetXTitle("Softdrop Mass JER Down")
		f1_jerDown_r.Add(u1_jerDown_r)

	        u1_1_jerDown_r = Rdf_Fail_r.Histo1D(("u1_1_jerDown_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_jerDown", "weight")
	        u1_1_jerDown_r = u1_1_jerDown_r.Clone()
	        u1_1_jerDown.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
	        u1_1_jerDown.SetXTitle("Softdrop Mass")
	        f1_1_jerDown_r.Add(u1_1_jerDown_r)
	
	        u1_2_jerDown_r = Rdf_Fail_r.Histo1D(("u1_2_jerDown_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jerDown", "weight")
	        u1_2_jerDown_r = u1_2_jerDown_r.Clone()
	        u1_2_jerDown.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
	        u1_2_jerDown.SetXTitle("Softdrop Mass")
	        f1_2_jerDown_r.Add(u1_2_jerDown_r)

		u3_jerDown_r = Rdf_Fail_r.Histo1D(("u3_jerDown_r", "Failing Retrain AllQQ < 0.15 Jet pT JER Down", 100, 0, 1000), "jPt_jerDown", "weight")
		u3_jerDown_r = u3_jerDown_r.Clone()
		u3_jerDown.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JER Down")
		u3_jerDown.SetXTitle("Jet pT")
		f3_jerDown_r.Add(u3_jerDown_r)
	
		u3_1_jerDown_r = Rdf_Fail_r.Histo1D(("u3_1_jerDown_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JER Down", 400, 0, 2000), "jPt_jerDown", "weight")
		u3_1_jerDown_r = u3_1_jerDown_r.Clone()
		u3_1_jerDown.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JER Down")
		u3_1_jerDown.SetXTitle("Jet pT")
		f3_1_jerDown_r.Add(u3_1_jerDown_r)


		q1_jesUp_r = Rdf_Pass_r.Histo1D(("q1_jesUp_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up", 40, 0, 200), "jM_jesUp", "weight")
		q1_jesUp_r = q1_jesUp_r.Clone()
		q1_jesUp.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
		q1_jesUp.SetXTitle("Softdrop Mass")
		p1_jesUp_r.Add(q1_jesUp_r)
	
	        q1_1_jesUp_r = Rdf_Pass_r.Histo1D(("q1_1_jesUp_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_jesUp", "weight")
	        q1_1_jesUp_r = q1_1_jesUp_r.Clone()
	        q1_1_jesUp.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
       		q1_1_jesUp.SetXTitle("Softdrop Mass")
        	p1_1_jesUp_r.Add(q1_1_jesUp_r)

        	q1_2_jesUp_r = Rdf_Pass_r.Histo1D(("q1_2_jesUp_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jesUp", "weight")
        	q1_2_jesUp_r = q1_2_jesUp_r.Clone()
        	q1_2_jesUp.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
        	q1_2_jesUp.SetXTitle("Softdrop Mass")
        	p1_2_jesUp_r.Add(q1_2_jesUp_r)
		
		q3_jesUp_r = Rdf_Pass_r.Histo1D(("q3_jesUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT JER Up", 100, 0, 1000), "jPt_jesUp", "weight")
		q3_jesUp_r = q3_jesUp_r.Clone()
		q3_jesUp.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
		q3_jesUp.SetXTitle("Jet pT")
		p3_jesUp_r.Add(q3_jesUp_r)
	
		q3_1_jesUp_r = Rdf_Pass_r.Histo1D(("q3_1_jesUp_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Up", 400, 0, 2000), "jPt_jesUp", "weight")
		q3_1_jesUp_r = q3_1_jesUp_r.Clone()
		q3_1_jesUp.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Up")
		q3_1_jesUp.SetXTitle("Jet pT")
		p3_1_jesUp_r.Add(q3_1_jesUp_r)
		
		u1_jesUp_r = Rdf_Fail_r.Histo1D(("u1_jesUp_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up", 40, 0, 200), "jM_jesUp", "weight")
		u1_jesUp_r = u1_jesUp_r.Clone()
		u1_jesUp.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
		u1_jesUp.SetXTitle("Softdrop Mass JER Up")
		f1_jesUp_r.Add(u1_jesUp_r)

	        u1_1_jesUp_r = Rdf_Fail_r.Histo1D(("u1_1_jesUp_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_jesUp", "weight")
	        u1_1_jesUp_r = u1_1_jesUp_r.Clone()
	        u1_1_jesUp.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
	        u1_1_jesUp.SetXTitle("Softdrop Mass")
	        f1_1_jesUp_r.Add(u1_1_jesUp_r)
	
	        u1_2_jesUp_r = Rdf_Fail_r.Histo1D(("u1_2_jesUp_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up", 200, 0, 200), "jM_uncorr_jesUp", "weight")
	        u1_2_jesUp_r = u1_2_jesUp_r.Clone()
	        u1_2_jesUp.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
	        u1_2_jesUp.SetXTitle("Softdrop Mass")
	        f1_2_jesUp_r.Add(u1_2_jesUp_r)

		u3_jesUp_r = Rdf_Fail_r.Histo1D(("u3_jesUp_r", "Failing Retrain AllQQ < 0.15 Jet pT JER Up", 100, 0, 1000), "jPt_jesUp", "weight")
		u3_jesUp_r = u3_jesUp_r.Clone()
		u3_jesUp.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JER Up")
		u3_jesUp.SetXTitle("Jet pT")
		f3_jesUp_r.Add(u3_jesUp_r)
	
		u3_1_jesUp_r = Rdf_Fail_r.Histo1D(("u3_1_jesUp_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JER Up", 400, 0, 2000), "jPt_jesUp", "weight")
		u3_1_jesUp_r = u3_1_jesUp_r.Clone()
		u3_1_jesUp.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JER Up")
		u3_1_jesUp.SetXTitle("Jet pT")
		f3_1_jesUp_r.Add(u3_1_jesUp_r)


		q1_jesDown_r = Rdf_Pass_r.Histo1D(("q1_jesDown_r", "Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down", 40, 0, 200), "jM_jesDown", "weight")
		q1_jesDown_r = q1_jesDown_r.Clone()
		q1_jesDown.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
		q1_jesDown.SetXTitle("Softdrop Mass")
		p1_jesDown_r.Add(q1_jesDown_r)
	
	        q1_1_jesDown_r = Rdf_Pass_r.Histo1D(("q1_1_jesDown_r", "Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_jesDown", "weight")
	        q1_1_jesDown_r = q1_1_jesDown_r.Clone()
	        q1_1_jesDown.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
       		q1_1_jesDown.SetXTitle("Softdrop Mass")
        	p1_1_jesDown_r.Add(q1_1_jesDown_r)

        	q1_2_jesDown_r = Rdf_Pass_r.Histo1D(("q1_2_jesDown_r", "Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jesDown", "weight")
        	q1_2_jesDown_r = q1_2_jesDown_r.Clone()
        	q1_2_jesDown.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
        	q1_2_jesDown.SetXTitle("Softdrop Mass")
        	p1_2_jesDown_r.Add(q1_2_jesDown_r)
		
		q3_jesDown_r = Rdf_Pass_r.Histo1D(("q3_jesDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT JER Down", 100, 0, 1000), "jPt_jesDown", "weight")
		q3_jesDown_r = q3_jesDown_r.Clone()
		q3_jesDown.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
		q3_jesDown.SetXTitle("Jet pT")
		p3_jesDown_r.Add(q3_jesDown_r)
	
		q3_1_jesDown_r = Rdf_Pass_r.Histo1D(("q3_1_jesDown_r", "Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Down", 400, 0, 2000), "jPt_jesDown", "weight")
		q3_1_jesDown_r = q3_1_jesDown_r.Clone()
		q3_1_jesDown.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Down")
		q3_1_jesDown.SetXTitle("Jet pT")
		p3_1_jesDown_r.Add(q3_1_jesDown_r)
		
		u1_jesDown_r = Rdf_Fail_r.Histo1D(("u1_jesDown_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down", 40, 0, 200), "jM_jesDown", "weight")
		u1_jesDown_r = u1_jesDown_r.Clone()
		u1_jesDown.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
		u1_jesDown.SetXTitle("Softdrop Mass JER Down")
		f1_jesDown_r.Add(u1_jesDown_r)

	        u1_1_jesDown_r = Rdf_Fail_r.Histo1D(("u1_1_jesDown_r", "Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_jesDown", "weight")
	        u1_1_jesDown_r = u1_1_jesDown_r.Clone()
	        u1_1_jesDown.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
	        u1_1_jesDown.SetXTitle("Softdrop Mass")
	        f1_1_jesDown_r.Add(u1_1_jesDown_r)
	
	        u1_2_jesDown_r = Rdf_Fail_r.Histo1D(("u1_2_jesDown_r", "Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down", 200, 0, 200), "jM_uncorr_jesDown", "weight")
	        u1_2_jesDown_r = u1_2_jesDown_r.Clone()
	        u1_2_jesDown.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
	        u1_2_jesDown.SetXTitle("Softdrop Mass")
	        f1_2_jesDown_r.Add(u1_2_jesDown_r)

		u3_jesDown_r = Rdf_Fail_r.Histo1D(("u3_jesDown_r", "Failing Retrain AllQQ < 0.15 Jet pT JER Down", 100, 0, 1000), "jPt_jesDown", "weight")
		u3_jesDown_r = u3_jesDown_r.Clone()
		u3_jesDown.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JER Down")
		u3_jesDown.SetXTitle("Jet pT")
		f3_jesDown_r.Add(u3_jesDown_r)
	
		u3_1_jesDown_r = Rdf_Fail_r.Histo1D(("u3_1_jesDown_r", "Thin Failing Retrain AllQQ < 0.15 Jet pT JER Down", 400, 0, 2000), "jPt_jesDown", "weight")
		u3_1_jesDown_r = u3_1_jesDown_r.Clone()
		u3_1_jesDown.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JER Down")
		u3_1_jesDown.SetXTitle("Jet pT")
		f3_1_jesDown_r.Add(u3_1_jesDown_r)

		j41_w_puUp_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_puUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j41_w_puUp_r = j41_w_puUp_r.Clone()
	        h41_w_puUp_r.Add(j41_w_puUp_r)

	        j43_w_puUp_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_puUp_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass PileUp Up", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Up")
	        j43_w_puUp_r = j43_w_puUp_r.Clone()
	        h43_w_puUp_r.Add(j43_w_puUp_r)

		j41_w_puDown_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_puDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Down")
	        j41_w_puDown_r = j41_w_puDown_r.Clone()
	        h41_w_puDown_r.Add(j41_w_puDown_r)

	        j43_w_puDown_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_puDown_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass PileUp Down", 8, widebins8, 40, 0, 200), "jPt", "jM", "weight_Down")
	        j43_w_puDown_r = j43_w_puDown_r.Clone()
	        h43_w_puDown_r.Add(j43_w_puDown_r)


		j41_w_jerUp_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_jerUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200), "jPt_jerUp", "jM_jerUp", "weight")
	        j41_w_jerUp_r = j41_w_jerUp_r.Clone()
	        h41_w_jerUp_r.Add(j41_w_jerUp_r)

	        j43_w_jerUp_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_jerUp_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JER Up", 8, widebins8, 40, 0, 200), "jPt_jerUp", "jM_jerUp", "weight")
	        j43_w_jerUp_r = j43_w_jerUp_r.Clone()
	        h43_w_jerUp_r.Add(j43_w_jerUp_r)

		j41_w_jerDown_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_jerDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200), "jPt_jerDown", "jM_jerDown", "weight")
	        j41_w_jerDown_r = j41_w_jerDown_r.Clone()
	        h41_w_jerDown_r.Add(j41_w_jerDown_r)

	        j43_w_jerDown_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_jerDown_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JER Down", 8, widebins8, 40, 0, 200), "jPt_jerDown", "jM_jerDown", "weight")
	        j43_w_jerDown_r = j43_w_jerDown_r.Clone()
	        h43_w_jerDown_r.Add(j43_w_jerDown_r)
		
		j41_w_jesUp_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_jesUp_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200), "jPt_jesUp", "jM_jesUp", "weight")
	        j41_w_jesUp_r = j41_w_jesUp_r.Clone()
	        h41_w_jesUp_r.Add(j41_w_jesUp_r)

	        j43_w_jesUp_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_jesUp_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JES Up", 8, widebins8, 40, 0, 200), "jPt_jesUp", "jM_jesUp", "weight")
	        j43_w_jesUp_r = j43_w_jesUp_r.Clone()
	        h43_w_jesUp_r.Add(j43_w_jesUp_r)

		j41_w_jesDown_r = Rdf_Pass_r.Histo2D(("pt_soft_pass_wide8_wide_jesDown_r", "Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200), "jPt_jesDown", "jM_jesDown", "weight")
	        j41_w_jesDown_r = j41_w_jesDown_r.Clone()
	        h41_w_jesDown_r.Add(j41_w_jesDown_r)

	        j43_w_jesDown_r = Rdf_Fail_r.Histo2D(("pt_soft_pass_wide8_wide_jesDown_r", "Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JES Down", 8, widebins8, 40, 0, 200), "jPt_jesDown", "jM_jesDown", "weight")
	        j43_w_jesDown_r = j43_w_jesDown_r.Clone()
	        h43_w_jesDown_r.Add(j43_w_jesDown_r)



	print(str(nocut)+" Events Before Cuts in "+fname+" Sample")		
	print(str(trig_pass)+" Events After Trigger Cuts in "+fname+" Sample")		
	print(str(npcut)+" Events After nPho>0 in in "+fname+" Sample")		
	print(str(njcut)+" Events After nselectedPatJetsAK8PFPuppi>0 in "+fname+" Sample")		
	print(str(pcut)+" Events After Photon Cuts in "+fname+" Sample")		
	print(str(jcut)+" Events After Jet Cuts in "+fname+" Sample")		
	print(str(final)+" Events After Final Cuts in "+fname+" Sample")		
	print(str(pass_events)+" Passing AllQQ >= 0.95 Events in "+fname+" Sample")		
	print(str(fail_events)+" Failing AllQQ < 0.95 Events in "+fname+" Sample")		
	print(str(pass_events_r)+" Passing Retrain AllQQ >= 0.15 Events in "+fname+" Sample")		
	print(str(fail_events_r)+" Failing Retrain AllQQ < 0.15 Events in "+fname+" Sample")		
	

 	print("Total Number of Events: "+str(total_events))

	print("Cutflow Percentages: ")
	print("Trigger passed: "+str(trig_pass/total_events * 100)+"%")
	print("Num Pho and Num Jet passed: "+str(num_pass/total_events * 100)+"%")
	print("Photon pT passed: "+str(ppt_pass/total_events * 100)+"%")
	if sample[3] == "QCD" or sample[3] == "GJ":
		print("Direct Prompt Photon cut: "+str(dir_prompt_pass/total_events * 100)+"%")
	print("Jet pT passed: "+str(jpt_pass/total_events * 100)+"%")
	print("Photon Eta passed: "+str(peta_pass/total_events * 100)+"%")
	print("Jet Eta passed: "+str(jeta_pass/total_events * 100)+"%")
	print("Cut Based ID passed: "+str(pid_pass/total_events * 100)+"%")
	print("Jet ID passed: "+str(jid_pass/total_events * 100)+"%")
	print("Softdrop passed: "+str(jsoft_pass/total_events * 100)+"%")
	print("N2 passed: "+str(n2_pass/total_events * 100)+"%")
	print("Rho passed: "+str(rho_pass/total_events * 100)+"%")
	print("DeltaR passed: "+str(dR_pass/total_events * 100)+"%")
	print("Passing AllQQ >= 0.95 Events: "+str(pass_pass/total_events * 100)+"%")
	print("Failing AllQQ < 0.95 Events: "+str(fail_pass/total_events * 100)+"%")
	print("Passing Retrain AllQQ >= 0.15 Events: "+str(pass_pass_r/total_events * 100)+"%")
	print("Failing Retrain AllQQ < 0.15 Events: "+str(fail_pass_r/total_events * 100)+"%")
	
#	print("Passing AllQQ >= 0.95 Fraction: "+str(pass_pass_weight/(pass_pass_weight+fail_pass_weight)))

	rep_final = Rdf_Final.Report()
	rep_pass = Rdf_Pass.Report()
	rep_fail = Rdf_Fail.Report()
	rep_pass_r = Rdf_Pass_r.Report()
	rep_fail_r = Rdf_Fail_r.Report()

	print("Final Report")
	rep_final.Print()
	print("Pass Report")
	rep_pass.Print()
	print("Fail Report")
	rep_fail.Print()
	print("Pass Retrain Report")
	rep_pass_r.Print()
	print("Fail Retrain Report")
	rep_fail_r.Print()

#	x1.SetTitle("ParticleNet Xqq Score")
#	x1.SetXTitle("Xqq Score")
#	ofile.WriteObject(x1, "Xqq")
	
#	x2_10.SetTitle("Softdrop Mass For Xqq > .10")
#	x2_10.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_10, "softdrop_xqq10")

#	x2_15.SetTitle("Softdrop Mass For Xqq > .15")
#	x2_15.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_15, "softdrop_xqq15")

#	x2_20.SetTitle("Softdrop Mass For Xqq > .20")
#	x2_20.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_20, "softdrop_xqq20")

#	x2_25.SetTitle("Softdrop Mass For Xqq > .25")
#	x2_25.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_25, "softdrop_xqq25")

#	x2_30.SetTitle("Softdrop Mass For Xqq > .30")
#	x2_30.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_30, "softdrop_xqq30")

#	x2_35.SetTitle("Softdrop Mass For Xqq > .35")
#	x2_35.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_35, "softdrop_xqq35")

#	x2_40.SetTitle("Softdrop Mass For Xqq > .40")
#	x2_40.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_40, "softdrop_xqq40")

#	x2_45.SetTitle("Softdrop Mass For Xqq > .45")
#	x2_45.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_45, "softdrop_xqq45")

#	x2_50.SetTitle("Softdrop Mass For Xqq > .50")
#	x2_50.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_50, "softdrop_xqq50")
	
	x1.SetTitle("ParticleNetMD Xqq Score")
	x1.SetXTitle("Xqq Score")
	ofile.WriteObject(x1, "Xqq")
	
	x1_1.SetTitle("ParticleNetMD Xqq/(Xqq+QCD) Score")
	x1_1.SetXTitle("Xqq/(Xqq+QCD) Score")
	ofile.WriteObject(x1_1, "Xqq_QCD")
	
	x3.SetTitle("ParticleNetMD QCD Score")
	x3.SetXTitle("QCD Score")
	ofile.WriteObject(x3, "QCD")
	
	x4.SetTitle("ParticleNetMD Xcc Score")
	x4.SetXTitle("Xcc Score")
	ofile.WriteObject(x4, "Xcc")
	
	x4_1.SetTitle("ParticleNetMD (Xcc)/(Xcc+QCD) Score")
	x4_1.SetXTitle("(Xcc)/(Xcc+QCD) Score")
	ofile.WriteObject(x4_1, "Xcc_QCD")
	
	x5.SetTitle("ParticleNetMD Xbb Score")
	x5.SetXTitle("Xbb Score")
	ofile.WriteObject(x5, "Xbb")
	
	x6.SetTitle("ParticleNetMD (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	x6.SetXTitle("(Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	ofile.WriteObject(x6, "AllQQ")
	
	x7.SetTitle("Softdrop Mass vs. ParticleNetMD (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	x7.SetXTitle("Softdrop Mass")
	x7.SetYTitle("(Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	ofile.WriteObject(x7, "soft_AllQQ")
	
	x8.SetTitle("Jet pT vs. ParticleNetMD (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	x8.SetXTitle("Jet pT")
	x8.SetYTitle("(Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	ofile.WriteObject(x8, "jPt_AllQQ")

	x1_r.SetTitle("ParticleNetMDRetrain Xqq_Retrain Score")
	x1_r.SetXTitle("Xqq_Retrain Score")
	ofile.WriteObject(x1_r, "Xqq_Retrain")
	
	x1_1_r.SetTitle("ParticleNetMDRetrain Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score")
	x1_1_r.SetXTitle("Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) Score")
	ofile.WriteObject(x1_1_r, "Xqq_QCD_Retrain")
	
	x3_r.SetTitle("ParticleNetMDRetrain QCD_Retrain Score")
	x3_r.SetXTitle("QCD_Retrain Score")
	ofile.WriteObject(x3_r, "QCD_Retrain")
	
	x4_r.SetTitle("ParticleNetMDRetrain Xcc_Retrain Score")
	x4_r.SetXTitle("Xcc_Retrain Score")
	ofile.WriteObject(x4_r, "Xcc_Retrain")
	
	x4_1_r.SetTitle("ParticleNetMDRetrain (Xcc_Retrain)/(Xcc_Retrain+QCD_Retrain) Score")
	x4_1_r.SetXTitle("(Xcc_Retrain)/(Xcc_Retrain+QCD_Retrain) Score")
	ofile.WriteObject(x4_1_r, "Xcc_QCD_Retrain")
	
	x5_r.SetTitle("ParticleNetMDRetrain Xbb_Retrain Score")
	x5_r.SetXTitle("Xbb_Retrain Score")
	ofile.WriteObject(x5_r, "Xbb_Retrain")
	
	x6_r.SetTitle("ParticleNetMDRetrain (Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain+QCD_Retrain) Score")
	x6_r.SetXTitle("(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain+QCD_Retrain) Score")
	ofile.WriteObject(x6_r, "AllQQ_Retrain")
	
	x7_r.SetTitle("Softdrop Mass vs. ParticleNetMDRetrain (Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain+QCD_Retrain) Score")
	x7_r.SetXTitle("Softdrop Mass")
	x7_r.SetYTitle("(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain)/(Xqq_Retrain+Xcc_Retrain+Xbb_Retrain+QCD_Retrain) Score")
	ofile.WriteObject(x7_r, "soft_AllQQ_Retrain")
	
	x8_r.SetTitle("Jet pT vs. ParticleNetMDRetrain (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	x8_r.SetXTitle("Jet pT")
	x8_r.SetYTitle("(Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	ofile.WriteObject(x8_r, "jPt_AllQQ_Retrain")
	
	x1_rlow.SetTitle("ParticleNetMDRetrainLowPT Xqq_RetrainLowPT Score")
	x1_rlow.SetXTitle("Xqq_RetrainLowPT Score")
	ofile.WriteObject(x1_rlow, "Xqq_RetrainLowPT")
	
	x1_1_rlow.SetTitle("ParticleNetMDRetrainLowPT Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	x1_1_rlow.SetXTitle("Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) Score")
	ofile.WriteObject(x1_1_rlow, "Xqq_QCD_RetrainLowPT")
	
	x3_rlow.SetTitle("ParticleNetMDRetrainLowPT QCD_RetrainLowPT Score")
	x3_rlow.SetXTitle("QCD_RetrainLowPT Score")
	ofile.WriteObject(x3_rlow, "QCD_RetrainLowPT")
	
	x4_rlow.SetTitle("ParticleNetMDRetrainLowPT Xcc_RetrainLowPT Score")
	x4_rlow.SetXTitle("Xcc_RetrainLowPT Score")
	ofile.WriteObject(x4_rlow, "Xcc_RetrainLowPT")
	
	x4_1_rlow.SetTitle("ParticleNetMDRetrainLowPT (Xcc_RetrainLowPT)/(Xcc_RetrainLowPT+QCD_RetrainLowPT) Score")
	x4_1_rlow.SetXTitle("(Xcc_RetrainLowPT)/(Xcc_RetrainLowPT+QCD_RetrainLowPT) Score")
	ofile.WriteObject(x4_1_rlow, "Xcc_QCD_RetrainLowPT")
	
	x5_rlow.SetTitle("ParticleNetMDRetrainLowPT Xbb_RetrainLowPT Score")
	x5_rlow.SetXTitle("Xbb_RetrainLowPT Score")
	ofile.WriteObject(x5_rlow, "Xbb_RetrainLowPT")
	
	x6_rlow.SetTitle("ParticleNetMDRetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT+QCD_RetrainLowPT) Score")
	x6_rlow.SetXTitle("(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT+QCD_RetrainLowPT) Score")
	ofile.WriteObject(x6_rlow, "AllQQ_RetrainLowPT")
	
	x7_rlow.SetTitle("Softdrop Mass vs. ParticleNetMDRetrainLowPT (Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT+QCD_RetrainLowPT) Score")
	x7_rlow.SetXTitle("Softdrop Mass")
	x7_rlow.SetYTitle("(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT)/(Xqq_RetrainLowPT+Xcc_RetrainLowPT+Xbb_RetrainLowPT+QCD_RetrainLowPT) Score")
	ofile.WriteObject(x7_rlow, "soft_AllQQ_RetrainLowPT")

	x8_rlow.SetTitle("Jet pT vs. ParticleNetMDRetrainLowPT (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	x8_rlow.SetXTitle("Jet pT")
	x8_rlow.SetYTitle("(Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD) Score")
	ofile.WriteObject(x8_rlow, "jPt_AllQQ_RetrainLowPT")

	
#	x2_10.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .10")
#	x2_10.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_10, "softdrop_xqq10")

#	x2_15.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .15")
#	x2_15.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_15, "softdrop_xqq15")

#	x2_20.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .20")
#	x2_20.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_20, "softdrop_xqq20")

#	x2_25.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .25")
#	x2_25.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_25, "softdrop_xqq25")

#	x2_30.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .30")
#	x2_30.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_30, "softdrop_xqq30")

#	x2_35.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .35")
#	x2_35.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_35, "softdrop_xqq35")

#	x2_40.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .40")
#	x2_40.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_40, "softdrop_xqq40")

#	x2_45.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .45")
#	x2_45.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_45, "softdrop_xqq45")

#	x2_50.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .50")
#	x2_50.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_50, "softdrop_xqq50")

#	x2_55.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .55")
#	x2_55.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_55, "softdrop_xqq55")

#	x2_60.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .60")
#	x2_60.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_60, "softdrop_xqq60")

#	x2_65.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .65")
#	x2_65.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_65, "softdrop_xqq65")

#	x2_70.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .70")
#	x2_70.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_70, "softdrop_xqq70")

#	x2_75.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .75")
#	x2_75.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x2_75, "softdrop_xqq75")

	x2_80.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .80")
	x2_80.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_80, "softdrop_xqq80")

	x2_85.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .85")
	x2_85.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_85, "softdrop_xqq85")

	x2_90.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .90")
	x2_90.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_90, "softdrop_xqq90")
	
	x2_91.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .91")
	x2_91.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_91, "softdrop_xqq91")
	
	x2_92.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .92")
	x2_92.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_92, "softdrop_xqq92")
	
	x2_93.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .93")
	x2_93.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_93, "softdrop_xqq93")
	
	x2_94.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .94")
	x2_94.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_94, "softdrop_xqq94")
	
	x2_95.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .95")
	x2_95.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_95, "softdrop_xqq95")
	
	x2_96.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .96")
	x2_96.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_96, "softdrop_xqq96")
	
	x2_97.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .97")
	x2_97.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_97, "softdrop_xqq97")
	
	x2_98.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .98")
	x2_98.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_98, "softdrop_xqq98")
	
	x2_99.SetTitle("Softdrop Mass For Xqq/(Xqq+QCD) > .99")
	x2_99.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_99, "softdrop_xqq99")
	
#	x6_10.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .10")
#	x6_10.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_10, "softdrop_AllQQ10")

#	x6_15.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .15")
#	x6_15.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_15, "softdrop_AllQQ15")

#	x6_20.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .20")
#	x6_20.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_20, "softdrop_AllQQ20")

#	x6_25.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .25")
#	x6_25.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_25, "softdrop_AllQQ25")

#	x6_30.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .30")
#	x6_30.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_30, "softdrop_AllQQ30")

#	x6_35.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .35")
#	x6_35.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_35, "softdrop_AllQQ35")

#	x6_40.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .40")
#	x6_40.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_40, "softdrop_AllQQ40")

#	x6_45.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .45")
#	x6_45.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_45, "softdrop_AllQQ45")

#	x6_50.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .50")
#	x6_50.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_50, "softdrop_AllQQ50")

#	x6_55.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .55")
#	x6_55.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_55, "softdrop_AllQQ55")

#	x6_60.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .60")
#	x6_60.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_60, "softdrop_AllQQ60")

#	x6_65.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .65")
#	x6_65.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_65, "softdrop_AllQQ65")

#	x6_70.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .70")
#	x6_70.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_70, "softdrop_AllQQ70")

#	x6_75.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .75")
#	x6_75.SetXTitle("Softdrop Mass")
#	ofile.WriteObject(x6_75, "softdrop_AllQQ75")

	x6_80.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .80")
	x6_80.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_80, "softdrop_AllQQ80")

	x6_85.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .85")
	x6_85.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_85, "softdrop_AllQQ85")

	x6_90.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .90")
	x6_90.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_90, "softdrop_AllQQ90")

	x6_91.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .91")
	x6_91.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_91, "softdrop_AllQQ91")

	x6_92.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .92")
	x6_92.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_92, "softdrop_AllQQ92")

	x6_93.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .93")
	x6_93.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_93, "softdrop_AllQQ93")

	x6_94.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .94")
	x6_94.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_94, "softdrop_AllQQ94")
	
	x6_95.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .95")
	x6_95.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_95, "softdrop_AllQQ95")

	x6_96.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .96")
	x6_96.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_96, "softdrop_AllQQ96")

	x6_97.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .97")
	x6_97.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_97, "softdrop_AllQQ97")

	x6_98.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .98")
	x6_98.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_98, "softdrop_AllQQ98")

	x6_99.SetTitle("Softdrop Mass For (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) > .99")
	x6_99.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_99, "softdrop_AllQQ99")


	# Retrain
	x2_10_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .10")
	x2_10_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_10_r, "softdrop_xqq10_retrain")

	x2_15_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .15")
	x2_15_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_15_r, "softdrop_xqq15_retrain")

	x2_20_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .20")
	x2_20_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_20_r, "softdrop_xqq20_retrain")

	x2_25_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .25")
	x2_25_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_25_r, "softdrop_xqq25_retrain")

	x2_30_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .30")
	x2_30_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_30_r, "softdrop_xqq30_retrain")

	x2_35_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .35")
	x2_35_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_35_r, "softdrop_xqq35_retrain")

	x2_40_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .40")
	x2_40_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_40_r, "softdrop_xqq40_retrain")

	x2_45_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .45")
	x2_45_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_45_r, "softdrop_xqq45_retrain")

	x2_50_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .50")
	x2_50_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_50_r, "softdrop_xqq50_retrain")

	x2_55_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .55")
	x2_55_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_55_r, "softdrop_xqq55_retrain")

	x2_60_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .60")
	x2_60_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_60_r, "softdrop_xqq60_retrain")

	x2_65_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .65")
	x2_65_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_65_r, "softdrop_xqq65_retrain")

	x2_70_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .70")
	x2_70_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_70_r, "softdrop_xqq70_retrain")

	x2_75_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .75")
	x2_75_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_75_r, "softdrop_xqq75_retrain")

	x2_80_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .80")
	x2_80_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_80_r, "softdrop_xqq80_retrain")

	x2_85_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .85")
	x2_85_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_85_r, "softdrop_xqq85_retrain")

	x2_90_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .90")
	x2_90_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_90_r, "softdrop_xqq90_retrain")
	
	x2_91_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .91")
	x2_91_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_91_r, "softdrop_xqq91_retrain")
	
	x2_92_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .92")
	x2_92_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_92_r, "softdrop_xqq92_retrain")
	
	x2_93_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .93")
	x2_93_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_93_r, "softdrop_xqq93_retrain")
	
	x2_94_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .94")
	x2_94_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_94_r, "softdrop_xqq94_retrain")
	
	x2_95_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .95")
	x2_95_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_95_r, "softdrop_xqq95_retrain")
	
	x2_96_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .96")
	x2_96_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_96_r, "softdrop_xqq96_retrain")
	
	x2_97_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .97")
	x2_97_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_97_r, "softdrop_xqq97_retrain")
	
	x2_98_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .98")
	x2_98_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_98_r, "softdrop_xqq98_retrain")
	
	x2_99_r.SetTitle("Softdrop Mass For Xqq_Retrain/(Xqq_Retrain+QCD_Retrain) > .99")
	x2_99_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_99_r, "softdrop_xqq99_retrain")
	
	x6_1_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .01")
	x6_1_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_1_r, "softdrop_AllQQ1_retrain")

	x6_2_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .02")
	x6_2_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_2_r, "softdrop_AllQQ2_retrain")

	x6_3_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .03")
	x6_3_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_3_r, "softdrop_AllQQ3_retrain")

	x6_4_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .04")
	x6_4_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_4_r, "softdrop_AllQQ4_retrain")

	x6_5_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .05")
	x6_5_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_5_r, "softdrop_AllQQ5_retrain")

	x6_6_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .06")
	x6_6_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_6_r, "softdrop_AllQQ6_retrain")

	x6_7_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .07")
	x6_7_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_7_r, "softdrop_AllQQ7_retrain")

	x6_8_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .08")
	x6_8_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_8_r, "softdrop_AllQQ8_retrain")

	x6_9_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .09")
	x6_9_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_9_r, "softdrop_AllQQ9_retrain")

	x6_10_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .10")
	x6_10_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_10_r, "softdrop_AllQQ10_retrain")

	x6_11_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .11")
	x6_11_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_11_r, "softdrop_AllQQ11_retrain")

	x6_12_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .12")
	x6_12_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_12_r, "softdrop_AllQQ12_retrain")

	x6_13_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .13")
	x6_13_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_13_r, "softdrop_AllQQ13_retrain")

	x6_14_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .14")
	x6_14_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_14_r, "softdrop_AllQQ14_retrain")

	x6_15_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .15")
	x6_15_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_15_r, "softdrop_AllQQ15_retrain")

	x6_20_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .20")
	x6_20_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_20_r, "softdrop_AllQQ20_retrain")

	x6_25_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .25")
	x6_25_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_25_r, "softdrop_AllQQ25_retrain")

	x6_30_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .30")
	x6_30_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_30_r, "softdrop_AllQQ30_retrain")

	x6_35_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .35")
	x6_35_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_35_r, "softdrop_AllQQ35_retrain")

	x6_40_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .40")
	x6_40_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_40_r, "softdrop_AllQQ40_retrain")

	x6_45_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .45")
	x6_45_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_45_r, "softdrop_AllQQ45_retrain")

	x6_50_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .50")
	x6_50_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_50_r, "softdrop_AllQQ50_retrain")

	x6_55_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .55")
	x6_55_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_55_r, "softdrop_AllQQ55_retrain")

	x6_60_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .60")
	x6_60_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_60_r, "softdrop_AllQQ60_retrain")

	x6_65_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .65")
	x6_65_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_65_r, "softdrop_AllQQ65_retrain")

	x6_70_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .70")
	x6_70_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_70_r, "softdrop_AllQQ70_retrain")

	x6_75_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .75")
	x6_75_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_75_r, "softdrop_AllQQ75_retrain")

	x6_80_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .80")
	x6_80_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_80_r, "softdrop_AllQQ80_retrain")

	x6_85_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .85")
	x6_85_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_85_r, "softdrop_AllQQ85_retrain")

	x6_90_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .90")
	x6_90_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_90_r, "softdrop_AllQQ90_retrain")

	x6_91_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .91")
	x6_91_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_91_r, "softdrop_AllQQ91_retrain")

	x6_92_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .92")
	x6_92_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_92_r, "softdrop_AllQQ92_retrain")

	x6_93_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .93")
	x6_93_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_93_r, "softdrop_AllQQ93_retrain")

	x6_94_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .94")
	x6_94_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_94_r, "softdrop_AllQQ94_retrain")
	
	x6_95_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .95")
	x6_95_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_95_r, "softdrop_AllQQ95_retrain")

	x6_96_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .96")
	x6_96_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_96_r, "softdrop_AllQQ96_retrain")

	x6_97_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .97")
	x6_97_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_97_r, "softdrop_AllQQ97_retrain")

	x6_98_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .98")
	x6_98_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_98_r, "softdrop_AllQQ98_retrain")

	x6_99_r.SetTitle("Softdrop Mass For (Xcc_Retrain+Xqq_Retrain+Xbb_Retrain)/(Xcc_Retrain+Xqq_Retrain+QCD_Retrain+Xbb_Retrain) > .99")
	x6_99_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_99_r, "softdrop_AllQQ99_retrain")


	x2_10_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .10")
	x2_10_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_10_rlow, "softdrop_xqq10_retrainLowPT")

	x2_15_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .15")
	x2_15_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_15_rlow, "softdrop_xqq15_retrainLowPT")

	x2_20_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .20")
	x2_20_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_20_rlow, "softdrop_xqq20_retrainLowPT")

	x2_25_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .25")
	x2_25_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_25_rlow, "softdrop_xqq25_retrainLowPT")

	x2_30_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .30")
	x2_30_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_30_rlow, "softdrop_xqq30_retrainLowPT")

	x2_35_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .35")
	x2_35_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_35_rlow, "softdrop_xqq35_retrainLowPT")

	x2_40_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .40")
	x2_40_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_40_rlow, "softdrop_xqq40_retrainLowPT")

	x2_45_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .45")
	x2_45_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_45_rlow, "softdrop_xqq45_retrainLowPT")

	x2_50_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .50")
	x2_50_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_50_rlow, "softdrop_xqq50_retrainLowPT")

	x2_55_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .55")
	x2_55_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_55_rlow, "softdrop_xqq55_retrainLowPT")

	x2_60_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .60")
	x2_60_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_60_rlow, "softdrop_xqq60_retrainLowPT")

	x2_65_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .65")
	x2_65_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_65_rlow, "softdrop_xqq65_retrainLowPT")

	x2_70_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .70")
	x2_70_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_70_rlow, "softdrop_xqq70_retrainLowPT")

	x2_75_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .75")
	x2_75_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_75_rlow, "softdrop_xqq75_retrainLowPT")

	x2_80_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .80")
	x2_80_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_80_rlow, "softdrop_xqq80_retrainLowPT")

	x2_85_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .85")
	x2_85_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_85_rlow, "softdrop_xqq85_retrainLowPT")

	x2_90_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .90")
	x2_90_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_90_rlow, "softdrop_xqq90_retrainLowPT")
	
	x2_91_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .91")
	x2_91_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_91_rlow, "softdrop_xqq91_retrainLowPT")
	
	x2_92_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .92")
	x2_92_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_92_rlow, "softdrop_xqq92_retrainLowPT")
	
	x2_93_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .93")
	x2_93_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_93_rlow, "softdrop_xqq93_retrainLowPT")
	
	x2_94_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .94")
	x2_94_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_94_rlow, "softdrop_xqq94_retrainLowPT")
	
	x2_95_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .95")
	x2_95_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_95_rlow, "softdrop_xqq95_retrainLowPT")
	
	x2_96_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .96")
	x2_96_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_96_rlow, "softdrop_xqq96_retrainLowPT")
	
	x2_97_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .97")
	x2_97_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_97_rlow, "softdrop_xqq97_retrainLowPT")
	
	x2_98_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .98")
	x2_98_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_98_rlow, "softdrop_xqq98_retrainLowPT")
	
	x2_99_rlow.SetTitle("Softdrop Mass For Xqq_RetrainLowPT/(Xqq_RetrainLowPT+QCD_RetrainLowPT) > .99")
	x2_99_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x2_99_rlow, "softdrop_xqq99_retrainLowPT")
	
	x6_10_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .10")
	x6_10_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_10_rlow, "softdrop_AllQQ10_retrainLowPT")

	x6_15_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .15")
	x6_15_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_15_rlow, "softdrop_AllQQ15_retrainLowPT")

	x6_20_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .20")
	x6_20_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_20_rlow, "softdrop_AllQQ20_retrainLowPT")

	x6_25_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .25")
	x6_25_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_25_rlow, "softdrop_AllQQ25_retrainLowPT")

	x6_30_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .30")
	x6_30_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_30_rlow, "softdrop_AllQQ30_retrainLowPT")

	x6_35_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .35")
	x6_35_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_35_rlow, "softdrop_AllQQ35_retrainLowPT")

	x6_40_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .40")
	x6_40_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_40_rlow, "softdrop_AllQQ40_retrainLowPT")

	x6_45_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .45")
	x6_45_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_45_rlow, "softdrop_AllQQ45_retrainLowPT")

	x6_50_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .50")
	x6_50_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_50_rlow, "softdrop_AllQQ50_retrainLowPT")

	x6_55_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .55")
	x6_55_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_55_rlow, "softdrop_AllQQ55_retrainLowPT")

	x6_60_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .60")
	x6_60_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_60_rlow, "softdrop_AllQQ60_retrainLowPT")

	x6_65_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .65")
	x6_65_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_65_rlow, "softdrop_AllQQ65_retrainLowPT")

	x6_70_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .70")
	x6_70_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_70_rlow, "softdrop_AllQQ70_retrainLowPT")

	x6_75_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .75")
	x6_75_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_75_rlow, "softdrop_AllQQ75_retrainLowPT")

	x6_80_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .80")
	x6_80_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_80_rlow, "softdrop_AllQQ80_retrainLowPT")

	x6_85_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .85")
	x6_85_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_85_rlow, "softdrop_AllQQ85_retrainLowPT")

	x6_90_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .90")
	x6_90_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_90_rlow, "softdrop_AllQQ90_retrainLowPT")

	x6_91_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .91")
	x6_91_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_91_rlow, "softdrop_AllQQ91_retrainLowPT")

	x6_92_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .92")
	x6_92_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_92_rlow, "softdrop_AllQQ92_retrainLowPT")

	x6_93_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .93")
	x6_93_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_93_rlow, "softdrop_AllQQ93_retrainLowPT")

	x6_94_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .94")
	x6_94_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_94_rlow, "softdrop_AllQQ94_retrainLowPT")
	
	x6_95_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .95")
	x6_95_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_95_rlow, "softdrop_AllQQ95_retrainLowPT")

	x6_96_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .96")
	x6_96_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_96_rlow, "softdrop_AllQQ96_retrainLowPT")

	x6_97_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .97")
	x6_97_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_97_rlow, "softdrop_AllQQ97_retrainLowPT")

	x6_98_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .98")
	x6_98_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_98_rlow, "softdrop_AllQQ98_retrainLowPT")

	x6_99_rlow.SetTitle("Softdrop Mass For (Xcc_RetrainLowPT+Xqq_RetrainLowPT+Xbb_RetrainLowPT)/(Xcc_RetrainLowPT+Xqq_RetrainLowPT+QCD_RetrainLowPT+Xbb_RetrainLowPT) > .99")
	x6_99_rlow.SetXTitle("Softdrop Mass")
	ofile.WriteObject(x6_99_rlow, "softdrop_AllQQ99_retrainLowPT")

        # Comparison Plots
	h100.SetTitle("ParticleNetMD vs. ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score")
        h100.SetXTitle("ParticleNetMD (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb)")
        h100.SetYTitle("ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb)")
        ofile.WriteObject(h100, "PN_PNretrain")
	h101.SetTitle("ParticleNetMD vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score")
        h101.SetXTitle("ParticleNetMD (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb)")
        h101.SetYTitle("ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb)")
        ofile.WriteObject(h101, "PN_PNretrainLowPT")
	h102.SetTitle("ParticleNetMDRetrain vs. ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb) Score")
        h102.SetXTitle("ParticleNetMDRetrain (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb)")
        h102.SetYTitle("ParticleNetMDRetrainLowPT (Xcc+Xqq+Xbb)/(Xcc+Xqq+QCD+Xbb)")
        ofile.WriteObject(h102, "PNretrain_PNretrainLowPT")



	h1.SetTitle("N2")
	h1.SetXTitle("N2")
	ofile.WriteObject(h1, "N2")

	h2.SetTitle("Softdrop Mass")
	h2.SetXTitle("Softdrop Mass")
	ofile.WriteObject(h2, "softdrop")

        h2_1.SetTitle("Thin Softdrop Mass")
        h2_1.SetXTitle("Softdrop Mass")
        ofile.WriteObject(h2_1, "thin_softdrop")

        h2_2.SetTitle("Thin (Uncorrected) Softdrop Mass")
        h2_2.SetXTitle("Softdrop Mass")
        ofile.WriteObject(h2_2, "thin_uncorr_softdrop")

	h4.SetTitle("Photon pT")
	h4.SetXTitle("Photon pT")
	ofile.WriteObject(h4, "photon_pt")

	h5.SetTitle("Jet pT")
	h5.SetXTitle("Jet pT")
	ofile.WriteObject(h5, "jet_pt")

	h5_1.SetTitle("Thin Jet pT")
	h5_1.SetXTitle("Jet pT")
        ofile.WriteObject(h5_1, "thin_jet_pt")

	h6.SetTitle("Jet Eta")
	h6.SetXTitle("Jet Eta")
	ofile.WriteObject(h6, "jet_eta")

	h7.SetTitle("Rho")
	h7.SetXTitle("Rho")
	ofile.WriteObject(h7, "rho")

	h8.SetTitle("Photon Eta")
	h8.SetXTitle("Photon Eta")
	ofile.WriteObject(h8, "photon_eta")

#	h9.SetTitle("N2DDT")
#	h9.SetXTitle("N2DDT")
#	ofile.WriteObject(h9, "n2ddt")
	
#	h11.SetTitle("N2 vs. N2DDT")
#	h11.SetXTitle("N2")
#	h11.SetYTitle("N2DDT")
#	ofile.WriteObject(h11, "n2_n2ddt")
	
	h14.SetTitle("N2 vs. Softdrop Mass")
	h14.SetXTitle("N2")
	h14.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h14, "n2_soft")
	
	h14_1.SetTitle("Softdrop Mass vs. N2")
	h14_1.SetXTitle("Softdrop Mass")
	h14_1.SetYTitle("N2")
	ofile.WriteObject(h14_1, "soft_n2")
	
#	h15.SetTitle("N2DDT vs. Softdrop Mass")
#	h15.SetXTitle("N2DDT")
#	h15.SetYTitle("Softdrop Mass")
#	ofile.WriteObject(h15, "n2ddt_soft")

#	h15_1.SetTitle("Softdrop Mass vs. N2DDT")
#	h15_1.SetXTitle("Softdrop Mass")
#	h15_1.SetYTitle("N2DDT")
#	ofile.WriteObject(h15_1, "soft_n2ddt")

	h16.SetTitle("Rho vs. Softdrop Mass")
	h16.SetXTitle("Rho")
	h16.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h16, "rho_soft")
	
	# Same as h16 but with no Rho cut
	h16_1.SetTitle("Rho vs. Softdrop Mass")
	h16_1.SetXTitle("Rho")
	h16_1.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h16_1, "rho_soft_ext")
	
	h17.SetTitle("Passing AllQQ >= 0.95 Rho vs. Softdrop Mass")
	h17.SetXTitle("Rho")
	h17.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h17, "rho_soft_pass")
	
	h18.SetTitle("Failing AllQQ < 0.95 Rho vs. Softdrop Mass")
	h18.SetXTitle("Rho")
	h18.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h18, "rho_soft_fail")

	h19.SetTitle("N2 vs. Jet pT")
	h19.SetXTitle("N2")
	h19.SetYTitle("Jet pT")
	ofile.WriteObject(h19, "n2_pt")
	
	h19_1.SetTitle("Jet pT vs. N2")
	h19_1.SetXTitle("Jet pT")
	h19_1.SetYTitle("N2")
	ofile.WriteObject(h19_1, "pt_n2")
	
#	h20.SetTitle("N2DDT vs. Jet pT")
#	h20.SetXTitle("N2DDT")
#	h20.SetYTitle("Jet pT")
#	ofile.WriteObject(h20, "n2ddt_pt")
	
#	h20_1.SetTitle("Jet pT vs. N2DDT")
#	h20_1.SetXTitle("Jet pT")
#	h20_1.SetYTitle("N2DDT")
#	ofile.WriteObject(h20_1, "pt_n2ddt")
	
	h21.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
	h21.SetXTitle("Jet pT")
	h21.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h21, "jet_pt_soft_pass")
	
	h21_1.SetTitle("Total Jet pT vs. Softdrop Mass")
	h21_1.SetXTitle("Jet pT")
	h21_1.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h21_1, "jet_pt_soft_total")
	
	h23.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
	h23.SetXTitle("Jet pT")
	h23.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h23, "jet_pt_soft_fail")
	
	h24.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. RHo")
	h24.SetXTitle("Jet pT")
	h24.SetYTitle("Rho")
	ofile.WriteObject(h24, "jet_pt_rho_pass")
	
	h25.SetTitle("Failing AllQQ < 0.95 Jet pT vs. RHo")
	h25.SetXTitle("Jet pT")
	h25.SetYTitle("Rho")
	ofile.WriteObject(h25, "jet_pt_rho_fail")

        h29_w.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
        h29_w.SetYTitle("Softdrop Mass")
        h29_w.SetXTitle("Jet pT")
        ofile.WriteObject(h29_w, "jet_pt_soft_pass_wide4")

        h30_w.SetTitle("Total Jet pT vs. Softdrop Mass")
        h30_w.SetYTitle("Softdrop Mass")
        h30_w.SetXTitle("Jet pT")
        ofile.WriteObject(h30_w, "jet_pt_soft_total_wide4")

        h31_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h31_w.SetYTitle("Softdrop Mass")
        h31_w.SetXTitle("Jet pT")
        ofile.WriteObject(h31_w, "jet_pt_soft_fail_wide4")

        h32_w.SetTitle("Wide Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
        h32_w.SetYTitle("Softdrop Mass")
        h32_w.SetXTitle("Jet pT")
        ofile.WriteObject(h32_w, "jet_pt_soft_pass_wide4_wide")

        h33_w.SetTitle("Wide Total Jet pT vs. Softdrop Mass")
        h33_w.SetYTitle("Softdrop Mass")
        h33_w.SetXTitle("Jet pT")
        ofile.WriteObject(h33_w, "jet_pt_soft_total_wide4_wide")

        h34_w.SetTitle("Wide Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h34_w.SetYTitle("Softdrop Mass")
        h34_w.SetXTitle("Jet pT")
        ofile.WriteObject(h34_w, "jet_pt_soft_fail_wide4_wide")

        h35_w.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Rho")
        h35_w.SetYTitle("Rho")
        h35_w.SetXTitle("Jet pT")
        ofile.WriteObject(h35_w, "jet_pt_rho_pass_wide4_thin")

        h36_w.SetTitle("Total Jet pT vs. Rho")
        h36_w.SetYTitle("Rho")
        h36_w.SetXTitle("Jet pT")
        ofile.WriteObject(h36_w, "jet_pt_rho_total_wide4_thin")

        h37_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Rho")
        h37_w.SetYTitle("Rho")
        h37_w.SetXTitle("Jet pT")
        ofile.WriteObject(h37_w, "jet_pt_rho_fail_wide4_thin")

        h38_w.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
        h38_w.SetYTitle("Softdrop Mass")
        h38_w.SetXTitle("Jet pT")
        ofile.WriteObject(h38_w, "jet_pt_soft_pass_wide5_wide")

        h39_w.SetTitle("Total Jet pT vs. Softdrop Mass")
        h39_w.SetYTitle("Softdrop Mass")
        h39_w.SetXTitle("Jet pT")
        ofile.WriteObject(h39_w, "jet_pt_soft_total_wide5_wide")

        h40_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h40_w.SetYTitle("Softdrop Mass")
        h40_w.SetXTitle("Jet pT")
        ofile.WriteObject(h40_w, "jet_pt_soft_fail_wide5_wide")
        
	h41_w.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
        h41_w.SetYTitle("Softdrop Mass")
        h41_w.SetXTitle("Jet pT")
        ofile.WriteObject(h41_w, "jet_pt_soft_pass_wide6_wide")

        h42_w.SetTitle("Total Jet pT vs. Softdrop Mass")
        h42_w.SetYTitle("Softdrop Mass")
        h42_w.SetXTitle("Jet pT")
        ofile.WriteObject(h42_w, "jet_pt_soft_total_wide6_wide")

        h43_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h43_w.SetYTitle("Softdrop Mass")
        h43_w.SetXTitle("Jet pT")
        ofile.WriteObject(h43_w, "jet_pt_soft_fail_wide6_wide")

        h44_w.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
        h44_w.SetYTitle("Softdrop Mass")
        h44_w.SetXTitle("Jet pT")
        ofile.WriteObject(h44_w, "jet_pt_soft_pass_wide7_wide")

        h45_w.SetTitle("Total Jet pT vs. Softdrop Mass")
        h45_w.SetYTitle("Softdrop Mass")
        h45_w.SetXTitle("Jet pT")
        ofile.WriteObject(h45_w, "jet_pt_soft_total_wide7_wide")

        h46_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h46_w.SetYTitle("Softdrop Mass")
        h46_w.SetXTitle("Jet pT")
        ofile.WriteObject(h46_w, "jet_pt_soft_fail_wide7_wide")

        h47_w.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass")
        h47_w.SetYTitle("Softdrop Mass")
        h47_w.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w, "jet_pt_soft_pass_wide8_wide")

        h48_w.SetTitle("Total Jet pT vs. Softdrop Mass")
        h48_w.SetYTitle("Softdrop Mass")
        h48_w.SetXTitle("Jet pT")
        ofile.WriteObject(h48_w, "jet_pt_soft_total_wide8_wide")

        h49_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h49_w.SetYTitle("Softdrop Mass")
        h49_w.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w, "jet_pt_soft_fail_wide8_wide")

	# New 2018 pT Binning        
	h59_w.SetTitle("Passing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h59_w.SetYTitle("Softdrop Mass")
        h59_w.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w, "jet_pt_soft_pass_wide12_wide")
	
	h60_w.SetTitle("Total AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h60_w.SetYTitle("Softdrop Mass")
        h60_w.SetXTitle("Jet pT")
        ofile.WriteObject(h60_w, "jet_pt_soft_total_wide12_wide")
	
	h61_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h61_w.SetYTitle("Softdrop Mass")
        h61_w.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w, "jet_pt_soft_fail_wide12_wide")

	h62_w.SetTitle("Passing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h62_w.SetYTitle("Softdrop Mass")
        h62_w.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w, "jet_pt_soft_pass_wide13_wide")
	
	h63_w.SetTitle("Total AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h63_w.SetYTitle("Softdrop Mass")
        h63_w.SetXTitle("Jet pT")
        ofile.WriteObject(h63_w, "jet_pt_soft_total_wide13_wide")
	
	h64_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h64_w.SetYTitle("Softdrop Mass")
        h64_w.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w, "jet_pt_soft_fail_wide13_wide")

	h65_w.SetTitle("Passing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h65_w.SetYTitle("Softdrop Mass")
        h65_w.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w, "jet_pt_soft_pass_wide14_wide")
	
	h66_w.SetTitle("Total AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h66_w.SetYTitle("Softdrop Mass")
        h66_w.SetXTitle("Jet pT")
        ofile.WriteObject(h66_w, "jet_pt_soft_total_wide14_wide")
	
	h67_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h67_w.SetYTitle("Softdrop Mass")
        h67_w.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w, "jet_pt_soft_fail_wide14_wide")

	h68_w.SetTitle("Passing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h68_w.SetYTitle("Softdrop Mass")
        h68_w.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w, "jet_pt_soft_pass_wide15_wide")
	
	h69_w.SetTitle("Total AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h69_w.SetYTitle("Softdrop Mass")
        h69_w.SetXTitle("Jet pT")
        ofile.WriteObject(h69_w, "jet_pt_soft_total_wide15_wide")
	
	h70_w.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass")
        h70_w.SetYTitle("Softdrop Mass")
        h70_w.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w, "jet_pt_soft_fail_wide15_wide")

	# New Histograms
	h71.SetTitle("Passing Photon pT vs. Jet pT")
	h71.SetXTitle("Photon pT")
	h71.SetYTitle("Jet pT")
	ofile.WriteObject(h71, "pho_pt_jet_pt_pass")
	
	h72.SetTitle("Photon pT vs. Jet pT")
	h72.SetXTitle("Photon pT")
	h72.SetYTitle("Jet pT")
	ofile.WriteObject(h72, "pho_pt_jet_pt_total")
	
	h73.SetTitle("Failing Photon pT vs. Jet pT")
	h73.SetXTitle("Photon pT")
	h73.SetYTitle("Jet pT")
	ofile.WriteObject(h73, "pho_pt_jet_pt_fail")


	# Widebins with alternate passing scores
        h47_w_PN80.SetTitle("Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass")
        h47_w_PN80.SetYTitle("Softdrop Mass")
        h47_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN80, "jet_pt_soft_pass_wide8_wide_PN80")

        h49_w_PN80.SetTitle("Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass")
        h49_w_PN80.SetYTitle("Softdrop Mass")
        h49_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN80, "jet_pt_soft_fail_wide8_wide_PN80")

        h47_w_PN85.SetTitle("Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass")
        h47_w_PN85.SetYTitle("Softdrop Mass")
        h47_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN85, "jet_pt_soft_pass_wide8_wide_PN85")

        h49_w_PN85.SetTitle("Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass")
        h49_w_PN85.SetYTitle("Softdrop Mass")
        h49_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN85, "jet_pt_soft_fail_wide8_wide_PN85")

        h47_w_PN90.SetTitle("Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass")
        h47_w_PN90.SetYTitle("Softdrop Mass")
        h47_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN90, "jet_pt_soft_pass_wide8_wide_PN90")

        h49_w_PN90.SetTitle("Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass")
        h49_w_PN90.SetYTitle("Softdrop Mass")
        h49_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN90, "jet_pt_soft_fail_wide8_wide_PN90")

        h47_w_PN91.SetTitle("Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass")
        h47_w_PN91.SetYTitle("Softdrop Mass")
        h47_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN91, "jet_pt_soft_pass_wide8_wide_PN91")

        h49_w_PN91.SetTitle("Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass")
        h49_w_PN91.SetYTitle("Softdrop Mass")
        h49_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN91, "jet_pt_soft_fail_wide8_wide_PN91")

        h47_w_PN92.SetTitle("Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass")
        h47_w_PN92.SetYTitle("Softdrop Mass")
        h47_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN92, "jet_pt_soft_pass_wide8_wide_PN92")

        h49_w_PN92.SetTitle("Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass")
        h49_w_PN92.SetYTitle("Softdrop Mass")
        h49_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN92, "jet_pt_soft_fail_wide8_wide_PN92")

        h47_w_PN93.SetTitle("Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass")
        h47_w_PN93.SetYTitle("Softdrop Mass")
        h47_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN93, "jet_pt_soft_pass_wide8_wide_PN93")

        h49_w_PN93.SetTitle("Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass")
        h49_w_PN93.SetYTitle("Softdrop Mass")
        h49_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN93, "jet_pt_soft_fail_wide8_wide_PN93")

        h47_w_PN94.SetTitle("Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass")
        h47_w_PN94.SetYTitle("Softdrop Mass")
        h47_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_PN94, "jet_pt_soft_pass_wide8_wide_PN94")

        h49_w_PN94.SetTitle("Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass")
        h49_w_PN94.SetYTitle("Softdrop Mass")
        h49_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_PN94, "jet_pt_soft_fail_wide8_wide_PN94")

        h59_w_PN80.SetTitle("Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass")
        h59_w_PN80.SetYTitle("Softdrop Mass")
        h59_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN80, "jet_pt_soft_pass_wide12_wide_PN80")

        h61_w_PN80.SetTitle("Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass")
        h61_w_PN80.SetYTitle("Softdrop Mass")
        h61_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN80, "jet_pt_soft_fail_wide12_wide_PN80")

        h59_w_PN85.SetTitle("Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass")
        h59_w_PN85.SetYTitle("Softdrop Mass")
        h59_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN85, "jet_pt_soft_pass_wide12_wide_PN85")

        h61_w_PN85.SetTitle("Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass")
        h61_w_PN85.SetYTitle("Softdrop Mass")
        h61_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN85, "jet_pt_soft_fail_wide12_wide_PN85")

        h59_w_PN90.SetTitle("Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass")
        h59_w_PN90.SetYTitle("Softdrop Mass")
        h59_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN90, "jet_pt_soft_pass_wide12_wide_PN90")

        h61_w_PN90.SetTitle("Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass")
        h61_w_PN90.SetYTitle("Softdrop Mass")
        h61_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN90, "jet_pt_soft_fail_wide12_wide_PN90")

        h59_w_PN91.SetTitle("Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass")
        h59_w_PN91.SetYTitle("Softdrop Mass")
        h59_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN91, "jet_pt_soft_pass_wide12_wide_PN91")

        h61_w_PN91.SetTitle("Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass")
        h61_w_PN91.SetYTitle("Softdrop Mass")
        h61_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN91, "jet_pt_soft_fail_wide12_wide_PN91")

        h59_w_PN92.SetTitle("Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass")
        h59_w_PN92.SetYTitle("Softdrop Mass")
        h59_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN92, "jet_pt_soft_pass_wide12_wide_PN92")

        h61_w_PN92.SetTitle("Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass")
        h61_w_PN92.SetYTitle("Softdrop Mass")
        h61_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN92, "jet_pt_soft_fail_wide12_wide_PN92")

        h59_w_PN93.SetTitle("Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass")
        h59_w_PN93.SetYTitle("Softdrop Mass")
        h59_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN93, "jet_pt_soft_pass_wide12_wide_PN93")

        h61_w_PN93.SetTitle("Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass")
        h61_w_PN93.SetYTitle("Softdrop Mass")
        h61_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN93, "jet_pt_soft_fail_wide12_wide_PN93")

        h59_w_PN94.SetTitle("Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass")
        h59_w_PN94.SetYTitle("Softdrop Mass")
        h59_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h59_w_PN94, "jet_pt_soft_pass_wide12_wide_PN94")

        h61_w_PN94.SetTitle("Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass")
        h61_w_PN94.SetYTitle("Softdrop Mass")
        h61_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h61_w_PN94, "jet_pt_soft_fail_wide12_wide_PN94")

        h62_w_PN80.SetTitle("Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass")
        h62_w_PN80.SetYTitle("Softdrop Mass")
        h62_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN80, "jet_pt_soft_pass_wide13_wide_PN80")

        h64_w_PN80.SetTitle("Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass")
        h64_w_PN80.SetYTitle("Softdrop Mass")
        h64_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN80, "jet_pt_soft_fail_wide13_wide_PN80")

        h62_w_PN85.SetTitle("Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass")
        h62_w_PN85.SetYTitle("Softdrop Mass")
        h62_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN85, "jet_pt_soft_pass_wide13_wide_PN85")

        h64_w_PN85.SetTitle("Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass")
        h64_w_PN85.SetYTitle("Softdrop Mass")
        h64_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN85, "jet_pt_soft_fail_wide13_wide_PN85")

        h62_w_PN90.SetTitle("Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass")
        h62_w_PN90.SetYTitle("Softdrop Mass")
        h62_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN90, "jet_pt_soft_pass_wide13_wide_PN90")

        h64_w_PN90.SetTitle("Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass")
        h64_w_PN90.SetYTitle("Softdrop Mass")
        h64_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN90, "jet_pt_soft_fail_wide13_wide_PN90")

        h62_w_PN91.SetTitle("Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass")
        h62_w_PN91.SetYTitle("Softdrop Mass")
        h62_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN91, "jet_pt_soft_pass_wide13_wide_PN91")

        h64_w_PN91.SetTitle("Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass")
        h64_w_PN91.SetYTitle("Softdrop Mass")
        h64_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN91, "jet_pt_soft_fail_wide13_wide_PN91")

        h62_w_PN92.SetTitle("Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass")
        h62_w_PN92.SetYTitle("Softdrop Mass")
        h62_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN92, "jet_pt_soft_pass_wide13_wide_PN92")

        h64_w_PN92.SetTitle("Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass")
        h64_w_PN92.SetYTitle("Softdrop Mass")
        h64_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN92, "jet_pt_soft_fail_wide13_wide_PN92")

        h62_w_PN93.SetTitle("Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass")
        h62_w_PN93.SetYTitle("Softdrop Mass")
        h62_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN93, "jet_pt_soft_pass_wide13_wide_PN93")

        h64_w_PN93.SetTitle("Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass")
        h64_w_PN93.SetYTitle("Softdrop Mass")
        h64_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN93, "jet_pt_soft_fail_wide13_wide_PN93")

        h62_w_PN94.SetTitle("Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass")
        h62_w_PN94.SetYTitle("Softdrop Mass")
        h62_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h62_w_PN94, "jet_pt_soft_pass_wide13_wide_PN94")

        h64_w_PN94.SetTitle("Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass")
        h64_w_PN94.SetYTitle("Softdrop Mass")
        h64_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h64_w_PN94, "jet_pt_soft_fail_wide13_wide_PN94")

        h65_w_PN80.SetTitle("Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass")
        h65_w_PN80.SetYTitle("Softdrop Mass")
        h65_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN80, "jet_pt_soft_pass_wide14_wide_PN80")

        h67_w_PN80.SetTitle("Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass")
        h67_w_PN80.SetYTitle("Softdrop Mass")
        h67_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN80, "jet_pt_soft_fail_wide14_wide_PN80")

        h65_w_PN85.SetTitle("Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass")
        h65_w_PN85.SetYTitle("Softdrop Mass")
        h65_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN85, "jet_pt_soft_pass_wide14_wide_PN85")

        h67_w_PN85.SetTitle("Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass")
        h67_w_PN85.SetYTitle("Softdrop Mass")
        h67_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN85, "jet_pt_soft_fail_wide14_wide_PN85")

        h65_w_PN90.SetTitle("Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass")
        h65_w_PN90.SetYTitle("Softdrop Mass")
        h65_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN90, "jet_pt_soft_pass_wide14_wide_PN90")

        h67_w_PN90.SetTitle("Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass")
        h67_w_PN90.SetYTitle("Softdrop Mass")
        h67_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN90, "jet_pt_soft_fail_wide14_wide_PN90")

        h65_w_PN91.SetTitle("Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass")
        h65_w_PN91.SetYTitle("Softdrop Mass")
        h65_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN91, "jet_pt_soft_pass_wide14_wide_PN91")

        h67_w_PN91.SetTitle("Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass")
        h67_w_PN91.SetYTitle("Softdrop Mass")
        h67_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN91, "jet_pt_soft_fail_wide14_wide_PN91")

        h65_w_PN92.SetTitle("Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass")
        h65_w_PN92.SetYTitle("Softdrop Mass")
        h65_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN92, "jet_pt_soft_pass_wide14_wide_PN92")

        h67_w_PN92.SetTitle("Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass")
        h67_w_PN92.SetYTitle("Softdrop Mass")
        h67_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN92, "jet_pt_soft_fail_wide14_wide_PN92")

        h65_w_PN93.SetTitle("Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass")
        h65_w_PN93.SetYTitle("Softdrop Mass")
        h65_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN93, "jet_pt_soft_pass_wide14_wide_PN93")

        h67_w_PN93.SetTitle("Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass")
        h67_w_PN93.SetYTitle("Softdrop Mass")
        h67_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN93, "jet_pt_soft_fail_wide14_wide_PN93")

        h65_w_PN94.SetTitle("Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass")
        h65_w_PN94.SetYTitle("Softdrop Mass")
        h65_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h65_w_PN94, "jet_pt_soft_pass_wide14_wide_PN94")

        h67_w_PN94.SetTitle("Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass")
        h67_w_PN94.SetYTitle("Softdrop Mass")
        h67_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h67_w_PN94, "jet_pt_soft_fail_wide14_wide_PN94")

        h68_w_PN80.SetTitle("Passing AllQQ >= 0.80 Jet pT vs. Softdrop Mass")
        h68_w_PN80.SetYTitle("Softdrop Mass")
        h68_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN80, "jet_pt_soft_pass_wide15_wide_PN80")

        h70_w_PN80.SetTitle("Failing AllQQ < 0.80 Jet pT vs. Softdrop Mass")
        h70_w_PN80.SetYTitle("Softdrop Mass")
        h70_w_PN80.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN80, "jet_pt_soft_fail_wide15_wide_PN80")

        h68_w_PN85.SetTitle("Passing AllQQ >= 0.85 Jet pT vs. Softdrop Mass")
        h68_w_PN85.SetYTitle("Softdrop Mass")
        h68_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN85, "jet_pt_soft_pass_wide15_wide_PN85")

        h70_w_PN85.SetTitle("Failing AllQQ < 0.85 Jet pT vs. Softdrop Mass")
        h70_w_PN85.SetYTitle("Softdrop Mass")
        h70_w_PN85.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN85, "jet_pt_soft_fail_wide15_wide_PN85")

        h68_w_PN90.SetTitle("Passing AllQQ >= 0.90 Jet pT vs. Softdrop Mass")
        h68_w_PN90.SetYTitle("Softdrop Mass")
        h68_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN90, "jet_pt_soft_pass_wide15_wide_PN90")

        h70_w_PN90.SetTitle("Failing AllQQ < 0.90 Jet pT vs. Softdrop Mass")
        h70_w_PN90.SetYTitle("Softdrop Mass")
        h70_w_PN90.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN90, "jet_pt_soft_fail_wide15_wide_PN90")

        h68_w_PN91.SetTitle("Passing AllQQ >= 0.91 Jet pT vs. Softdrop Mass")
        h68_w_PN91.SetYTitle("Softdrop Mass")
        h68_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN91, "jet_pt_soft_pass_wide15_wide_PN91")

        h70_w_PN91.SetTitle("Failing AllQQ < 0.91 Jet pT vs. Softdrop Mass")
        h70_w_PN91.SetYTitle("Softdrop Mass")
        h70_w_PN91.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN91, "jet_pt_soft_fail_wide15_wide_PN91")

        h68_w_PN92.SetTitle("Passing AllQQ >= 0.92 Jet pT vs. Softdrop Mass")
        h68_w_PN92.SetYTitle("Softdrop Mass")
        h68_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN92, "jet_pt_soft_pass_wide15_wide_PN92")

        h70_w_PN92.SetTitle("Failing AllQQ < 0.92 Jet pT vs. Softdrop Mass")
        h70_w_PN92.SetYTitle("Softdrop Mass")
        h70_w_PN92.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN92, "jet_pt_soft_fail_wide15_wide_PN92")

        h68_w_PN93.SetTitle("Passing AllQQ >= 0.93 Jet pT vs. Softdrop Mass")
        h68_w_PN93.SetYTitle("Softdrop Mass")
        h68_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN93, "jet_pt_soft_pass_wide15_wide_PN93")

        h70_w_PN93.SetTitle("Failing AllQQ < 0.93 Jet pT vs. Softdrop Mass")
        h70_w_PN93.SetYTitle("Softdrop Mass")
        h70_w_PN93.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN93, "jet_pt_soft_fail_wide15_wide_PN93")

        h68_w_PN94.SetTitle("Passing AllQQ >= 0.94 Jet pT vs. Softdrop Mass")
        h68_w_PN94.SetYTitle("Softdrop Mass")
        h68_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h68_w_PN94, "jet_pt_soft_pass_wide15_wide_PN94")

        h70_w_PN94.SetTitle("Failing AllQQ < 0.94 Jet pT vs. Softdrop Mass")
        h70_w_PN94.SetYTitle("Softdrop Mass")
        h70_w_PN94.SetXTitle("Jet pT")
        ofile.WriteObject(h70_w_PN94, "jet_pt_soft_fail_wide15_wide_PN94")


	# Retrain
	h17_r.SetTitle("Passing Retrain AllQQ >= 0.15 Rho vs. Softdrop Mass")
	h17_r.SetXTitle("Rho")
	h17_r.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h17_r, "rho_soft_pass_r")
	
	h18_r.SetTitle("Failing Retrain AllQQ < 0.15 Rho vs. Softdrop Mass")
	h18_r.SetXTitle("Rho")
	h18_r.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h18_r, "rho_soft_fail_r")

	h21_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
	h21_r.SetXTitle("Jet pT")
	h21_r.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h21_r, "jet_pt_soft_pass_r")
	
	h23_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
	h23_r.SetXTitle("Jet pT")
	h23_r.SetYTitle("Softdrop Mass")
	ofile.WriteObject(h23_r, "jet_pt_soft_fail_r")
	
	h24_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. RHo")
	h24_r.SetXTitle("Jet pT")
	h24_r.SetYTitle("Rho")
	ofile.WriteObject(h24_r, "jet_pt_rho_pass_r")
	
	h25_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. RHo")
	h25_r.SetXTitle("Jet pT")
	h25_r.SetYTitle("Rho")
	ofile.WriteObject(h25_r, "jet_pt_rho_fail_r")

        h29_w_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
        h29_w_r.SetYTitle("Softdrop Mass")
        h29_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h29_w_r, "jet_pt_soft_pass_wide4_r")

        h31_w_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
        h31_w_r.SetYTitle("Softdrop Mass")
        h31_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h31_w_r, "jet_pt_soft_fail_wide4_r")

        h32_w_r.SetTitle("Wide Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
        h32_w_r.SetYTitle("Softdrop Mass")
        h32_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h32_w_r, "jet_pt_soft_pass_wide4_wide_r")

        h34_w_r.SetTitle("Wide Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
        h34_w_r.SetYTitle("Softdrop Mass")
        h34_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h34_w_r, "jet_pt_soft_fail_wide4_wide_r")

        h35_w_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Rho")
        h35_w_r.SetYTitle("Rho")
        h35_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h35_w_r, "jet_pt_rho_pass_wide4_thin_r")

        h37_w_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Rho")
        h37_w_r.SetYTitle("Rho")
        h37_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h37_w_r, "jet_pt_rho_fail_wide4_thin_r")

        h38_w_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
        h38_w_r.SetYTitle("Softdrop Mass")
        h38_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h38_w_r, "jet_pt_soft_pass_wide5_wide_r")

        h40_w_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
        h40_w_r.SetYTitle("Softdrop Mass")
        h40_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h40_w_r, "jet_pt_soft_fail_wide5_wide_r")
        
	h41_w_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
        h41_w_r.SetYTitle("Softdrop Mass")
        h41_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h41_w_r, "jet_pt_soft_pass_wide6_wide_r")

        h43_w_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
        h43_w_r.SetYTitle("Softdrop Mass")
        h43_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h43_w_r, "jet_pt_soft_fail_wide6_wide_r")

        h44_w_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
        h44_w_r.SetYTitle("Softdrop Mass")
        h44_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h44_w_r, "jet_pt_soft_pass_wide7_wide_r")

        h46_w_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
        h46_w_r.SetYTitle("Softdrop Mass")
        h46_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h46_w_r, "jet_pt_soft_fail_wide7_wide_r")

        h47_w_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass")
        h47_w_r.SetYTitle("Softdrop Mass")
        h47_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h47_w_r, "jet_pt_soft_pass_wide8_wide_r")

        h49_w_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass")
        h49_w_r.SetYTitle("Softdrop Mass")
        h49_w_r.SetXTitle("Jet pT")
        ofile.WriteObject(h49_w_r, "jet_pt_soft_fail_wide8_wide_r")





        h47.SetTitle("Number of Good Reconstructed Primary Verticies")
        h47.SetXTitle("Good Primary Verticies")
        ofile.WriteObject(h47, "npvs_Good")

        h50.SetTitle("AK4 Jet Eta")
        h50.SetXTitle("Eta")
        ofile.WriteObject(h50, "ak4_eta")

        h51.SetTitle("AK4 Jet Phi")
        h51.SetXTitle("Phi")
        ofile.WriteObject(h51, "ak4_phi")

        h52.SetTitle("AK4 nJet")
        h52.SetXTitle("Number of Jets")
        ofile.WriteObject(h52, "ak4_njet")

        h53.SetTitle("AK4 BTag")
        h53.SetXTitle("DeepFlavB")
        ofile.WriteObject(h53, "ak4_btag")

        h54.SetTitle("MET pT")
        h54.SetXTitle("pT")
        ofile.WriteObject(h54, "METPT")

        h55.SetTitle("MET Et")
        h55.SetXTitle("Et")
        ofile.WriteObject(h55, "MET_Et")

        h56.SetTitle("PuppiMET pT")
        h56.SetXTitle("pT")
        ofile.WriteObject(h56, "PuppiMETPT")

        h57.SetTitle("PuppiMET Et")
        h57.SetXTitle("Et")
        ofile.WriteObject(h57, "ak4_btag")

        h58.SetTitle("AK4 Jet Eta with PUPPI MET cut")
        h58.SetXTitle("Eta")
        ofile.WriteObject(h58, "ak4_eta_met")

        h59.SetTitle("AK4 Jet Phi with PUPPI MET cut")
        h59.SetXTitle("Phi")
        ofile.WriteObject(h59, "ak4_phi_met")

        h60.SetTitle("AK4 nJet with PUPPI MET cut")
        h60.SetXTitle("Number of Jets")
        ofile.WriteObject(h60, "ak4_njet_met")

        h61.SetTitle("AK4 BTag with PUPPI MET cut")
        h61.SetXTitle("DeepFlavB")
        ofile.WriteObject(h61, "ak4_btag_met")
	
	h65.SetTitle("Eta vs. Photon pT")
        h65.SetXTitle("Eta")
        h65.SetYTitle("Photon pT")
        ofile.WriteObject(h65, "eta_pho_pt")
	
	h80.SetXTitle("HT")
        ofile.WriteObject(h80, "HT")

	h81.SetXTitle("HT")
        ofile.WriteObject(h81, "HT_AK8")
	
	h90.SetXTitle("Jet pT")
	ofile.WriteObject(h90, "jet_pt_ak4")

	p1.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass")
	p1.SetXTitle("Softdrop Mass")
	ofile.WriteObject(p1, "pass_soft")

        p1_1.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass")
        p1_1.SetXTitle("Softdrop Mass")
        ofile.WriteObject(p1_1, "pass_soft_thin")

        p1_2.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass")
        p1_2.SetXTitle("Softdrop Mass")
        ofile.WriteObject(p1_2, "pass_soft_uncorr_thin")

	p2.SetTitle("Passing AllQQ >= 0.95 Photon pT")
	p2.SetXTitle("Photon pT")
	ofile.WriteObject(p2, "pass_photon_pt")

	p3.SetTitle("Passing AllQQ >= 0.95 Jet pT")
	p3.SetXTitle("Jet pT")
	ofile.WriteObject(p3, "pass_jet_pt")
	
	p3_1.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT")
	p3_1.SetXTitle("Jet pT")
	ofile.WriteObject(p3_1, "thin_pass_jet_pt")
	

	p4.SetTitle("Passing AllQQ >= 0.95 Rho")
	p4.SetXTitle("Rho")
	ofile.WriteObject(p4, "pass_rho")

	p5.SetTitle("Passing AllQQ >= 0.95 Photon Eta")
	p5.SetXTitle("Photon Eta")
	ofile.WriteObject(p5, "pass_photon_eta")

	p6.SetTitle("Passing AllQQ >= 0.95 Jet Eta")
	p6.SetXTitle("Jet Eta")
	ofile.WriteObject(p6, "pass_jet_eta")

	f1.SetTitle("Failing AllQQ < 0.95 Softdrop Mass")
	f1.SetXTitle("Softdrop Mass")
	ofile.WriteObject(f1, "fail_soft")

        f1_1.SetTitle("Failing AllQQ < 0.95 Softdrop Mass")
        f1_1.SetXTitle("Softdrop Mass")
        ofile.WriteObject(f1_1, "fail_soft_thin")

        f1_2.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass")
        f1_2.SetXTitle("Softdrop Mass")
        ofile.WriteObject(f1_2, "fail_soft_uncorr_thin")

	f2.SetTitle("Failing AllQQ < 0.95 Photon pT")
	f2.SetXTitle("Photon pT")
	ofile.WriteObject(f2, "fail_photon_pt")

	f3.SetTitle("Failing AllQQ < 0.95 Jet pT")
	f3.SetXTitle("Jet pT")
	ofile.WriteObject(f3, "fail_jet_pt")
	
	f3_1.SetTitle("Thin Failing AllQQ < 0.95 Jet pT")
	f3_1.SetXTitle("Jet pT")
	ofile.WriteObject(f3_1, "thin_fail_jet_pt")

	f4.SetTitle("Failing AllQQ < 0.95 Rho")
	f4.SetXTitle("Rho")
	ofile.WriteObject(f4, "fail_rho")

	f5.SetTitle("Failing AllQQ < 0.95 Photon Eta")
	f5.SetXTitle("Photon Eta")
	ofile.WriteObject(f5, "fail_photon_eta")

	f6.SetTitle("Failing AllQQ < 0.95 Jet Eta")
	f6.SetXTitle("Jet Eta")
	ofile.WriteObject(f6, "fail_jet_eta")


	# Retrain
	p1_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass")
	p1_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(p1_r, "pass_soft_r")

        p1_1_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass")
        p1_1_r.SetXTitle("Softdrop Mass")
        ofile.WriteObject(p1_1_r, "pass_soft_thin_r")

        p1_2_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass")
        p1_2_r.SetXTitle("Softdrop Mass")
        ofile.WriteObject(p1_2_r, "pass_soft_uncorr_thin_r")

	p2_r.SetTitle("Passing Retrain AllQQ >= 0.15 Photon pT")
	p2_r.SetXTitle("Photon pT")
	ofile.WriteObject(p2_r, "pass_photon_pt_r")

	p3_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT")
	p3_r.SetXTitle("Jet pT")
	ofile.WriteObject(p3_r, "pass_jet_pt_r")
	
	p3_1_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT")
	p3_1_r.SetXTitle("Jet pT")
	ofile.WriteObject(p3_1_r, "thin_pass_jet_pt_r")
	
	p4_r.SetTitle("Passing Retrain AllQQ >= 0.15 Rho")
	p4_r.SetXTitle("Rho")
	ofile.WriteObject(p4_r, "pass_rho_r")

	p5_r.SetTitle("Passing Retrain AllQQ >= 0.15 Photon Eta")
	p5_r.SetXTitle("Photon Eta")
	ofile.WriteObject(p5_r, "pass_photon_eta_r")

	p6_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet Eta")
	p6_r.SetXTitle("Jet Eta")
	ofile.WriteObject(p6_r, "pass_jet_eta_r")

	f1_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass")
	f1_r.SetXTitle("Softdrop Mass")
	ofile.WriteObject(f1_r, "fail_soft_r")

        f1_1_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass")
        f1_1_r.SetXTitle("Softdrop Mass")
        ofile.WriteObject(f1_1_r, "fail_soft_thin_r")

        f1_2_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass")
        f1_2_r.SetXTitle("Softdrop Mass")
        ofile.WriteObject(f1_2_r, "fail_soft_uncorr_thin_r")

	f2_r.SetTitle("Failing Retrain AllQQ < 0.15 Photon pT")
	f2_r.SetXTitle("Photon pT")
	ofile.WriteObject(f2_r, "fail_photon_pt_r")

	f3_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT")
	f3_r.SetXTitle("Jet pT")
	ofile.WriteObject(f3_r, "fail_jet_pt_r")
	
	f3_1_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT")
	f3_1_r.SetXTitle("Jet pT")
	ofile.WriteObject(f3_1_r, "thin_fail_jet_pt_r")

	f4_r.SetTitle("Failing Retrain AllQQ < 0.15 Rho")
	f4_r.SetXTitle("Rho")
	ofile.WriteObject(f4_r, "fail_rho_r")

	f5_r.SetTitle("Failing Retrain AllQQ < 0.15 Photon Eta")
	f5_r.SetXTitle("Photon Eta")
	ofile.WriteObject(f5_r, "fail_photon_eta_r")

	f6_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet Eta")
	f6_r.SetXTitle("Jet Eta")
	ofile.WriteObject(f6_r, "fail_jet_eta_r")


	
	# Saving Systematics Histograms
        if sample[3] == "mc" or sample[3] == "GJ" or sample[3] == "QCD":
		h2_puUp.SetTitle("Softdrop Mass PileUp Up")
		h2_puUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(h2_puUp, "softdrop_puUp")

        	h2_1_puUp.SetTitle("Thin Softdrop Mass PileUp Up")
        	h2_1_puUp.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_1_puUp, "thin_softdrop_puUp")

        	h2_2_puUp.SetTitle("Thin (Uncorrected) Softdrop Mass PileUp Up")
        	h2_2_puUp.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_2_puUp, "thin_uncorr_softdrop_puUp")
	
		h5_puUp.SetTitle("Jet pT PileUp Up")
		h5_puUp.SetXTitle("Jet pT")
		ofile.WriteObject(h5_puUp, "jet_pt_puUp")

		h5_1_puUp.SetTitle("Thin Jet pT PileUp Up")
		h5_1_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h5_1_puUp, "thin_jet_pt_puUp")
        
		h6_puUp.SetTitle("Number of Good Reconstructed Primary Verticies PileUp Up")
        	h6_puUp.SetXTitle("Good Primary Verticies")
        	ofile.WriteObject(h6_puUp, "npvs_Good_puUp")
	
		p1_puUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass PileUp Up")
		p1_puUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_puUp, "pass_soft_puUp")

	        p1_1_puUp.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass PileUp Up")
	        p1_1_puUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_puUp, "pass_soft_thin_puUp")

	        p1_2_puUp.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass PileUp Up")
	        p1_2_puUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_puUp, "pass_soft_uncorr_thin_puUp")
	
		p3_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT PileUp Up")
		p3_puUp.SetXTitle("Jet pT")
		ofile.WriteObject(p3_puUp, "pass_jet_pt_puUp")
	
		p3_1_puUp.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT PileUp Up")
		p3_1_puUp.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_puUp, "thin_pass_jet_pt_puUp")

		f1_puUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Up")
		f1_puUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_puUp, "fail_soft_puUp")

		f1_1_puUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Up")
	        f1_1_puUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_puUp, "fail_soft_thin_puUp")

	        f1_2_puUp.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass PileUp Up")
	        f1_2_puUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_puUp, "fail_soft_uncorr_thin_puUp")
	
		f3_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT PileUp Up")
		f3_puUp.SetXTitle("Jet pT")
		ofile.WriteObject(f3_puUp, "fail_jet_pt_puUp")
	
		f3_1_puUp.SetTitle("Thin Failing AllQQ < 0.95 Jet pT PileUp Up")
		f3_1_puUp.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_puUp, "thin_fail_jet_pt_puUp")
		
		h41_w_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h41_w_puUp.SetYTitle("Softdrop Mass")
        	h41_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_puUp, "jet_pt_soft_pass_wide8_wide_puUp")

        	h42_w_puUp.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Up")
        	h42_w_puUp.SetYTitle("Softdrop Mass")
        	h42_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h42_w_puUp, "jet_pt_soft_total_wide8_wide_puUp")

        	h43_w_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h43_w_puUp.SetYTitle("Softdrop Mass")
        	h43_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_puUp, "jet_pt_soft_fail_wide8_wide_puUp")
		
		# New 2018 pT Binning        
		h59_w_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h59_w_puUp.SetYTitle("Softdrop Mass")
        	h59_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h59_w_puUp, "jet_pt_soft_pass_wide8_wide_puUp")

        	h60_w_puUp.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Up")
        	h60_w_puUp.SetYTitle("Softdrop Mass")
        	h60_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h60_w_puUp, "jet_pt_soft_total_wide8_wide_puUp")

        	h61_w_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h61_w_puUp.SetYTitle("Softdrop Mass")
        	h61_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h61_w_puUp, "jet_pt_soft_fail_wide8_wide_puUp")

		h62_w_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h62_w_puUp.SetYTitle("Softdrop Mass")
        	h62_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h62_w_puUp, "jet_pt_soft_pass_wide9_wide_puUp")

        	h63_w_puUp.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Up")
        	h63_w_puUp.SetYTitle("Softdrop Mass")
        	h63_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h63_w_puUp, "jet_pt_soft_total_wide9_wide_puUp")

        	h64_w_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h64_w_puUp.SetYTitle("Softdrop Mass")
        	h64_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h64_w_puUp, "jet_pt_soft_fail_wide9_wide_puUp")
		
		h65_w_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h65_w_puUp.SetYTitle("Softdrop Mass")
        	h65_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h65_w_puUp, "jet_pt_soft_pass_wide10_wide_puUp")

        	h66_w_puUp.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Up")
        	h66_w_puUp.SetYTitle("Softdrop Mass")
        	h66_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h66_w_puUp, "jet_pt_soft_total_wide10_wide_puUp")

        	h67_w_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h67_w_puUp.SetYTitle("Softdrop Mass")
        	h67_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h67_w_puUp, "jet_pt_soft_fail_wide10_wide_puUp")

		h68_w_puUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h68_w_puUp.SetYTitle("Softdrop Mass")
        	h68_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h68_w_puUp, "jet_pt_soft_pass_wide11_wide_puUp")

        	h69_w_puUp.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Up")
        	h69_w_puUp.SetYTitle("Softdrop Mass")
        	h69_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h69_w_puUp, "jet_pt_soft_total_wide11_wide_puUp")

        	h70_w_puUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Up")
        	h70_w_puUp.SetYTitle("Softdrop Mass")
        	h70_w_puUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h70_w_puUp, "jet_pt_soft_fail_wide11_wide_puUp")

		h59_w_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h59_w_puDown.SetYTitle("Softdrop Mass")
        	h59_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h59_w_puDown, "jet_pt_soft_pass_wide8_wide_puDown")

        	h60_w_puDown.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Down")
        	h60_w_puDown.SetYTitle("Softdrop Mass")
        	h60_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h60_w_puDown, "jet_pt_soft_total_wide8_wide_puDown")

        	h61_w_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h61_w_puDown.SetYTitle("Softdrop Mass")
        	h61_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h61_w_puDown, "jet_pt_soft_fail_wide8_wide_puDown")

		h62_w_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h62_w_puDown.SetYTitle("Softdrop Mass")
        	h62_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h62_w_puDown, "jet_pt_soft_pass_wide9_wide_puDown")

        	h63_w_puDown.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Down")
        	h63_w_puDown.SetYTitle("Softdrop Mass")
        	h63_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h63_w_puDown, "jet_pt_soft_total_wide9_wide_puDown")

        	h64_w_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h64_w_puDown.SetYTitle("Softdrop Mass")
        	h64_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h64_w_puDown, "jet_pt_soft_fail_wide9_wide_puDown")
		
		h65_w_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h65_w_puDown.SetYTitle("Softdrop Mass")
        	h65_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h65_w_puDown, "jet_pt_soft_pass_wide10_wide_puDown")

        	h66_w_puDown.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Down")
        	h66_w_puDown.SetYTitle("Softdrop Mass")
        	h66_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h66_w_puDown, "jet_pt_soft_total_wide10_wide_puDown")

        	h67_w_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h67_w_puDown.SetYTitle("Softdrop Mass")
        	h67_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h67_w_puDown, "jet_pt_soft_fail_wide10_wide_puDown")

		h68_w_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h68_w_puDown.SetYTitle("Softdrop Mass")
        	h68_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h68_w_puDown, "jet_pt_soft_pass_wide11_wide_puDown")

        	h69_w_puDown.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Down")
        	h69_w_puDown.SetYTitle("Softdrop Mass")
        	h69_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h69_w_puDown, "jet_pt_soft_total_wide11_wide_puDown")

        	h70_w_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h70_w_puDown.SetYTitle("Softdrop Mass")
        	h70_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h70_w_puDown, "jet_pt_soft_fail_wide11_wide_puDown")

		h59_w_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h59_w_jerUp.SetYTitle("Softdrop Mass")
        	h59_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h59_w_jerUp, "jet_pt_soft_pass_wide8_wide_jerUp")

        	h60_w_jerUp.SetTitle("Total Jet pT vs. Softdrop Mass JER Up")
        	h60_w_jerUp.SetYTitle("Softdrop Mass")
        	h60_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h60_w_jerUp, "jet_pt_soft_total_wide8_wide_jerUp")

        	h61_w_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h61_w_jerUp.SetYTitle("Softdrop Mass")
        	h61_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h61_w_jerUp, "jet_pt_soft_fail_wide8_wide_jerUp")

		h62_w_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h62_w_jerUp.SetYTitle("Softdrop Mass")
        	h62_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h62_w_jerUp, "jet_pt_soft_pass_wide9_wide_jerUp")

        	h63_w_jerUp.SetTitle("Total Jet pT vs. Softdrop Mass JER Up")
        	h63_w_jerUp.SetYTitle("Softdrop Mass")
        	h63_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h63_w_jerUp, "jet_pt_soft_total_wide9_wide_jerUp")

        	h64_w_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h64_w_jerUp.SetYTitle("Softdrop Mass")
        	h64_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h64_w_jerUp, "jet_pt_soft_fail_wide9_wide_jerUp")
		
		h65_w_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h65_w_jerUp.SetYTitle("Softdrop Mass")
        	h65_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h65_w_jerUp, "jet_pt_soft_pass_wide10_wide_jerUp")

        	h66_w_jerUp.SetTitle("Total Jet pT vs. Softdrop Mass JER Up")
        	h66_w_jerUp.SetYTitle("Softdrop Mass")
        	h66_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h66_w_jerUp, "jet_pt_soft_total_wide10_wide_jerUp")

        	h67_w_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h67_w_jerUp.SetYTitle("Softdrop Mass")
        	h67_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h67_w_jerUp, "jet_pt_soft_fail_wide10_wide_jerUp")

		h68_w_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h68_w_jerUp.SetYTitle("Softdrop Mass")
        	h68_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h68_w_jerUp, "jet_pt_soft_pass_wide11_wide_jerUp")

        	h69_w_jerUp.SetTitle("Total Jet pT vs. Softdrop Mass JER Up")
        	h69_w_jerUp.SetYTitle("Softdrop Mass")
        	h69_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h69_w_jerUp, "jet_pt_soft_total_wide11_wide_jerUp")

        	h70_w_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h70_w_jerUp.SetYTitle("Softdrop Mass")
        	h70_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h70_w_jerUp, "jet_pt_soft_fail_wide11_wide_jerUp")

		h59_w_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h59_w_jerDown.SetYTitle("Softdrop Mass")
        	h59_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h59_w_jerDown, "jet_pt_soft_pass_wide8_wide_jerDown")

        	h60_w_jerDown.SetTitle("Total Jet pT vs. Softdrop Mass JER Down")
        	h60_w_jerDown.SetYTitle("Softdrop Mass")
        	h60_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h60_w_jerDown, "jet_pt_soft_total_wide8_wide_jerDown")

        	h61_w_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h61_w_jerDown.SetYTitle("Softdrop Mass")
        	h61_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h61_w_jerDown, "jet_pt_soft_fail_wide8_wide_jerDown")

		h62_w_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h62_w_jerDown.SetYTitle("Softdrop Mass")
        	h62_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h62_w_jerDown, "jet_pt_soft_pass_wide9_wide_jerDown")

        	h63_w_jerDown.SetTitle("Total Jet pT vs. Softdrop Mass JER Down")
        	h63_w_jerDown.SetYTitle("Softdrop Mass")
        	h63_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h63_w_jerDown, "jet_pt_soft_total_wide9_wide_jerDown")

        	h64_w_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h64_w_jerDown.SetYTitle("Softdrop Mass")
        	h64_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h64_w_jerDown, "jet_pt_soft_fail_wide9_wide_jerDown")
		
		h65_w_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h65_w_jerDown.SetYTitle("Softdrop Mass")
        	h65_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h65_w_jerDown, "jet_pt_soft_pass_wide10_wide_jerDown")

        	h66_w_jerDown.SetTitle("Total Jet pT vs. Softdrop Mass JER Down")
        	h66_w_jerDown.SetYTitle("Softdrop Mass")
        	h66_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h66_w_jerDown, "jet_pt_soft_total_wide10_wide_jerDown")

        	h67_w_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h67_w_jerDown.SetYTitle("Softdrop Mass")
        	h67_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h67_w_jerDown, "jet_pt_soft_fail_wide10_wide_jerDown")

		h68_w_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h68_w_jerDown.SetYTitle("Softdrop Mass")
        	h68_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h68_w_jerDown, "jet_pt_soft_pass_wide11_wide_jerDown")

        	h69_w_jerDown.SetTitle("Total Jet pT vs. Softdrop Mass JER Down")
        	h69_w_jerDown.SetYTitle("Softdrop Mass")
        	h69_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h69_w_jerDown, "jet_pt_soft_total_wide11_wide_jerDown")

        	h70_w_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h70_w_jerDown.SetYTitle("Softdrop Mass")
        	h70_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h70_w_jerDown, "jet_pt_soft_fail_wide11_wide_jerDown")

		h59_w_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h59_w_jesUp.SetYTitle("Softdrop Mass")
        	h59_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h59_w_jesUp, "jet_pt_soft_pass_wide8_wide_jesUp")

        	h60_w_jesUp.SetTitle("Total Jet pT vs. Softdrop Mass JES Up")
        	h60_w_jesUp.SetYTitle("Softdrop Mass")
        	h60_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h60_w_jesUp, "jet_pt_soft_total_wide8_wide_jesUp")

        	h61_w_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h61_w_jesUp.SetYTitle("Softdrop Mass")
        	h61_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h61_w_jesUp, "jet_pt_soft_fail_wide8_wide_jesUp")

		h62_w_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h62_w_jesUp.SetYTitle("Softdrop Mass")
        	h62_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h62_w_jesUp, "jet_pt_soft_pass_wide9_wide_jesUp")

        	h63_w_jesUp.SetTitle("Total Jet pT vs. Softdrop Mass JES Up")
        	h63_w_jesUp.SetYTitle("Softdrop Mass")
        	h63_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h63_w_jesUp, "jet_pt_soft_total_wide9_wide_jesUp")

        	h64_w_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h64_w_jesUp.SetYTitle("Softdrop Mass")
        	h64_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h64_w_jesUp, "jet_pt_soft_fail_wide9_wide_jesUp")
		
		h65_w_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h65_w_jesUp.SetYTitle("Softdrop Mass")
        	h65_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h65_w_jesUp, "jet_pt_soft_pass_wide10_wide_jesUp")

        	h66_w_jesUp.SetTitle("Total Jet pT vs. Softdrop Mass JES Up")
        	h66_w_jesUp.SetYTitle("Softdrop Mass")
        	h66_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h66_w_jesUp, "jet_pt_soft_total_wide10_wide_jesUp")

        	h67_w_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h67_w_jesUp.SetYTitle("Softdrop Mass")
        	h67_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h67_w_jesUp, "jet_pt_soft_fail_wide10_wide_jesUp")

		h68_w_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h68_w_jesUp.SetYTitle("Softdrop Mass")
        	h68_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h68_w_jesUp, "jet_pt_soft_pass_wide11_wide_jesUp")

        	h69_w_jesUp.SetTitle("Total Jet pT vs. Softdrop Mass JES Up")
        	h69_w_jesUp.SetYTitle("Softdrop Mass")
        	h69_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h69_w_jesUp, "jet_pt_soft_total_wide11_wide_jesUp")

        	h70_w_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h70_w_jesUp.SetYTitle("Softdrop Mass")
        	h70_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h70_w_jesUp, "jet_pt_soft_fail_wide11_wide_jesUp")

		h59_w_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h59_w_jesDown.SetYTitle("Softdrop Mass")
        	h59_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h59_w_jesDown, "jet_pt_soft_pass_wide8_wide_jesDown")

        	h60_w_jesDown.SetTitle("Total Jet pT vs. Softdrop Mass JES Down")
        	h60_w_jesDown.SetYTitle("Softdrop Mass")
        	h60_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h60_w_jesDown, "jet_pt_soft_total_wide8_wide_jesDown")

        	h61_w_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h61_w_jesDown.SetYTitle("Softdrop Mass")
        	h61_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h61_w_jesDown, "jet_pt_soft_fail_wide8_wide_jesDown")

		h62_w_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h62_w_jesDown.SetYTitle("Softdrop Mass")
        	h62_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h62_w_jesDown, "jet_pt_soft_pass_wide9_wide_jesDown")

        	h63_w_jesDown.SetTitle("Total Jet pT vs. Softdrop Mass JES Down")
        	h63_w_jesDown.SetYTitle("Softdrop Mass")
        	h63_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h63_w_jesDown, "jet_pt_soft_total_wide9_wide_jesDown")

        	h64_w_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h64_w_jesDown.SetYTitle("Softdrop Mass")
        	h64_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h64_w_jesDown, "jet_pt_soft_fail_wide9_wide_jesDown")
		
		h65_w_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h65_w_jesDown.SetYTitle("Softdrop Mass")
        	h65_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h65_w_jesDown, "jet_pt_soft_pass_wide10_wide_jesDown")

        	h66_w_jesDown.SetTitle("Total Jet pT vs. Softdrop Mass JES Down")
        	h66_w_jesDown.SetYTitle("Softdrop Mass")
        	h66_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h66_w_jesDown, "jet_pt_soft_total_wide10_wide_jesDown")

        	h67_w_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h67_w_jesDown.SetYTitle("Softdrop Mass")
        	h67_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h67_w_jesDown, "jet_pt_soft_fail_wide10_wide_jesDown")

		h68_w_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h68_w_jesDown.SetYTitle("Softdrop Mass")
        	h68_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h68_w_jesDown, "jet_pt_soft_pass_wide11_wide_jesDown")

        	h69_w_jesDown.SetTitle("Total Jet pT vs. Softdrop Mass JES Down")
        	h69_w_jesDown.SetYTitle("Softdrop Mass")
        	h69_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h69_w_jesDown, "jet_pt_soft_total_wide11_wide_jesDown")

        	h70_w_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h70_w_jesDown.SetYTitle("Softdrop Mass")
        	h70_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h70_w_jesDown, "jet_pt_soft_fail_wide11_wide_jesDown")
		
		
		h2_puDown.SetTitle("Softdrop Mass PileUp Down")
		h2_puDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(h2_puDown, "softdrop_puDown")

        	h2_1_puDown.SetTitle("Thin Softdrop Mass PileUp Down")
        	h2_1_puDown.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_1_puDown, "thin_softdrop_puDown")

        	h2_2_puDown.SetTitle("Thin (Uncorrected) Softdrop Mass PileUp Down")
        	h2_2_puDown.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_2_puDown, "thin_uncorr_softdrop_puDown")
	
		h5_puDown.SetTitle("Jet pT PileUp Down")
		h5_puDown.SetXTitle("Jet pT")
		ofile.WriteObject(h5_puDown, "jet_pt_puDown")

		h5_1_puDown.SetTitle("Thin Jet pT PileUp Down")
		h5_1_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h5_1_puDown, "thin_jet_pt_puDown")
	
		h6_puDown.SetTitle("Number of Good Reconstructed Primary Verticies PileUp Down")
        	h6_puDown.SetXTitle("Good Primary Verticies")
        	ofile.WriteObject(h6_puDown, "npvs_Good_puDown")
		
		p1_puDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass PileUp Down")
		p1_puDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_puDown, "pass_soft_puDown")

	        p1_1_puDown.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass PileUp Down")
	        p1_1_puDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_puDown, "pass_soft_thin_puDown")

	        p1_2_puDown.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass PileUp Down")
	        p1_2_puDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_puDown, "pass_soft_uncorr_thin_puDown")
	
		p3_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT PileUp Down")
		p3_puDown.SetXTitle("Jet pT")
		ofile.WriteObject(p3_puDown, "pass_jet_pt_puDown")
	
		p3_1_puDown.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT PileUp Down")
		p3_1_puDown.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_puDown, "thin_pass_jet_pt_puDown")

		f1_puDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Down")
		f1_puDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_puDown, "fail_soft_puDown")

		f1_1_puDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass PileUp Down")
	        f1_1_puDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_puDown, "fail_soft_thin_puDown")

	        f1_2_puDown.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass PileUp Down")
	        f1_2_puDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_puDown, "fail_soft_uncorr_thin_puDown")
	
		f3_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT PileUp Down")
		f3_puDown.SetXTitle("Jet pT")
		ofile.WriteObject(f3_puDown, "fail_jet_pt_puDown")
	
		f3_1_puDown.SetTitle("Thin Failing AllQQ < 0.95 Jet pT PileUp Down")
		f3_1_puDown.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_puDown, "thin_fail_jet_pt_puDown")
		
		h41_w_puDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h41_w_puDown.SetYTitle("Softdrop Mass")
        	h41_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_puDown, "jet_pt_soft_pass_wide8_wide_puDown")

        	h42_w_puDown.SetTitle("Total Jet pT vs. Softdrop Mass PileUp Down")
        	h42_w_puDown.SetYTitle("Softdrop Mass")
        	h42_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h42_w_puDown, "jet_pt_soft_total_wide8_wide_puDown")

        	h43_w_puDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass PileUp Down")
        	h43_w_puDown.SetYTitle("Softdrop Mass")
        	h43_w_puDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_puDown, "jet_pt_soft_fail_wide8_wide_puDown")
		
		
		h2_jerUp.SetTitle("Softdrop Mass JER Up")
		h2_jerUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(h2_jerUp, "softdrop_jerUp")

        	h2_1_jerUp.SetTitle("Thin Softdrop Mass JER Up")
        	h2_1_jerUp.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_1_jerUp, "thin_softdrop_jerUp")

        	h2_2_jerUp.SetTitle("Thin (Uncorrected) Softdrop Mass JER Up")
        	h2_2_jerUp.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_2_jerUp, "thin_uncorr_softdrop_jerUp")
	
		h5_jerUp.SetTitle("Jet pT JER Up")
		h5_jerUp.SetXTitle("Jet pT")
		ofile.WriteObject(h5_jerUp, "jet_pt_jerUp")

		h5_1_jerUp.SetTitle("Thin Jet pT JER Up")
		h5_1_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h5_1_jerUp, "thin_jet_pt_jerUp")
	
		p1_jerUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Up")
		p1_jerUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jerUp, "pass_soft_jerUp")

	        p1_1_jerUp.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass JER Up")
	        p1_1_jerUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jerUp, "pass_soft_thin_jerUp")

	        p1_2_jerUp.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Up")
	        p1_2_jerUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jerUp, "pass_soft_uncorr_thin_jerUp")
	
		p3_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT JER Up")
		p3_jerUp.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jerUp, "pass_jet_pt_jerUp")
	
		p3_1_jerUp.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JER Up")
		p3_1_jerUp.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jerUp, "thin_pass_jet_pt_jerUp")

		f1_jerUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Up")
		f1_jerUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jerUp, "fail_soft_jerUp")

		f1_1_jerUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Up")
	        f1_1_jerUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jerUp, "fail_soft_thin_jerUp")

	        f1_2_jerUp.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Up")
	        f1_2_jerUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jerUp, "fail_soft_uncorr_thin_jerUp")
	
		f3_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT JER Up")
		f3_jerUp.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jerUp, "fail_jet_pt_jerUp")
	
		f3_1_jerUp.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JER Up")
		f3_1_jerUp.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jerUp, "thin_fail_jet_pt_jerUp")
		
		h41_w_jerUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h41_w_jerUp.SetYTitle("Softdrop Mass")
        	h41_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jerUp, "jet_pt_soft_pass_wide8_wide_jerUp")

        	h42_w_jerUp.SetTitle("Total Jet pT vs. Softdrop Mass JER Up")
        	h42_w_jerUp.SetYTitle("Softdrop Mass")
        	h42_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h42_w_jerUp, "jet_pt_soft_total_wide8_wide_jerUp")

        	h43_w_jerUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Up")
        	h43_w_jerUp.SetYTitle("Softdrop Mass")
        	h43_w_jerUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jerUp, "jet_pt_soft_fail_wide8_wide_jerUp")
		
		
		h2_jerDown.SetTitle("Softdrop Mass JER Down")
		h2_jerDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(h2_jerDown, "softdrop_jerDown")

        	h2_1_jerDown.SetTitle("Thin Softdrop Mass JER Down")
        	h2_1_jerDown.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_1_jerDown, "thin_softdrop_jerDown")

        	h2_2_jerDown.SetTitle("Thin (Uncorrected) Softdrop Mass JER Down")
        	h2_2_jerDown.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_2_jerDown, "thin_uncorr_softdrop_jerDown")
	
		h5_jerDown.SetTitle("Jet pT JER Down")
		h5_jerDown.SetXTitle("Jet pT")
		ofile.WriteObject(h5_jerDown, "jet_pt_jerDown")

		h5_1_jerDown.SetTitle("Thin Jet pT JER Down")
		h5_1_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h5_1_jerDown, "thin_jet_pt_jerDown")
	
		p1_jerDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JER Down")
		p1_jerDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jerDown, "pass_soft_jerDown")

	        p1_1_jerDown.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass JER Down")
	        p1_1_jerDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jerDown, "pass_soft_thin_jerDown")

	        p1_2_jerDown.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JER Down")
	        p1_2_jerDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jerDown, "pass_soft_uncorr_thin_jerDown")
	
		p3_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT JER Down")
		p3_jerDown.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jerDown, "pass_jet_pt_jerDown")
	
		p3_1_jerDown.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JER Down")
		p3_1_jerDown.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jerDown, "thin_pass_jet_pt_jerDown")

		f1_jerDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Down")
		f1_jerDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jerDown, "fail_soft_jerDown")

		f1_1_jerDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JER Down")
	        f1_1_jerDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jerDown, "fail_soft_thin_jerDown")

	        f1_2_jerDown.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JER Down")
	        f1_2_jerDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jerDown, "fail_soft_uncorr_thin_jerDown")
	
		f3_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT JER Down")
		f3_jerDown.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jerDown, "fail_jet_pt_jerDown")
	
		f3_1_jerDown.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JER Down")
		f3_1_jerDown.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jerDown, "thin_fail_jet_pt_jerDown")
		
		h41_w_jerDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h41_w_jerDown.SetYTitle("Softdrop Mass")
        	h41_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jerDown, "jet_pt_soft_pass_wide8_wide_jerDown")

        	h42_w_jerDown.SetTitle("Total Jet pT vs. Softdrop Mass JER Down")
        	h42_w_jerDown.SetYTitle("Softdrop Mass")
        	h42_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h42_w_jerDown, "jet_pt_soft_total_wide8_wide_jerDown")

        	h43_w_jerDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JER Down")
        	h43_w_jerDown.SetYTitle("Softdrop Mass")
        	h43_w_jerDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jerDown, "jet_pt_soft_fail_wide8_wide_jerDown")
		
		
		h2_jesUp.SetTitle("Softdrop Mass JES Up")
		h2_jesUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(h2_jesUp, "softdrop_jesUp")

        	h2_1_jesUp.SetTitle("Thin Softdrop Mass JES Up")
        	h2_1_jesUp.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_1_jesUp, "thin_softdrop_jesUp")

        	h2_2_jesUp.SetTitle("Thin (Uncorrected) Softdrop Mass JES Up")
        	h2_2_jesUp.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_2_jesUp, "thin_uncorr_softdrop_jesUp")
	
		h5_jesUp.SetTitle("Jet pT JES Up")
		h5_jesUp.SetXTitle("Jet pT")
		ofile.WriteObject(h5_jesUp, "jet_pt_jesUp")

		h5_1_jesUp.SetTitle("Thin Jet pT JES Up")
		h5_1_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h5_1_jesUp, "thin_jet_pt_jesUp")
	
		p1_jesUp.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JES Up")
		p1_jesUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jesUp, "pass_soft_jesUp")

	        p1_1_jesUp.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass JES Up")
	        p1_1_jesUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jesUp, "pass_soft_thin_jesUp")

	        p1_2_jesUp.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JES Up")
	        p1_2_jesUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jesUp, "pass_soft_uncorr_thin_jesUp")
	
		p3_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT JES Up")
		p3_jesUp.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jesUp, "pass_jet_pt_jesUp")
	
		p3_1_jesUp.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JES Up")
		p3_1_jesUp.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jesUp, "thin_pass_jet_pt_jesUp")

		f1_jesUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JES Up")
		f1_jesUp.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jesUp, "fail_soft_jesUp")

		f1_1_jesUp.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JES Up")
	        f1_1_jesUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jesUp, "fail_soft_thin_jesUp")

	        f1_2_jesUp.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JES Up")
	        f1_2_jesUp.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jesUp, "fail_soft_uncorr_thin_jesUp")
	
		f3_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT JES Up")
		f3_jesUp.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jesUp, "fail_jet_pt_jesUp")
	
		f3_1_jesUp.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JES Up")
		f3_1_jesUp.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jesUp, "thin_fail_jet_pt_jesUp")
		
		h41_w_jesUp.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h41_w_jesUp.SetYTitle("Softdrop Mass")
        	h41_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jesUp, "jet_pt_soft_pass_wide8_wide_jesUp")

        	h42_w_jesUp.SetTitle("Total Jet pT vs. Softdrop Mass JES Up")
        	h42_w_jesUp.SetYTitle("Softdrop Mass")
        	h42_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h42_w_jesUp, "jet_pt_soft_total_wide8_wide_jesUp")

        	h43_w_jesUp.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Up")
        	h43_w_jesUp.SetYTitle("Softdrop Mass")
        	h43_w_jesUp.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jesUp, "jet_pt_soft_fail_wide8_wide_jesUp")
		
		
		h2_jesDown.SetTitle("Softdrop Mass JES Down")
		h2_jesDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(h2_jesDown, "softdrop_jesDown")

        	h2_1_jesDown.SetTitle("Thin Softdrop Mass JES Down")
        	h2_1_jesDown.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_1_jesDown, "thin_softdrop_jesDown")

        	h2_2_jesDown.SetTitle("Thin (Uncorrected) Softdrop Mass JES Down")
        	h2_2_jesDown.SetXTitle("Softdrop Mass")
        	ofile.WriteObject(h2_2_jesDown, "thin_uncorr_softdrop_jesDown")
	
		h5_jesDown.SetTitle("Jet pT JES Down")
		h5_jesDown.SetXTitle("Jet pT")
		ofile.WriteObject(h5_jesDown, "jet_pt_jesDown")

		h5_1_jesDown.SetTitle("Thin Jet pT JES Down")
		h5_1_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h5_1_jesDown, "thin_jet_pt_jesDown")
	
		p1_jesDown.SetTitle("Passing AllQQ >= 0.95 Softdrop Mass JES Down")
		p1_jesDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jesDown, "pass_soft_jesDown")

	        p1_1_jesDown.SetTitle("Thin Passing AllQQ >= 0.95 Softdrop Mass JES Down")
	        p1_1_jesDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jesDown, "pass_soft_thin_jesDown")

	        p1_2_jesDown.SetTitle("Thin (Uncorrected) Passing AllQQ >= 0.95 Softdrop Mass JES Down")
	        p1_2_jesDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jesDown, "pass_soft_uncorr_thin_jesDown")
	
		p3_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT JES Down")
		p3_jesDown.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jesDown, "pass_jet_pt_jesDown")
	
		p3_1_jesDown.SetTitle("Thin Passing AllQQ >= 0.95 Jet pT JES Down")
		p3_1_jesDown.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jesDown, "thin_pass_jet_pt_jesDown")

		f1_jesDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JES Down")
		f1_jesDown.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jesDown, "fail_soft_jesDown")

		f1_1_jesDown.SetTitle("Failing AllQQ < 0.95 Softdrop Mass JES Down")
	        f1_1_jesDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jesDown, "fail_soft_thin_jesDown")

	        f1_2_jesDown.SetTitle("Thin (Uncorrected) Failing AllQQ < 0.95 Softdrop Mass JES Down")
	        f1_2_jesDown.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jesDown, "fail_soft_uncorr_thin_jesDown")
	
		f3_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT JES Down")
		f3_jesDown.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jesDown, "fail_jet_pt_jesDown")
	
		f3_1_jesDown.SetTitle("Thin Failing AllQQ < 0.95 Jet pT JES Down")
		f3_1_jesDown.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jesDown, "thin_fail_jet_pt_jesDown")
		
		h41_w_jesDown.SetTitle("Passing AllQQ >= 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h41_w_jesDown.SetYTitle("Softdrop Mass")
        	h41_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jesDown, "jet_pt_soft_pass_wide8_wide_jesDown")

        	h42_w_jesDown.SetTitle("Total Jet pT vs. Softdrop Mass JES Down")
        	h42_w_jesDown.SetYTitle("Softdrop Mass")
        	h42_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h42_w_jesDown, "jet_pt_soft_total_wide8_wide_jesDown")

        	h43_w_jesDown.SetTitle("Failing AllQQ < 0.95 Jet pT vs. Softdrop Mass JES Down")
        	h43_w_jesDown.SetYTitle("Softdrop Mass")
        	h43_w_jesDown.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jesDown, "jet_pt_soft_fail_wide8_wide_jesDown")
		
		


		#Retrain
		p1_puUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up")
		p1_puUp_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_puUp_r, "pass_soft_puUp_r")

	        p1_1_puUp_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up")
	        p1_1_puUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_puUp_r, "pass_soft_thin_puUp_r")

	        p1_2_puUp_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Up")
	        p1_2_puUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_puUp_r, "pass_soft_uncorr_thin_puUp_r")
	
		p3_puUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT PileUp Up")
		p3_puUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_puUp_r, "pass_jet_pt_puUp_r")
	
		p3_1_puUp_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Up")
		p3_1_puUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_puUp_r, "thin_pass_jet_pt_puUp_r")

		f1_puUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up")
		f1_puUp_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_puUp_r, "fail_soft_puUp_r")

		f1_1_puUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up")
	        f1_1_puUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_puUp_r, "fail_soft_thin_puUp_r")

	        f1_2_puUp_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Up")
	        f1_2_puUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_puUp_r, "fail_soft_uncorr_thin_puUp_r")
	
		f3_puUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT PileUp Up")
		f3_puUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_puUp_r, "fail_jet_pt_puUp_r")
	
		f3_1_puUp_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Up")
		f3_1_puUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_puUp_r, "thin_fail_jet_pt_puUp_r")
		
		h41_w_puUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass PileUp Up")
        	h41_w_puUp_r.SetYTitle("Softdrop Mass")
        	h41_w_puUp_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_puUp_r, "jet_pt_soft_pass_wide8_wide_puUp_r")

        	h43_w_puUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass PileUp Up")
        	h43_w_puUp_r.SetYTitle("Softdrop Mass")
        	h43_w_puUp_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_puUp_r, "jet_pt_soft_fail_wide8_wide_puUp_r")
		
		p1_puDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down")
		p1_puDown_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_puDown_r, "pass_soft_puDown_r")

	        p1_1_puDown_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down")
	        p1_1_puDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_puDown_r, "pass_soft_thin_puDown_r")

	        p1_2_puDown_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass PileUp Down")
	        p1_2_puDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_puDown_r, "pass_soft_uncorr_thin_puDown_r")
	
		p3_puDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT PileUp Down")
		p3_puDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_puDown_r, "pass_jet_pt_puDown_r")
	
		p3_1_puDown_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT PileUp Down")
		p3_1_puDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_puDown_r, "thin_pass_jet_pt_puDown_r")

		f1_puDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down")
		f1_puDown_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_puDown_r, "fail_soft_puDown_r")

		f1_1_puDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down")
	        f1_1_puDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_puDown_r, "fail_soft_thin_puDown_r")

	        f1_2_puDown_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass PileUp Down")
	        f1_2_puDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_puDown_r, "fail_soft_uncorr_thin_puDown_r")
	
		f3_puDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT PileUp Down")
		f3_puDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_puDown_r, "fail_jet_pt_puDown_r")
	
		f3_1_puDown_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT PileUp Down")
		f3_1_puDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_puDown_r, "thin_fail_jet_pt_puDown_r")
		
		h41_w_puDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass PileUp Down")
        	h41_w_puDown_r.SetYTitle("Softdrop Mass")
        	h41_w_puDown_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_puDown_r, "jet_pt_soft_pass_wide8_wide_puDown_r")

        	h43_w_puDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass PileUp Down")
        	h43_w_puDown_r.SetYTitle("Softdrop Mass")
        	h43_w_puDown_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_puDown_r, "jet_pt_soft_fail_wide8_wide_puDown_r")
		
		p1_jerUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
		p1_jerUp_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jerUp_r, "pass_soft_jerUp_r")

	        p1_1_jerUp_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
	        p1_1_jerUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jerUp_r, "pass_soft_thin_jerUp_r")

	        p1_2_jerUp_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Up")
	        p1_2_jerUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jerUp_r, "pass_soft_uncorr_thin_jerUp_r")
	
		p3_jerUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT JER Up")
		p3_jerUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jerUp_r, "pass_jet_pt_jerUp_r")
	
		p3_1_jerUp_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Up")
		p3_1_jerUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jerUp_r, "thin_pass_jet_pt_jerUp_r")

		f1_jerUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
		f1_jerUp_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jerUp_r, "fail_soft_jerUp_r")

		f1_1_jerUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
	        f1_1_jerUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jerUp_r, "fail_soft_thin_jerUp_r")

	        f1_2_jerUp_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Up")
	        f1_2_jerUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jerUp_r, "fail_soft_uncorr_thin_jerUp_r")
	
		f3_jerUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JER Up")
		f3_jerUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jerUp_r, "fail_jet_pt_jerUp_r")
	
		f3_1_jerUp_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JER Up")
		f3_1_jerUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jerUp_r, "thin_fail_jet_pt_jerUp_r")
		
		h41_w_jerUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JER Up")
        	h41_w_jerUp_r.SetYTitle("Softdrop Mass")
        	h41_w_jerUp_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jerUp_r, "jet_pt_soft_pass_wide8_wide_jerUp_r")

        	h43_w_jerUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JER Up")
        	h43_w_jerUp_r.SetYTitle("Softdrop Mass")
        	h43_w_jerUp_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jerUp_r, "jet_pt_soft_fail_wide8_wide_jerUp_r")
		
		p1_jerDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
		p1_jerDown_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jerDown_r, "pass_soft_jerDown_r")

	        p1_1_jerDown_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
	        p1_1_jerDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jerDown_r, "pass_soft_thin_jerDown_r")

	        p1_2_jerDown_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JER Down")
	        p1_2_jerDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jerDown_r, "pass_soft_uncorr_thin_jerDown_r")
	
		p3_jerDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT JER Down")
		p3_jerDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jerDown_r, "pass_jet_pt_jerDown_r")
	
		p3_1_jerDown_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JER Down")
		p3_1_jerDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jerDown_r, "thin_pass_jet_pt_jerDown_r")

		f1_jerDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
		f1_jerDown_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jerDown_r, "fail_soft_jerDown_r")

		f1_1_jerDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
	        f1_1_jerDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jerDown_r, "fail_soft_thin_jerDown_r")

	        f1_2_jerDown_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JER Down")
	        f1_2_jerDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jerDown_r, "fail_soft_uncorr_thin_jerDown_r")
	
		f3_jerDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JER Down")
		f3_jerDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jerDown_r, "fail_jet_pt_jerDown_r")
	
		f3_1_jerDown_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JER Down")
		f3_1_jerDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jerDown_r, "thin_fail_jet_pt_jerDown_r")
		
		h41_w_jerDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JER Down")
        	h41_w_jerDown_r.SetYTitle("Softdrop Mass")
        	h41_w_jerDown_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jerDown_r, "jet_pt_soft_pass_wide8_wide_jerDown_r")

        	h43_w_jerDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JER Down")
        	h43_w_jerDown_r.SetYTitle("Softdrop Mass")
        	h43_w_jerDown_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jerDown_r, "jet_pt_soft_fail_wide8_wide_jerDown_r")
		
		p1_jesUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JES Up")
		p1_jesUp_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jesUp_r, "pass_soft_jesUp_r")

	        p1_1_jesUp_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JES Up")
	        p1_1_jesUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jesUp_r, "pass_soft_thin_jesUp_r")

	        p1_2_jesUp_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JES Up")
	        p1_2_jesUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jesUp_r, "pass_soft_uncorr_thin_jesUp_r")
	
		p3_jesUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT JES Up")
		p3_jesUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jesUp_r, "pass_jet_pt_jesUp_r")
	
		p3_1_jesUp_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JES Up")
		p3_1_jesUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jesUp_r, "thin_pass_jet_pt_jesUp_r")

		f1_jesUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JES Up")
		f1_jesUp_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jesUp_r, "fail_soft_jesUp_r")

		f1_1_jesUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JES Up")
	        f1_1_jesUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jesUp_r, "fail_soft_thin_jesUp_r")

	        f1_2_jesUp_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JES Up")
	        f1_2_jesUp_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jesUp_r, "fail_soft_uncorr_thin_jesUp_r")
	
		f3_jesUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JES Up")
		f3_jesUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jesUp_r, "fail_jet_pt_jesUp_r")
	
		f3_1_jesUp_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JES Up")
		f3_1_jesUp_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jesUp_r, "thin_fail_jet_pt_jesUp_r")
		
		h41_w_jesUp_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JES Up")
        	h41_w_jesUp_r.SetYTitle("Softdrop Mass")
        	h41_w_jesUp_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jesUp_r, "jet_pt_soft_pass_wide8_wide_jesUp_r")

        	h43_w_jesUp_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JES Up")
        	h43_w_jesUp_r.SetYTitle("Softdrop Mass")
        	h43_w_jesUp_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jesUp_r, "jet_pt_soft_fail_wide8_wide_jesUp_r")
		
		p1_jesDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Softdrop Mass JES Down")
		p1_jesDown_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(p1_jesDown_r, "pass_soft_jesDown_r")

	        p1_1_jesDown_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Softdrop Mass JES Down")
	        p1_1_jesDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_1_jesDown_r, "pass_soft_thin_jesDown_r")

	        p1_2_jesDown_r.SetTitle("Thin (Uncorrected) Passing Retrain AllQQ >= 0.15 Softdrop Mass JES Down")
	        p1_2_jesDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(p1_2_jesDown_r, "pass_soft_uncorr_thin_jesDown_r")
	
		p3_jesDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT JES Down")
		p3_jesDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_jesDown_r, "pass_jet_pt_jesDown_r")
	
		p3_1_jesDown_r.SetTitle("Thin Passing Retrain AllQQ >= 0.15 Jet pT JES Down")
		p3_1_jesDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(p3_1_jesDown_r, "thin_pass_jet_pt_jesDown_r")

		f1_jesDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JES Down")
		f1_jesDown_r.SetXTitle("Softdrop Mass")
		ofile.WriteObject(f1_jesDown_r, "fail_soft_jesDown_r")

		f1_1_jesDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Softdrop Mass JES Down")
	        f1_1_jesDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_1_jesDown_r, "fail_soft_thin_jesDown_r")

	        f1_2_jesDown_r.SetTitle("Thin (Uncorrected) Failing Retrain AllQQ < 0.15 Softdrop Mass JES Down")
	        f1_2_jesDown_r.SetXTitle("Softdrop Mass")
	        ofile.WriteObject(f1_2_jesDown_r, "fail_soft_uncorr_thin_jesDown_r")
	
		f3_jesDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT JES Down")
		f3_jesDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_jesDown_r, "fail_jet_pt_jesDown_r")
	
		f3_1_jesDown_r.SetTitle("Thin Failing Retrain AllQQ < 0.15 Jet pT JES Down")
		f3_1_jesDown_r.SetXTitle("Jet pT")
		ofile.WriteObject(f3_1_jesDown_r, "thin_fail_jet_pt_jesDown_r")
		
		h41_w_jesDown_r.SetTitle("Passing Retrain AllQQ >= 0.15 Jet pT vs. Softdrop Mass JES Down")
        	h41_w_jesDown_r.SetYTitle("Softdrop Mass")
        	h41_w_jesDown_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h41_w_jesDown_r, "jet_pt_soft_pass_wide8_wide_jesDown_r")

        	h43_w_jesDown_r.SetTitle("Failing Retrain AllQQ < 0.15 Jet pT vs. Softdrop Mass JES Down")
        	h43_w_jesDown_r.SetYTitle("Softdrop Mass")
        	h43_w_jesDown_r.SetXTitle("Jet pT")
        	ofile.WriteObject(h43_w_jesDown_r, "jet_pt_soft_fail_wide8_wide_jesDown_r")
		

	weighting = float(sample[1])
	#No cut, 10% cut, nphoton cut, njet cut, photon pT cut, jet pT cut, photon eta cut, jet eta cut, photon ID cut, Jet ID cut, Softdrop cut, Trigger cut, N2 cut, rho cut, dR cut, final, passing, failing
	#cut_vals = TVectorD(0, 17, nocut*weighting, npcut*weighting, njcut*weighting, ppt_pass*weighting, jpt_pass*weighting, peta_pass*weighting, jeta_pass*weighting, pid_pass*weighting, jid_pass*weighting, jsoft_pass*weighting, trig_pass*weighting, n2_pass*weighting, rho_pass*weighting, dR_pass*weighting, final*weighting, pass_pass*weighting, fail_pass*weighting)
#	cut_vals = TVectorF(0, 16)
#	cut_vals[0] = nocut*weighting
#	cut_vals[1] = npcut*weighting
#	cut_vals[2] = njcut*weighting
#	cut_vals[3] = ppt_pass*weighting
#	cut_vals[4] = jpt_pass*weighting
#	cut_vals[5] = peta_pass*weighting
#	cut_vals[6] = jeta_pass*weighting
#	cut_vals[7] = pid_pass*weighting
#	cut_vals[8] = jid_pass*weighting
#	cut_vals[9] = jsoft_pass*weighting
#	cut_vals[10] = trig_pass*weighting
#	cut_vals[11] = n2_pass*weighting
#	cut_vals[12] = rho_pass*weighting
#	cut_vals[13] = dR_pass*weighting
#	cut_vals[14] = final*weighting
#	cut_vals[15] = pass_pass*weighting
#	cut_vals[16] = fail_pass*weighting
#	ofile.WriteObject(cut_vals, "cut_vals")
	
	cut_vals = TH1F("cut_vals", "Cut Values", 30, 0, 30)
	cut_vals.SetBinContent(0,nocut*weighting)
	cut_vals.SetBinContent(2,npcut*weighting)
	cut_vals.SetBinContent(3,njcut*weighting)
	cut_vals.SetBinContent(4,ppt_pass*weighting)
	cut_vals.SetBinContent(5,jpt_pass*weighting)
	cut_vals.SetBinContent(6,peta_pass*weighting)
	cut_vals.SetBinContent(7,jeta_pass*weighting)
	cut_vals.SetBinContent(8,pid_pass*weighting)
	cut_vals.SetBinContent(9,jid_pass*weighting)
	cut_vals.SetBinContent(10,jsoft_pass*weighting)
	cut_vals.SetBinContent(11,trig_pass*weighting)
	cut_vals.SetBinContent(12,n2_pass*weighting)
	cut_vals.SetBinContent(13,rho_pass*weighting)
	cut_vals.SetBinContent(14,dR_pass*weighting)
	cut_vals.SetBinContent(15,final*weighting)
	cut_vals.SetBinContent(16,pass_pass*weighting)
	cut_vals.SetBinContent(17,fail_pass*weighting)
	cut_vals.SetBinContent(18,dir_prompt_pass*weighting)
	cut_vals.SetBinContent(19,final)
	cut_vals.SetBinContent(20,pass_pass)
	cut_vals.SetBinContent(21,fail_pass)
	cut_vals.SetBinContent(22,nocut)
	cut_vals.SetBinContent(23,pass_pass_r*weighting)
	cut_vals.SetBinContent(24,fail_pass_r*weighting)
	cut_vals.SetBinContent(25,pass_pass_r)
	cut_vals.SetBinContent(26,fail_pass_r)
	
	# Cleaning Up Cut Values, Note Cuts are cumulative
	cut_vals2 = TH1F("cut_vals2", "Cut Values (Cumulative Cuts)", 30, 0, 30)
	cut_vals2.SetBinContent(0,nocut) # Number of Events in sample (No Cuts)
	cut_vals2.SetBinContent(1,trig_pass) # Number of Events passing Trigger
	cut_vals2.SetBinContent(2,npcut) # Number of Events with at least 1 Photon present
	cut_vals2.SetBinContent(3,njcut) # Number of Events with at least 1 AK8 Jet present
	cut_vals2.SetBinContent(4,ppt_pass) # Number of Events with at least 1 photon with pT > 120 present
	cut_vals2.SetBinContent(5,dir_prompt_pass) # Number of Events passing direct prompt photon requirement (if relevant)
	cut_vals2.SetBinContent(6,jpt_pass) # Number of Events with at least 1 AK8 Jet with pT > 120 present
	cut_vals2.SetBinContent(7,peta_pass) # Number of Events with at least 1 photon with abs(eta) < 1.44
	cut_vals2.SetBinContent(8,jeta_pass) # Number of Events with at least 1 AK8 Jet with abs(eta) < 2.4 
	cut_vals2.SetBinContent(9,pid_pass) # Number of Events with at least 1 photon passing tight ID
	cut_vals2.SetBinContent(10,jid_pass) # Number of Events with at least 1 AK8 jet passing tight ID 
	cut_vals2.SetBinContent(11,jsoft_pass) # Number of Events with at least 1 AK8 jet with msoftdrop > 0
	cut_vals2.SetBinContent(12,rho_pass) # Number of Events with at least 1 AK8 jet with -7 < rho < -2
	cut_vals2.SetBinContent(13,dR_pass) # Number of Events passing dR >= 2.2 between photon and jet
	cut_vals2.SetBinContent(14,final) # Number of Events passing TTBar Veto cuts (PUPPI MET and AK4 BTag)
	cut_vals2.SetBinContent(15,pass_pass) # Number of Events passing PN Selection
	cut_vals2.SetBinContent(16,fail_pass) # Number of Events fassing PN Selection
	
	
	ofile.Write()
