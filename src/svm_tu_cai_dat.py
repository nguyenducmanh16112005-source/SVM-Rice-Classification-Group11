"""Đề 4 - Phần A. Các bộ học NumPy, không gọi hàm fit của sklearn."""
import numpy as np
from itertools import combinations


def kernel(X, Z, kind='rbf', gamma=1., degree=3, coef0=1.):
    X, Z = np.asarray(X, float), np.asarray(Z, float)
    dot = X @ Z.T
    if kind == 'linear': return dot
    if kind == 'poly': return (gamma * dot + coef0)**degree
    if kind == 'rbf':
        d2 = np.maximum(0., (X**2).sum(1)[:,None] + (Z**2).sum(1)[None,:] - 2*dot)
        return np.exp(-gamma*d2)
    raise ValueError('kernel phải là linear, poly hoặc rbf')


class SMO:
    """SVM nhị phân, y = -1/+1, b không chính quy hóa.
    Chọn cặp cực đại vi phạm KKT, lưu gradient của đối ngẫu.
    """
    def __init__(self, C=1., kind='rbf', gamma=1., degree=3, coef0=1., tol=1e-4, max_iter=200000):
        self.C, self.kind, self.gamma, self.degree, self.coef0 = C,kind,gamma,degree,coef0
        self.tol, self.max_iter = tol,max_iter
    def _k(self,X,Z): return kernel(X,Z,self.kind,self.gamma,self.degree,self.coef0)
    def fit(self,X,y):
        X,y = np.asarray(X,float), np.asarray(y,float)
        if set(np.unique(y)) != {-1.,1.}: raise ValueError('Cần cả hai nhãn -1 và +1')
        if self.C<=0 or self.gamma<=0: raise ValueError('C và gamma phải dương')
        n=len(y); C=self.C; eps=1e-12
        K=self._k(X,X); diag=np.diag(K); a=np.zeros(n); F=y.copy()
        # F_i = y_i - sum_j alpha_j y_j K_ji; b_i nếu alpha_i tự do.
        for it in range(self.max_iter):
            up=((y==1)&(a<C-eps))|((y==-1)&(a>eps))
            low=((y==1)&(a>eps))|((y==-1)&(a<C-eps))
            i=int(np.argmax(np.where(up,F,-np.inf)))
            j=int(np.argmin(np.where(low,F,np.inf)))
            gap=F[i]-F[j]
            if gap<=self.tol: break
            cap_i=C-a[i] if y[i]==1 else a[i]
            cap_j=a[j] if y[j]==1 else C-a[j]
            cap=min(cap_i,cap_j)
            eta=max(0.,diag[i]+diag[j]-2*K[i,j])
            t=min(cap,gap/eta) if eta>eps else cap
            if t<=0: break
            a[i]+=y[i]*t; a[j]-=y[j]*t
            F-=t*(K[:,i]-K[:,j])
        # Tính lại từ nghiệm cuối thay vì dựa vào gradient tích lũy.
        F=y-K@(a*y)
        up=((y==1)&(a<C-eps))|((y==-1)&(a>eps))
        low=((y==1)&(a>eps))|((y==-1)&(a<C-eps))
        hi=F[up].max(); lo=F[low].min()
        free=(a>1e-8)&(a<C-1e-8)
        self.b_=float(F[free].mean() if free.any() else (hi+lo)/2)
        self.alpha_=a; self.support_=np.flatnonzero(a>1e-8)
        self.support_vectors_=X[self.support_]; self.dual_coef_=a[self.support_]*y[self.support_]
        self.n_iter_=it+1; self.kkt_gap_=max(0.,float(hi-lo)); self.converged_=self.kkt_gap_<=self.tol+1e-9
        self.dual_objective_=float(a.sum()-.5*(a*y)@K@(a*y))
        self.equality_error_=abs(float(a@y))
        return self
    def decision_function(self,X): return self._k(np.asarray(X,float),self.support_vectors_)@self.dual_coef_+self.b_
    def predict(self,X): return np.where(self.decision_function(X)>=0,1,-1)


class LinearDualCD:
    """Hạ tọa độ đối ngẫu cho hinge L1, b=0 hoặc b được phạt L2 qua cột hằng 1.
    Không đồng nhất với SMO có b tự do; dùng chuẩn LinearSVC tương ứng.
    """
    def __init__(self,C=1.,tol=1e-5,max_epochs=10000,fit_intercept=True,seed=42):
        self.C,self.tol,self.max_epochs,self.fit_intercept,self.seed=C,tol,max_epochs,fit_intercept,seed
    def _design(self,X):
        X=np.asarray(X,float)
        return np.c_[X,np.ones(len(X))] if self.fit_intercept else X
    def fit(self,X,y):
        Z=self._design(X); y=np.asarray(y,float); n,d=Z.shape
        if set(np.unique(y))!={-1.,1.}: raise ValueError('Nhãn phải là -1/+1')
        a=np.zeros(n); w=np.zeros(d); q=(Z**2).sum(1); rng=np.random.default_rng(self.seed)
        for ep in range(self.max_epochs):
            for i in rng.permutation(n):
                g=y[i]*(Z[i]@w)-1
                new=np.clip(a[i]-g/q[i],0,self.C) if q[i]>0 else self.C
                w+=(new-a[i])*y[i]*Z[i]; a[i]=new
            g=y*(Z@w)-1
            pg=np.where(a<=1e-12,np.minimum(g,0),np.where(a>=self.C-1e-12,np.maximum(g,0),g))
            gap=np.max(np.abs(pg))
            if gap<=self.tol: break
        self.w_=w; self.alpha_=a; self.n_iter_=ep+1; self.kkt_gap_=float(gap); self.converged_=gap<=self.tol
        self.dual_objective_=float(a.sum()-.5*w@w)
        return self
    def decision_function(self,X): return self._design(X)@self.w_
    def predict(self,X): return np.where(self.decision_function(X)>=0,1,-1)


class KernelRidge:
    def __init__(self,reg=1.,kind='rbf',gamma=1.,degree=3,coef0=1.):
        self.reg,self.kind,self.gamma,self.degree,self.coef0=reg,kind,gamma,degree,coef0
    def _k(self,X,Z): return kernel(X,Z,self.kind,self.gamma,self.degree,self.coef0)
    def fit(self,X,y):
        self.X_=np.asarray(X,float); K=self._k(self.X_,self.X_)
        self.coef_=np.linalg.solve(K+self.reg*np.eye(len(K)),np.asarray(y,float)); return self
    def predict(self,X): return self._k(X,self.X_)@self.coef_


def sigmoid(z): return np.exp(-np.logaddexp(0.,-np.asarray(z)))


class PlattScaling:
    """Khớp sigmoid bằng Newton + Armijo trên điểm số kiểm định, nhãn -1/+1."""
    def fit(self,s,y):
        s=np.asarray(s,float).ravel(); y=np.asarray(y); p=(y==1).sum(); n=(y==-1).sum()
        if min(p,n)==0: raise ValueError('Tập hiệu chuẩn cần cả hai lớp')
        t=np.where(y==1,(p+1)/(p+2),1/(n+2)); D=np.c_[s,np.ones(len(s))]
        w=np.array([0.,np.log((p+1)/(n+1))]); ridge=1e-8
        def loss(w):
            z=D@w; return np.sum(np.logaddexp(0,z)-t*z)+.5*ridge*(w@w)
        for _ in range(100):
            pr=sigmoid(D@w); g=D.T@(pr-t)+ridge*w
            if np.max(np.abs(g))<1e-8: break
            H=D.T@((pr*(1-pr))[:,None]*D)+ridge*np.eye(2)
            delta=np.linalg.solve(H,g); step=1.; old=loss(w)
            while step>1e-10 and loss(w-step*delta)>old-1e-4*step*(g@delta): step*=.5
            if step<=1e-10: break
            w-=step*delta
        self.A_,self.B_=w; return self
    def predict_proba(self,s): return sigmoid(self.A_*np.asarray(s)+self.B_)


class MultiSVM:
    """OvO: bỏ phiếu, phá hòa bằng tổng biên đã chặn. OvR: điểm số lớn nhất."""
    def __init__(self,strategy='ovo',**params): self.strategy,self.params=strategy,params
    def fit(self,X,y):
        X,y=np.asarray(X,float),np.asarray(y); self.classes_=np.unique(y); self.models_=[]
        if self.strategy=='ovo':
            for i,j in combinations(range(len(self.classes_)),2):
                a,b=self.classes_[[i,j]]; mask=(y==a)|(y==b)
                m=SMO(**self.params).fit(X[mask],np.where(y[mask]==b,1,-1)); self.models_.append((i,j,m))
        elif self.strategy=='ovr':
            for i,a in enumerate(self.classes_): self.models_.append((i,SMO(**self.params).fit(X,np.where(y==a,1,-1))))
        else: raise ValueError('strategy phải là ovo hoặc ovr')
        return self
    def decision_function(self,X):
        if self.strategy=='ovr': return np.column_stack([m.decision_function(X) for _,m in self.models_])
        votes=np.zeros((len(X),len(self.classes_))); margins=votes.copy()
        for i,j,m in self.models_:
            s=m.decision_function(X); votes[:,i]+=s<0; votes[:,j]+=s>=0
            margins[:,i]-=s; margins[:,j]+=s
        return votes + margins/(3*(np.abs(margins)+1))
    def predict(self,X): return self.classes_[np.argmax(self.decision_function(X),axis=1)]
    def calibrate_ovr(self,X_cal,y_cal):
        if self.strategy!='ovr': raise ValueError('Hiệu chuẩn đa lớp ở đây dùng OvR')
        self.calibrators_=[PlattScaling().fit(m.decision_function(X_cal),np.where(np.asarray(y_cal)==self.classes_[i],1,-1)) for i,m in self.models_]
        return self
    def predict_proba(self,X):
        p=np.column_stack([cal.predict_proba(m.decision_function(X)) for cal,(_,m) in zip(self.calibrators_,self.models_)])
        return p/p.sum(axis=1,keepdims=True)
