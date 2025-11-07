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

#from future import division
def FindAndSetMax(*args):
        if len(args) == 1: args = args[0]
        maximum = 0.0
        for i in args:
                i.SetStats(0)
                t = i.GetMaximum()
                if t > maximum:
                        maximum = t
        for j in args:
                j.GetYaxis().SetRangeUser(1,maximum*1.35)#should be 1.35 (below as well)
                j.SetLineWidth(2)
        return maximum*1.35

def GoodPlotFormat(H, *args): # Handy little script for color/line/fill/point/etc...
        try: H.SetStats(0)
        except: print " ------------ [  No stats box found!  ]"
        if args[0] == 'thickline':
                H.SetLineColor(args[1])
                H.SetLineWidth(2)
        if args[0] == 'thinline':
                H.SetLineColor(args[1])
                H.SetLineWidth(1)
                H.SetLineStyle(args[2])
        if args[0] == 'fill':
                H.SetLineColor(args[1])
                #H.SetFillColorAlpha(args[1], 1.0)
                H.SetFillColor(args[1])
                H.SetFillStyle(args[2])
        if args[0] == 'markers':
                H.SetLineColor(args[1])
                H.SetMarkerColor(args[1])
                H.SetMarkerStyle(args[2])
                H.SetMarkerSize(1.1)
        H.GetXaxis().SetTitleSize(0.04)

        if args[0] == 'dashed':
                H.SetLineColor(args[1])
                H.SetLineWidth(1)
                H.SetLineStyle(7)
def convertAsymGraph(TG, template, name):
        Hist = template.Clone(name)
        for i in range(1,Hist.GetNbinsX()+1):
                Hist.SetBinContent(i,0.)

#       print("Number of points: "+str(TG.GetN()))

        for i in range(TG.GetN()):
        #       Hist.SetBinContent(i+1,TG.GetY()[i]*(TG.GetErrorXlow(i)+TG.GetErrorXhigh(i)))
                Hist.SetBinContent(i+1,TG.GetY()[i])
#               print("Y= "+str(TG.GetY()[i]))
#               print("error xlow + error xhigh = "+str(TG.GetErrorXlow(i)+TG.GetErrorXhigh(i)))
                Hist.SetBinError(i+1, TG.GetErrorY(i))
        return Hist

def convertBinNHist(H, template, name):
        Hist = template.Clone(name)
        for i in range(1,Hist.GetNbinsX()+1):
                Hist.SetBinContent(i,H.GetBinContent(i))
                Hist.SetBinError(i,H.GetBinError(i))
        return Hist

def MakeNBinsFromMinToMax(N,Min,Max): # helper for making large bin arrays makes N bins between Min and Max (same as you're feed to a TH1F)
        BINS = []
        for i in range(N+1):
                BINS.append(Min+(i*(Max-Min)/N))
        return BINS

def DBBW(H):
        for i in range(1,H.GetNbinsX()+1):
                C = H.GetBinContent(i)
                E = H.GetBinError(i)
                W = H.GetBinWidth(i)
                H.SetBinContent(i, C/W)
                H.SetBinError(i, E/W)
        return H
def AddCMSLumi(pad, fb, extra):
        cmsText     = "CMS " + extra
        cmsTextFont   = 61
        lumiTextSize     = 0.45
        lumiTextOffset   = 0.15
        cmsTextSize      = 0.5
        cmsTextOffset    = 0.15
        H = pad.GetWh()
        W = pad.GetWw()
        l = pad.GetLeftMargin()
        t = pad.GetTopMargin()
        r = pad.GetRightMargin()
        b = pad.GetBottomMargin()
        e = 0.025
        pad.cd()
        lumiText = str(fb)+" fb^{-1} (13 TeV)"
        latex = TLatex()
        latex.SetNDC()
        latex.SetTextAngle(0)
        latex.SetTextColor(kBlack)
        extraTextSize = 0.76*cmsTextSize
        latex.SetTextFont(42)
        latex.SetTextAlign(31)
        latex.SetTextSize(lumiTextSize*t)
        latex.DrawLatex(1-r,1-t+lumiTextOffset*t,lumiText)
        pad.cd()
        latex.SetTextFont(cmsTextFont)
        latex.SetTextSize(cmsTextSize*t)
        latex.SetTextAlign(11)
        latex.DrawLatex(0.1265, 1-t+lumiTextOffset*t, cmsText)
        pad.Update()

def makePull(data, bkg):
	pull = data.Clone("pull")
	pull.Divide(bkg)
	GoodPlotFormat(pull, "markers", ROOT.kBlack, 20)
	return pull

def makeCheap(data):
	cheapline = data.Clone("cheapline")
	cheapline.Divide(data)
	for i in range(1, cheapline.GetNbinsX()+1):
		cheapline.SetBinContent(i,1)
	cheapline.SetTitle("")
	cheapline.GetYaxis().SetTitle("Data/Total Background")
	cheapline.GetYaxis().SetTitleSize(0.08)
	cheapline.GetYaxis().SetNdivisions(6)
	cheapline.GetYaxis().SetLabelSize(0.145)
	cheapline.GetYaxis().SetTitleOffset(0.33)
	cheapline.GetYaxis().CenterTitle(True)
	cheapline.GetYaxis().SetRangeUser(0.,3.)
	GoodPlotFormat(cheapline, "thinline", ROOT.kGray, 4)
	cheapline.GetXaxis().SetTitleSize(0.1)
	cheapline.GetXaxis().SetLabelSize(0.16)
	cheapline.GetXaxis().SetTitleOffset(1.2)
	return cheapline
	

class drawRData:
	def __init__(self, name, savename, ifile1):
		gROOT.SetBatch(True)
		
		self.c = TFile.Open(ifile1, "READ")
		self.c.ls();

		self.h1 = self.c.Get("softdrop")
		self.h2 = self.c.Get("jet_pt")

		self.h3 = self.c.Get("Xqq")
		self.h4 = self.c.Get("Xcc")
		self.h5 = self.c.Get("Xbb")
		self.h6 = self.c.Get("QCD")
		self.h7 = self.c.Get("AllQQ")
		
		self.p1 = self.c.Get("pass_soft")
		self.p2 = self.c.Get("pass_jet_pt")
		
		self.f1 = self.c.Get("fail_soft")
		self.f2 = self.c.Get("fail_jet_pt")

		# Retrain Plots
		self.h3_r = self.c.Get("Xqq_Retrain")
		self.h4_r = self.c.Get("Xcc_Retrain")
		self.h5_r = self.c.Get("Xbb_Retrain")
		self.h6_r = self.c.Get("QCD_Retrain")
		self.h7_r = self.c.Get("AllQQ_Retrain")
		
		self.p1_r = self.c.Get("pass_soft_r")
		self.p2_r = self.c.Get("pass_jet_pt_r")
		
		self.f1_r = self.c.Get("fail_soft_r")
		self.f2_r = self.c.Get("fail_jet_pt_r")

		# Retrain LowPT Plots
		self.h3_rlow = self.c.Get("Xqq_RetrainLowPT")
		self.h4_rlow = self.c.Get("Xcc_RetrainLowPT")
		self.h5_rlow = self.c.Get("Xbb_RetrainLowPT")
		self.h6_rlow = self.c.Get("QCD_RetrainLowPT")
		self.h7_rlow = self.c.Get("AllQQ_RetrainLowPT")


		# 2D Plots
		self.h20 = self.c.Get("PN_PNretrain")
		self.h21 = self.c.Get("PN_PNretrainLowPT")
		self.h22 = self.c.Get("PNretrain_PNretrainLowPT")

		self.h23 = self.c.Get("jet_pt_soft_total")
		
		self.h24 = self.c.Get("soft_AllQQ")
		self.h25 = self.c.Get("jPt_AllQQ")
		
		self.h24_r = self.c.Get("soft_AllQQ_Retrain")
		self.h25_r = self.c.Get("jPt_AllQQ_Retrain")
		
		self.h24_rlow = self.c.Get("soft_AllQQ_RetrainLowPT")
		self.h25_rlow = self.c.Get("jPt_AllQQ_RetrainLowPT")


		self.p20 = self.c.Get("jet_pt_soft_pass")
		self.f20 = self.c.Get("jet_pt_soft_fail")
		
		self.p20_r = self.c.Get("jet_pt_soft_pass_r")
		self.f20_r = self.c.Get("jet_pt_soft_fail_r")


		GoodPlotFormat(self.h1, 'thickline', kBlue)
		GoodPlotFormat(self.h2, 'thickline', kBlue)

		GoodPlotFormat(self.h3, 'thickline', kBlue)
		GoodPlotFormat(self.h4, 'thickline', kBlue)
		GoodPlotFormat(self.h5, 'thickline', kBlue)
		GoodPlotFormat(self.h6, 'thickline', kBlue)
		GoodPlotFormat(self.h7, 'thickline', kBlue)
		
		GoodPlotFormat(self.p1, 'thickline', kBlue)
		GoodPlotFormat(self.p2, 'thickline', kBlue)
		
		GoodPlotFormat(self.f1, 'thickline', kBlue)
		GoodPlotFormat(self.f2, 'thickline', kBlue)

		GoodPlotFormat(self.h3_r, 'thickline', kBlue)
		GoodPlotFormat(self.h4_r, 'thickline', kBlue)
		GoodPlotFormat(self.h5_r, 'thickline', kBlue)
		GoodPlotFormat(self.h6_r, 'thickline', kBlue)
		GoodPlotFormat(self.h7_r, 'thickline', kBlue)
		
		GoodPlotFormat(self.h3_rlow, 'thickline', kBlue)
		GoodPlotFormat(self.h4_rlow, 'thickline', kBlue)
		GoodPlotFormat(self.h5_rlow, 'thickline', kBlue)
		GoodPlotFormat(self.h6_rlow, 'thickline', kBlue)
		GoodPlotFormat(self.h7_rlow, 'thickline', kBlue)
		
		GoodPlotFormat(self.p1_r, 'thickline', kBlue)
		GoodPlotFormat(self.p2_r, 'thickline', kBlue)
		
		GoodPlotFormat(self.f1_r, 'thickline', kBlue)
		GoodPlotFormat(self.f2_r, 'thickline', kBlue)


		LUMI = 5.982 #Temporary luminosity with 10% of 2018 data
        	cmsextra = "Preliminary"

		ROOT.gStyle.SetOptStat(0)

		c1 = TCanvas()
		c1.cd()
		#c1.SetLogy()
		self.h1.SetTitle(name+" Softdrop Mass")
		self.h1.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c1.SaveAs("./plots/"+savename+"_soft.png")
		c1.Close()
		
		c2 = TCanvas()
		c2.cd()
		#c2.SetLogy()
		self.h2.SetTitle(name+" Jet pT")
		self.h2.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c2.SaveAs("./plots/"+savename+"_jet_pt.png")
		c2.Close()

		c3 = TCanvas()
		c3.cd()
		#c3.SetLogy()
		self.h3.SetTitle(name+" Standard PN Xqq Score")
		self.h3.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c3.SaveAs("./plots/"+savename+"_Xqq.png")
		c3.Close()
		
		c4 = TCanvas()
		c4.cd()
		#c4.SetLogy()
		self.h4.SetTitle(name+" Standard PN Xcc Score")
		self.h4.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c4.SaveAs("./plots/"+savename+"_Xcc.png")
		c4.Close()

		c5 = TCanvas()
		c5.cd()
		#c5.SetLogy()
		self.h5.SetTitle(name+" Standard PN Xbb Score")
		self.h5.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c5.SaveAs("./plots/"+savename+"_Xbb.png")
		c5.Close()
		
		c6 = TCanvas()
		c6.cd()
		#c6.SetLogy()
		self.h6.SetTitle(name+" Standard PN QCD Score")
		self.h6.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c6.SaveAs("./plots/"+savename+"_QCD.png")
		c6.Close()

		c7 = TCanvas()
		c7.cd()
		#c7.SetLogy()
		self.h7.SetTitle(name+" Standard PN AllQQ (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h7.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c7.SaveAs("./plots/"+savename+"_AllQQ.png")
		c7.Close()


		cp1 = TCanvas()
		cp1.cd()
		#cp1.SetLogy()
		self.p1.SetTitle(name+" Passing Softdrop Mass")
		self.p1.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cp1.SaveAs("./plots/"+savename+"_pass_soft.png")
		cp1.Close()
		
		cp2 = TCanvas()
		cp2.cd()
		#cp2.SetLogy()
		self.p2.SetTitle(name+" Passing Jet pT")
		self.p2.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cp2.SaveAs("./plots/"+savename+"_pass_jet_pt.png")
		cp2.Close()

		cf1 = TCanvas()
		cf1.cd()
		#cf1.SetLogy()
		self.f1.SetTitle(name+" Failing Softdrop Mass")
		self.f1.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cf1.SaveAs("./plots/"+savename+"_fail_soft.png")
		cf1.Close()
		
		cf2 = TCanvas()
		cf2.cd()
		#cf2.SetLogy()
		self.f2.SetTitle(name+" Failing Jet pT")
		self.f2.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cf2.SaveAs("./plots/"+savename+"_fail_jet_pt.png")
		cf2.Close()



		c3_r = TCanvas()
		c3_r.cd()
		#c3_r.SetLogy()
		self.h3_r.SetTitle(name+" Retrain PN Xqq Score")
		self.h3_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c3_r.SaveAs("./plots/"+savename+"_Xqq_retrain.png")
		c3_r.Close()
		
		c4_r = TCanvas()
		c4_r.cd()
		#c4_r.SetLogy()
		self.h4_r.SetTitle(name+" Retrain PN Xcc Score")
		self.h4_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c4_r.SaveAs("./plots/"+savename+"_Xcc_retrain.png")
		c4_r.Close()

		c5_r = TCanvas()
		c5_r.cd()
		#c5_r.SetLogy()
		self.h5_r.SetTitle(name+" Retrain PN Xbb Score")
		self.h5_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c5_r.SaveAs("./plots/"+savename+"_Xbb_retrain.png")
		c5_r.Close()
		
		c6_r = TCanvas()
		c6_r.cd()
		#c6_r.SetLogy()
		self.h6_r.SetTitle(name+" Retrain PN QCD Score")
		self.h6_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c6_r.SaveAs("./plots/"+savename+"_QCD_retrain.png")
		c6_r.Close()

		c7_r = TCanvas()
		c7_r.cd()
		#c7_r.SetLogy()
		self.h7_r.SetTitle(name+" Retrain PN AllQQ (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h7_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c7_r.SaveAs("./plots/"+savename+"_AllQQ_retrain.png")
		c7_r.Close()


		cp1_r = TCanvas()
		cp1_r.cd()
		#cp1_r.SetLogy()
		self.p1_r.SetTitle(name+" Retrain Passing Softdrop Mass")
		self.p1_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cp1_r.SaveAs("./plots/"+savename+"_pass_soft_retrain.png")
		cp1_r.Close()
		
		cp2_r = TCanvas()
		cp2_r.cd()
		#cp2_r.SetLogy()
		self.p2_r.SetTitle(name+" Retrain Passing Jet pT")
		self.p2_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cp2_r.SaveAs("./plots/"+savename+"_pass_jet_pt_retrain.png")
		cp2_r.Close()

		cf1_r = TCanvas()
		cf1_r.cd()
		#cf1_r.SetLogy()
		self.f1_r.SetTitle(name+" Retrain Failing Softdrop Mass")
		self.f1_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cf1_r.SaveAs("./plots/"+savename+"_fail_soft_retrain.png")
		cf1_r.Close()
		
		cf2_r = TCanvas()
		cf2_r.cd()
		#cf2_r.SetLogy()
		self.f2_r.SetTitle(name+" Retrain Failing Jet pT")
		self.f2_r.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cf2_r.SaveAs("./plots/"+savename+"_fail_jet_pt_retrain.png")
		cf2_r.Close()

		# Retrain LowPT
		c3_rlow = TCanvas()
		c3_rlow.cd()
		#c3_rlow.SetLogy()
		self.h3_rlow.SetTitle(name+" RetrainLowPT PN Xqq Score")
		self.h3_rlow.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c3_rlow.SaveAs("./plots/"+savename+"_Xqq_retrainLowPT.png")
		c3_rlow.Close()
		
		c4_rlow = TCanvas()
		c4_rlow.cd()
		#c4_rlow.SetLogy()
		self.h4_rlow.SetTitle(name+" RetrainLowPT PN Xcc Score")
		self.h4_rlow.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c4_rlow.SaveAs("./plots/"+savename+"_Xcc_retrainLowPT.png")
		c4_rlow.Close()

		c5_rlow = TCanvas()
		c5_rlow.cd()
		#c5_rlow.SetLogy()
		self.h5_rlow.SetTitle(name+" RetrainLowPT PN Xbb Score")
		self.h5_rlow.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c5_rlow.SaveAs("./plots/"+savename+"_Xbb_retrainLowPT.png")
		c5_rlow.Close()
		
		c6_rlow = TCanvas()
		c6_rlow.cd()
		#c6_rlow.SetLogy()
		self.h6_rlow.SetTitle(name+" RetrainLowPT PN QCD Score")
		self.h6_rlow.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c6_rlow.SaveAs("./plots/"+savename+"_QCD_retrainLowPT.png")
		c6_rlow.Close()

		c7_rlow = TCanvas()
		c7_rlow.cd()
		#c7_rlow.SetLogy()
		self.h7_rlow.SetTitle(name+" RetrainLowPT PN AllQQ (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h7_rlow.Draw("hist")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c7_rlow.SaveAs("./plots/"+savename+"_AllQQ_retrainLowPT.png")
		c7_rlow.Close()



		# 2D Plots
		c20 = TCanvas()
		c20.cd()
		#c1.SetLogy()
		self.h20.SetTitle(name+" Standard PN Score vs. PN Retrain Score")
		self.h20.SetXTitle("Standard PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h20.SetYTitle("Retrain PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h20.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c20.SaveAs("./plots/"+savename+"_PN_PNretrain.png")
		c20.Close()

		c21 = TCanvas()
		c21.cd()
		#c1.SetLogy()
		self.h21.SetTitle(name+" Standard PN Score vs. PN RetrainLowPT Score")
		self.h21.SetXTitle("Standard PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h21.SetYTitle("RetrainLowPT PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h21.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c21.SaveAs("./plots/"+savename+"_PN_PNretrainLowPT.png")
		c21.Close()

		c22 = TCanvas()
		c22.cd()
		#c1.SetLogy()
		self.h22.SetTitle(name+" PN Retrain Score vs. PN RetrainLowPT Score")
		self.h22.SetXTitle("PN Retrain Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h22.SetYTitle("RetrainLowPT PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h22.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c22.SaveAs("./plots/"+savename+"_PNretrain_PNretrainLowPT.png")
		c22.Close()

		c23 = TCanvas()
		c23.cd()
		#c1.SetLogy()
		self.h23.SetTitle(name+" Jet pT vs. Softdrop Mass")
		self.h23.SetXTitle("Jet pT")
		self.h23.SetYTitle("Softdrop Mass")
		self.h23.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c23.SaveAs("./plots/"+savename+"_jet_pt_soft.png")
		c23.Close()
		
		c24 = TCanvas()
		c24.cd()
		#c1.SetLogy()
		self.h24.SetTitle(name+" Softdrop Mass vs. Standard PN Score")
		self.h24.SetXTitle("Softdrop Mass")
		self.h24.SetYTitle("Standard PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h24.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c24.SaveAs("./plots/"+savename+"_soft_AllQQ.png")
		c24.Close()
		
		c25 = TCanvas()
		c25.cd()
		#c1.SetLogy()
		self.h25.SetTitle(name+" Jet pT vs. Standard PN Score")
		self.h25.SetXTitle("Jet pT")
		self.h25.SetYTitle("Standard PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h25.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c25.SaveAs("./plots/"+savename+"_jet_pt_AllQQ.png")
		c25.Close()


		cp20 = TCanvas()
		cp20.cd()
		#c1.SetLogy()
		self.p20.SetTitle(name+" Passing Jet pT vs. Softdrop Mass")
		self.p20.SetXTitle("Jet pT")
		self.p20.SetYTitle("Softdrop Mass")
		self.p20.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cp20.SaveAs("./plots/"+savename+"_pass_jet_pt_soft.png")
		cp20.Close()

		cf20 = TCanvas()
		cf20.cd()
		#c1.SetLogy()
		self.f20.SetTitle(name+" Failing Jet pT vs. Softdrop Mass")
		self.f20.SetXTitle("Jet pT")
		self.f20.SetYTitle("Softdrop Mass")
		self.f20.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cf20.SaveAs("./plots/"+savename+"_fail_jet_pt_soft.png")
		cf20.Close()

		c24_r = TCanvas()
		c24_r.cd()
		#c1.SetLogy()
		self.h24_r.SetTitle(name+" Softdrop Mass vs. Retrain PN Score")
		self.h24_r.SetXTitle("Softdrop Mass")
		self.h24_r.SetYTitle("Retrain PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h24_r.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c24_r.SaveAs("./plots/"+savename+"_soft_AllQQ_retrain.png")
		c24_r.Close()
		
		c25_r = TCanvas()
		c25_r.cd()
		#c1.SetLogy()
		self.h25_r.SetTitle(name+" Jet pT vs. Retrain PN Score")
		self.h25_r.SetXTitle("Jet pT")
		self.h25_r.SetYTitle("Retrain PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h25_r.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c25_r.SaveAs("./plots/"+savename+"_jet_pt_AllQQ_retrain.png")
		c25_r.Close()

		cp20_r = TCanvas()
		cp20_r.cd()
		#c1.SetLogy()
		self.p20_r.SetTitle(name+" Retrain Passing Jet pT vs. Softdrop Mass")
		self.p20_r.SetXTitle("Jet pT")
		self.p20_r.SetYTitle("Softdrop Mass")
		self.p20_r.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cp20_r.SaveAs("./plots/"+savename+"_pass_jet_pt_soft_retrain.png")
		cp20_r.Close()

		cf20_r = TCanvas()
		cf20_r.cd()
		#c1.SetLogy()
		self.f20_r.SetTitle(name+" Retrain Failing Jet pT vs. Softdrop Mass")
		self.f20_r.SetXTitle("Jet pT")
		self.f20_r.SetYTitle("Softdrop Mass")
		self.f20_r.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		cf20_r.SaveAs("./plots/"+savename+"_fail_jet_pt_soft_retrain.png")
		cf20_r.Close()

		c24_rlow = TCanvas()
		c24_rlow.cd()
		#c1.SetLogy()
		self.h24_rlow.SetTitle(name+" Softdrop Mass vs. RetrainLowPT PN Score")
		self.h24_rlow.SetXTitle("Softdrop Mass")
		self.h24_rlow.SetYTitle("RetrainLowPT PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h24_rlow.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c24_rlow.SaveAs("./plots/"+savename+"_soft_AllQQ_retrainLowPT.png")
		c24_rlow.Close()
		
		c25_rlow = TCanvas()
		c25_rlow.cd()
		#c1.SetLogy()
		self.h25_rlow.SetTitle(name+" Jet pT vs. RetrainLowPT PN Score")
		self.h25_rlow.SetXTitle("Jet pT")
		self.h25_rlow.SetYTitle("RetrainLowPT PN Score (Xqq+Xcc+Xbb)/(Xqq+Xcc+Xbb+QCD)")
		self.h25_rlow.Draw("COLZ")
		AddCMSLumi(ROOT.gPad, LUMI, cmsextra)
		c25_rlow.SaveAs("./plots/"+savename+"_jet_pt_AllQQ_retrainLowPT.png")
		c25_rlow.Close()

