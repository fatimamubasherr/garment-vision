# GarmentVision | What slipped past inspection?

**Computer vision · YOLOv8 · Python · Quality control**

During a prototype demo, we tried a torn pair of trousers. The detector missed the tear. That left me with a question I could test against a separate batch of images. When the dashboard says PASS, how often does the reference label disagree?

[Download the interactive inspection desk](https://raw.githubusercontent.com/fatimamubasherr/garment-vision/main/docs/index.html) (18 MB) and open the saved HTML in a browser. Switch between missed reviews, flags with no class match and flags with at least one matching class. Toggle the yellow reference boxes or export a per-image CSV.

## What I found

All 157 test images had defect annotations. The saved run produced 154 detections across 108 flagged images. That gives **68.8% image-level recall for any flag** and **49 missed reviews**. In 85 images, at least one predicted class matched a reference class. A further 23 triggered review with no class overlap.

| Class | Images labeled | Same class predicted | Image-level recall |
| --- | ---: | ---: | ---: |
| ThreadError | 73 | 25 | 34.2% |
| Stain | 24 | 10 | 41.7% |
| Cut | 36 | 25 | 69.4% |
| Hole | 37 | 26 | 70.3% |

Images may carry several labels. Each class counts at most once per image. A thread error appeared in 32 of the 49 missed reviews. I would prioritize those examples and collect verified clean garments before considering any automatic release decision.

## Reproduce the audit

The included predictions.csv retains the image basename, status, class and confidence from the original batch report. Get [Fabric defect detection v2](https://universe.roboflow.com/yolov7-vdg8u/fabric-defect-detection-jdyz3/dataset/2) in YOLO detection format. Use the same test split, filenames and class order (Cut, Hole, Stain, ThreadError). In the original archive the test directory is under Fabric defect detection/. Run from this directory with Python 3.10 or later.

```sh
python audit.py predictions.csv "Fabric defect detection.zip"
python build.py predictions.csv "Fabric defect detection.zip"
python test_audit.py "Fabric defect detection.zip"
```

The first command prints counts and writes audit.json. The second rebuilds the offline viewer with the original JPEGs and switchable reference overlays. The third checks the published counts. The packaged viewer is ready to use without the ZIP.

## Scope

This is a retrospective evaluation of recorded predictions. It does not contain the detector, its weights or the original Streamlit application. Bounding boxes are available only for the reference annotations. Spatial accuracy, IoU and mAP cannot be inferred. There are no clean test images to estimate the false alarm rate on clean garments. These results do not measure performance on a factory line.

Test images and reference annotations from Fabric defect detection, version 2, Roboflow workspace yolov7-vdg8u, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Images are embedded unchanged with optional box overlays. Analysis and visualization by Fatima Mubasher.
