# Silent Speech

Lip reading from your webcam. Hold space, mouth a sentence without making a sound, and get the text back. No microphone is used and everything runs on your own machine.

The AirPods versions going around recognize a handful of phrases you train first. This one is open vocabulary: any English sentence, no training.

## Run it

You need [uv](https://docs.astral.sh/uv/), ffmpeg (`brew install ffmpeg`) and about 4 GB of disk.

```sh
git clone https://github.com/TravelingTice/silent-speech.git
cd silent-speech
./setup.sh
.venv/bin/python demo.py
```

Open http://127.0.0.1:5757 and allow camera access.

You can also transcribe video files directly:

```sh
.venv/bin/python lipread.py clip.mp4
```

## Tips

- Sit close to the camera, face it straight on, and have good light on your face.
- Over-enunciate a little. The model was trained on people speaking out loud, so silent mouthing is harder for it.
- Short everyday sentences work best. Expect mistakes: even on its test set it gets about 1 in 5 words wrong.

## How it works

1. The browser records your webcam (video only) while you hold space.
2. MediaPipe finds your face and crops a stabilized patch around your mouth at 25 fps.
3. [Auto-AVSR](https://github.com/mpc001/auto_avsr) (Imperial College London), a conformer model trained on 3,291 hours of talking-face video, decodes the mouth movements into text.

On an Apple M4 a few seconds of video takes about 5 seconds to read.

## Credits

The model and preprocessing come from [Auto-AVSR](https://github.com/mpc001/auto_avsr) by Pingchuan Ma et al. (Apache 2.0). `setup.sh` clones it at a pinned commit and downloads their `vsr_trlrs2lrs3vox2avsp_base` checkpoint. The pretrained weights may carry their own terms from the datasets they were trained on, so check upstream before using them commercially.

> Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. *Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.* ICASSP 2023.
