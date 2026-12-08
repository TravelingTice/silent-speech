import argparse
import os
import subprocess
import sys
import tempfile
import time

import cv2
import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "auto_avsr"))

from datamodule.transforms import VideoTransform
from lightning import ModelModule
from preparation.detectors.mediapipe.detector import LandmarksDetector
from preparation.detectors.mediapipe.video_process import VideoProcess


def load_frames(path):
    # model was trained on 25fps video
    with tempfile.NamedTemporaryFile(suffix=".mp4") as tmp:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-r", "25", "-an", tmp.name], check=True)
        cap = cv2.VideoCapture(tmp.name)
        frames = []
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    return np.stack(frames)


class LipReader:
    def __init__(self, ckpt=os.path.join(HERE, "vsr_big.pth")):
        self.detector = LandmarksDetector()
        self.process = VideoProcess(convert_gray=False)
        self.transform = VideoTransform(subset="test")
        self.model = ModelModule(argparse.Namespace(modality="video"))
        self.model.model.load_state_dict(torch.load(ckpt, map_location="cpu"))
        self.model.eval()

    def __call__(self, path):
        video = load_frames(path)
        video = self.process(video, self.detector(video))
        video = self.transform(torch.tensor(video).permute(0, 3, 1, 2))
        with torch.no_grad():
            return self.model(video)


if __name__ == "__main__":
    reader = LipReader()
    for path in sys.argv[1:]:
        t = time.time()
        print(f"{path}: {reader(path)}  ({time.time() - t:.1f}s)")
