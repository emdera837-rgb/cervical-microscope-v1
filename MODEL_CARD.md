# Model Card - Cervical Cell Screening Support
Screening support for cropped single cervical cell images. NOT diagnosis. Clinician confirmation required.
## Threshold
score > 0.5 ABNORMAL, score <= 0.5 NORMAL. This matches reported test metrics: accuracy 93%, sensitivity 86%, 7 false negatives.
## Input
224x224 RGB RAW 0-255, no /255 (verified 41/50 RAW vs 25/50 divided).
## Quality screen (heuristic, limited)
Basic checks for too small/dark/bright/blank/low-gradient images return REVIEW. These heuristics do NOT detect all unsuitable images: wrong tissue, non-cell photos, poor staining, out-of-focus cell with sharp background, or whole-slide images may pass. Human must confirm image is a suitable cropped cell.
## Limits
SIPaKMeD cropped cells only. Not validated on whole slides, phone photos, other labs/stains, real clinical workflow.
## Safety
Max 5MB, actual JPEG/PNG format verified from file bytes (not filename/content-type), max 20 megapixels, empty/corrupt rejected, thread lock.
