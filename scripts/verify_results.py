"""Kiểm tra các kết quả lưu sẵn; không chạy huấn luyện lại."""
from pathlib import Path
import numpy as np
import pandas as pd
r=Path(__file__).resolve().parents[1]
d=pd.read_csv(r/'data/dac_trung_hat.csv')
f=pd.read_csv(r/'data/danh_sach_dac_trung.csv')['dac_trung'].tolist()
m=pd.read_csv(r/'data/metadata_day_du.csv')
assert len(m)==90 and m.dung_de_phan_tich.sum()==89
assert len(d)==8522 and len(f)==len(set(f))==31
assert d.id_hat.is_unique and d.ten_anh.nunique()==89
assert np.isfinite(d[f].to_numpy()).all()
assert set(d.phien)=={'P1','P2','P3'} and set(d.may)=={'M1','M2'}
assert (d.groupby('giong').size()>=400).all() and d.giong.nunique()==5
q=r/'results'
a=pd.read_csv(q/'Phan_A/A4_doi_chieu_LIBSVM.csv')
assert len(a)==15 and a.hoi_tu.all() and (a.sv_khac==0).all() and np.allclose(a.dong_thuan,1)
p=pd.read_csv(q/'D4/D4_du_doan_oof.csv')
o=pd.read_csv(q/'D4/D4_tung_fold.csv')
i=pd.read_csv(q/'D4/D4_vong_trong.csv')
assert len(o)==15 and len(i)==102 and len(p)==len(d)*5
assert p.groupby(['model','id_hat']).size().eq(1).all()
for model,g in p.groupby('model'):
    assert set(g.id_hat)==set(d.id_hat)
    check=g.merge(d[['id_hat','giong','phien','may','ten_anh']],on='id_hat',suffixes=('_p','_d'),validate='one_to_one')
    for k in ['giong','phien','may','ten_anh']:
        assert check[k+'_p'].eq(check[k+'_d']).all()
assert o[o.model.str.startswith('SVM')].kkt_gap.le(.001000001).all()
for file,n in [('D5_doi_thiet_bi.csv',12),('D5_ablation.csv',12),('D5_5_lan_chay.csv',75)]:
    x=pd.read_csv(q/'D5'/file); assert len(x)==n and np.isfinite(x.f1_macro).all()
c=q/'Phan_C'
assert len(pd.read_csv(c/'C4_vong_trong.csv'))==135
assert len(pd.read_csv(c/'C4_vong_ngoai.csv'))==5
loo=pd.read_csv(c/'C4_B6_LOO.csv'); assert len(loo)==5 and (loo.loo_error<=loo['bound']).all()
b=pd.read_csv(c/'C5_thoi_gian.csv'); assert len(b)==50 and b.converged.all()
print('Kiểm tra hồ sơ đạt: A4=15; D3=8522×31; D4=15/102; D5=12/12/75; C=135/5/5/50.')
