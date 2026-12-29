using System;
using System.IO;
using System.Diagnostics;
using System.Windows.Forms;
class StartDetector {
 [STAThread] static void Main(){
 try {
 string dir=Path.Combine(AppDomain.CurrentDomain.BaseDirectory,"app");
 var info=new ProcessStartInfo(Path.Combine(dir,"runtime","pythonw.exe"),"-B main.py");
 info.WorkingDirectory=dir;info.UseShellExecute=false;info.CreateNoWindow=true;Process.Start(info);
 }catch(Exception e){MessageBox.Show(e.Message,"Detector");}
 }
}
