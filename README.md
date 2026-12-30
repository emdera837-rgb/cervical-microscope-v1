# Cervical Cell Screening Support
FastAPI + TFLite. Cropped single cervical cell images only. Screening support, NOT diagnosis. Clinician confirmation required.
## Run
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
## Predict
POST /predict with form file (JPG/PNG, max 5MB)
## Threshold policy (single policy, everywhere)
- score > 0.5: ABNORMAL
- score <= 0.5: NORMAL
- poor quality image (too small/dark/bright/blank/blurry): REVIEW, score null
## Input
224x224 RGB, RAW 0-255, no /255.

## Test
python test_corrections.py
Expected: ALL TESTS PASSED - PORTABLE
## Example
curl -X POST -F "file=@sample_abnormal.jpg" http://127.0.0.1:8000/predict
Expected response:
{"abnormal_probability_score":0.8268,"label":"ABNORMAL","quality_reason":null,"disclaimer":"Screening support only. Clinician confirmation required."}
curl http://127.0.0.1:8000/health
Expected: {"status":"ok"}
## Files
app.py API, inference.py model+quality screen, cervical_model.tflite deployed model, cervical_model.keras training model, MODEL_CARD.md limits, test_corrections.py tests, sample_*.jpg test images only.
