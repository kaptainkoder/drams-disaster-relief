# DRAMS — Disaster Response & Management System

🥇 **Gold winner — Smart India Hackathon 2020** (Team NumeroUno)

DRAMS watches live video feeds (CCTV / drone footage) and raises real-time alerts when it detects **fire** or **flooding**, feeding a Django coordination dashboard backed by MongoDB so relief teams can respond faster.

## How it works

```
video feed ──► frame sampler ──► CNN classifier (fire / flood / neutral)
                                      │  rolling prediction averaging
                                      ▼
                     MJPEG live stream to browser (webstreaming.py)
                                      │
                                      ▼
                     DRAMS Django app + MongoDB (alerts, coordination)
```

- **Detection models** — VGG16 transfer learning (Keras / TensorFlow 1.x), trained with cyclical learning rates (`clr_callback.py`) and an LR-range finder (`learningratefinder.py`) for fast convergence on a hackathon clock.
- **Video inference** — `firedetector/` and `flooddetector/` run per-frame predictions with rolling averaging (`prediction_on_video/predictdisaster.py`) to suppress single-frame false positives.
- **Live streaming** — `webstreaming.py` serves the annotated detection stream to the browser in real time.
- **DRAMS app** — `DRAMS/` is the Django dashboard that surfaces alerts and coordination data, persisted in MongoDB.

## Repository layout

| Path | What it is |
|---|---|
| `train.py` | Trains the fire/flood CNN (VGG16 fine-tune, CLR schedule) |
| `predict_fire.py` / `predict_flood.py` | Single-source inference entry points |
| `firedetector/`, `flooddetector/` | Model config, CLR utilities, video-stream prediction |
| `webstreaming.py` | Live annotated video stream to the browser |
| `DRAMS/` | Django coordination dashboard (MongoDB-backed) |

## Running (2020-era stack)

```bash
pip install -r requirements.txt        # TensorFlow 1.x era — use Python 3.6/3.7
python train.py --lr-find 1            # find LR range
python train.py                        # train
python webstreaming.py                 # live detection stream
cd DRAMS && python manage.py runserver # dashboard (set your own SECRET_KEY / SendGrid key in settings.py)
```

## My role & provenance

This was a team build for Smart India Hackathon 2020. I ([@kaptainkoder](https://github.com/kaptainkoder)) owned the **computer-vision pipeline** — the fire and flood detection models, the cyclical-LR training setup, video-stream inference — and the **MongoDB integration** (see the `fire detection`, `flood detection`, and `MongoDB database` commits). Teammates built the dashboard UI; their commits keep their original authorship.

This is a mirror of our team repository (which is private), published with history intact. Secrets and committed caches were scrubbed from history before publishing; the placeholder values in `DRAMS/settings.py` mark where live keys used to be. Detector scaffolding was adapted from PyImageSearch's fire-detection tutorial material, as was standard for SIH teams — the DRAMS integration, flood model, streaming, and dashboard wiring are ours.

> **Status:** frozen at its 2020 hackathon state (TensorFlow 1.x, Django 3.0). Kept as a record of the build, not maintained.
