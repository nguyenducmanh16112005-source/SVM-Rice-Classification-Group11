"""Đối chiếu CSV chạy lại với kết quả tham chiếu. Không so thời gian đo."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
r=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True,help='Thư mục đầu ra reproduce.py hoặc thư mục chứa kết quả Colab đã tải về');a=p.parse_args();w=a.out.resolve()
# Hỗ trợ cấu trúc reproduce.py hoặc thư mục ket_qua của Colab (A4 có thể phải sao chép vào thư mục gốc).
k=w/'du_lieu_gao'/'ket_qua'; k=k if k.is_dir() else w
refs={'Phan_A':[w,w/'Phan_A',k/'Phan_A'],'Phan_C':[w/'Phan_C_ket_qua',k/'Phan_C',k/'Phan_C_ket_qua'],'D4':[k/'D4'],'D5':[k/'D5']}
failed=missing=checked=0
for group, dirs in refs.items():
 for ref in sorted((r/'results'/group).glob('*.csv')):
  found=next((d/ref.name for d in dirs if (d/ref.name).is_file()),None)
  if found is None: print('MISSING',group,ref.name);missing+=1;continue
  x,y=pd.read_csv(ref),pd.read_csv(found)
  ignored={'fit_seconds','seconds','fit_seconds_mean','fit_seconds_std'}
  if ref.name=='C5_tong_hop.csv':ignored|={'mean','std'}
  cols=[c for c in x.columns if c not in ignored];diff=[]
  if len(x)!=len(y) or any(c not in y for c in cols):diff=['shape/columns']
  else:
   for c in cols:
    if pd.api.types.is_numeric_dtype(x[c]) and pd.api.types.is_numeric_dtype(y[c]):
     if not np.allclose(x[c],y[c],rtol=1e-9,atol=1e-10,equal_nan=True):diff.append(c)
    elif not x[c].equals(y[c]):diff.append(c)
  checked+=1;failed+=bool(diff)
  print('DIFF' if diff else 'MATCH',group,ref.name, len(x),diff)
print(f'Đã đối chiếu {checked}, khác {failed}, thiếu {missing}. Thời gian đo không phải tiêu chí trùng tuyệt đối.')
raise SystemExit(1 if failed or missing else 0)
