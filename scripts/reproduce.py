"""Chạy các cell notebook gốc, chỉ điều chỉnh đường dẫn và bỏ cell xem ảnh. Không ghi đè kết quả tham chiếu."""
import argparse, os, json, shutil, zipfile, platform, sys, subprocess
from pathlib import Path
from IPython.display import display
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--out',required=True,type=Path,help='Thư mục mới để ghi đầu ra')
parser.add_argument('--raw-dir',type=Path,help='Thư mục chứa hai ZIP ảnh gốc hoặc hai thư mục ảnh đã giải nén')
parser.add_argument('--stages',nargs='+',choices=['A','C','D2','D3','D4','D5'],help='Mặc định A C D4 D5, có raw-dir thì thêm D2 D3')
args=parser.parse_args(); out=args.out.resolve()
if out.exists(): raise SystemExit('Chọn thư mục --out chưa tồn tại; không ghi đè.')
stages=args.stages or (['A','C','D2','D3','D4','D5'] if args.raw_dir else ['A','C','D4','D5'])
if 'D2' in stages and not args.raw_dir: raise SystemExit('D2 cần --raw-dir')
if 'D3' in stages and 'D2' not in stages: raise SystemExit('D3 cần D2 trong cùng lượt')
if 'D5' in stages and 'D4' not in stages: raise SystemExit('D5 cần D4 trong cùng lượt')
out.mkdir(parents=True); data=out/'du_lieu_gao'; kq=data/'ket_qua'; kq.mkdir(parents=True)
if args.raw_dir:
 raw=args.raw_dir.resolve()
 for label in ['Ảnh gạo máy mạnh','Ảnh gạo máy bố']:
  if (raw/label).is_dir(): shutil.copytree(raw/label,out/label)
  else:
   matches=list(raw.glob(label+'*.zip'))
   if len(matches)!=1: raise SystemExit(f'Cần đúng một ZIP {label}')
   with zipfile.ZipFile(matches[0]) as z:
    for name in z.namelist():
     if not (out/name).resolve().is_relative_to(out):raise ValueError('Đường dẫn ZIP không an toàn')
    z.extractall(out)
for f in ['dac_trung_hat.csv','danh_sach_dac_trung.csv']:
 shutil.copy2(ROOT/'data'/f,kq/f)
(out/'environment.txt').write_text(f'Python {sys.version}\n{platform.platform()}\n'+subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True))
files={'A':'Phan_A_SVM_SMO','C':'Phan_C_Bai_tap_SVM','D2':'Buoc0_3_sap_xep_doc_thuoc_tach_hat','D3':'Buoc4_D3_trich_dac_trung','D4':'Buoc5_D4_huan_luyen','D5':'Buoc6_D5_danh_gia'}
os.chdir(out)
with threadpool_limits(limits=1):
 for stage,name in files.items():
  if stage not in stages:continue
  print('START',stage,flush=True);ns={'display':display}
  for i,c in enumerate(json.loads((ROOT/'notebooks'/(name+'.ipynb')).read_text())['cells']):
   if c['cell_type']!='code' or (stage=='D2' and i in (21,22)):continue
   s=''.join(c['source'])
   if stage in ('D2','D3'):
    s=s.replace('from google.colab import drive','').replace("drive.mount('/content/drive')",'').replace('/content/drive/MyDrive',str(out))
   else:
    s=s.replace("Path('/content').exists()",'False').replace("Path('/mnt/data')",f'Path({str(kq)!r})')
   print('CELL',i,flush=True);exec(compile(s,f'{name}:{i}','exec'),ns);plt.close('all')
  if stage=='A':
   for v in ['a2','a3']:ns[v].to_csv(out/(v+'.csv'),index=False)
  print('PASS',stage,flush=True)
print('Hoàn tất các stage đã chọn; đối chiếu kết quả với results/ và data/.',flush=True)
