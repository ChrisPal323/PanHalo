"""One picture with all 18 print files as they lie on the bed, each with its number and name, for the build guide.

    python3 parts_picture.py ../../docs/r5_abs/parts_overview.png"""
import sys,glob,re,vtk,math
import os
F=sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','cad','r5_abs','out','stl','*.stl')),key=lambda f:int(re.search(r'A(\d+)_',f)[1]))
NAME={1:'dome quarter a (print 2)',17:'dome quarter b (print 2)',2:'rim quarter with catch (print 2)',18:'rim quarter, plain (print 2)',3:'spring ring',4:'cap floor',5:'cap chimney',6:'filter frame',7:'grease screen',8:'basket',9:'tube and skirt',10:'vent plate',11:'roof and neck',12:'head bowl',13:'fan wheel',14:'top plate with button',15:'USB cover',16:'wheel ring'}
nx,ny=5,4
w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(3000,2000); w.SetMultiSamples(8)
bg=vtk.vtkRenderer(); bg.SetBackground(1,1,1); bg.SetViewport(0,0,1,1); bg.SetLayer(0); w.SetNumberOfLayers(1); w.AddRenderer(bg)   # white behind the empty places
AZ={17:-118}   # the mirrored dome quarter is looked at from the other side, so that its hollow side shows
for i,f in enumerate(F):
    k=int(re.search(r'A(\d+)_',f)[1])
    r=vtk.vtkRenderer(); r.SetBackground(1,1,1); x,y=i%nx,ny-1-i//nx; r.SetViewport(x/nx,y/ny,(x+1)/nx,(y+1)/ny)
    s=vtk.vtkSTLReader(); s.SetFileName(f); n=vtk.vtkPolyDataNormals(); n.SetInputConnection(s.GetOutputPort()); n.SetFeatureAngle(28); n.SplittingOn()
    m=vtk.vtkPolyDataMapper(); m.SetInputConnection(n.GetOutputPort()); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m)
    a.GetProperty().SetColor(*((.80,.86,.90) if k in (1,17) else (.46,.49,.53))); a.GetProperty().SetSpecular(.15); r.AddActor(a)
    s.Update(); b=s.GetOutput().GetBounds()
    t=vtk.vtkTextActor(); t.SetInput('A%d  %s\n%.0f x %.0f x %.0f mm'%(k,NAME[k],b[1]-b[0],b[3]-b[2],b[5]-b[4])); p=t.GetTextProperty(); p.SetColor(0,0,0); p.SetFontSize(26); p.SetFontFamilyToArial(); p.SetLineSpacing(1.15)
    t.SetPosition(14,430); r.AddActor2D(t)
    c=r.GetActiveCamera(); e=math.radians(32); q=math.radians(AZ.get(k,-62)); c.SetPosition(math.cos(e)*math.cos(q),math.cos(e)*math.sin(q),math.sin(e)); c.SetFocalPoint(0,0,0); c.SetViewUp(0,0,1); c.SetViewAngle(20); r.ResetCamera(); c.Zoom(1.0); w.AddRenderer(r)
w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); o=vtk.vtkPNGWriter(); o.SetFileName(sys.argv[1]); o.SetInputConnection(g.GetOutputPort()); o.Write()
