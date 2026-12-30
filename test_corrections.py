import io,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from fastapi.testclient import TestClient
from app import app
c=TestClient(app,raise_server_exceptions=False)
B=os.path.dirname(os.path.abspath(__file__))
def post(d,n="x.jpg",t="image/jpeg"): return c.post("/predict",files={"file":(n,d,t)})
def ib(im,f):
 b=io.BytesIO();im.save(b,f);return b.getvalue()
assert c.get("/health").status_code==200
assert post(b"x"*(5*1024*1024+1)).status_code==413
assert post(b"").status_code==400
assert post(b"not image").status_code==400
assert post(ib(Image.new("RGB",(224,224),(120,80,140)),"BMP")).status_code==400
assert post(ib(Image.new("RGB",(5000,5000),(120,80,140)),"PNG"),"x.png","image/png").status_code==413
assert post(ib(Image.new("RGB",(224,224),(0,0,0)),"JPEG")).json()["label"]=="REVIEW"
for n,l in [("sample_abnormal.jpg","ABNORMAL"),("sample_normal.jpg","NORMAL")]:
 r=post(open(os.path.join(B,n),"rb").read(),n);print(n,r.json());assert r.json()["label"]==l
print("ALL TESTS PASSED - PORTABLE")
