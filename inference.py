import os,threading
import numpy as np
import tensorflow as tf
from PIL import Image
BASE=os.path.dirname(os.path.abspath(__file__))
it=tf.lite.Interpreter(os.path.join(BASE,"cervical_model.tflite"));it.allocate_tensors()
inp=it.get_input_details()[0];out=it.get_output_details()[0]
_lock=threading.Lock()
def predict(path):
    # Basic heuristic quality screen only. It does NOT guarantee image is a suitable cervical cell image.
    im=Image.open(path).convert("RGB")
    a=np.array(im.convert("L"),dtype=float)
    grad=np.mean(np.abs(np.diff(a,axis=0)))+np.mean(np.abs(np.diff(a,axis=1)))
    reason=None
    if min(im.size)<64: reason="Image too small"
    elif a.mean()<20: reason="Image too dark"
    elif a.mean()>240: reason="Image too bright/blank"
    elif a.std()<5: reason="Blank image"
    elif grad<0.8: reason="Image too blurry"
    if reason:
        return {"abnormal_probability_score":None,"label":"REVIEW","quality_reason":reason,"disclaimer":"Screening support only. Clinician confirmation required."}
    x=np.array(im.resize((224,224)),dtype="float32")[None]
    with _lock:
        it.set_tensor(inp["index"],x);it.invoke()
        s=float(it.get_tensor(out["index"]).flatten()[-1])
    return {"abnormal_probability_score":round(s,4),"label":"ABNORMAL" if s>0.5 else "NORMAL","quality_reason":None,"disclaimer":"Screening support only. Clinician confirmation required."}
