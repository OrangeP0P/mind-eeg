<h1 align="center">
  <img src="assets/mind-eeg-logo.png" width="60" align="top" alt=""> MIND-EEG
</h1>

<p align="center"><strong>Scaling EEG Foundation Models with 800k Hours of Heterogeneous Data</strong></p>

<p align="center">
  <a href="https://mind.eeg.fm/"><img alt="EEG pretraining: 800k hours" src="https://img.shields.io/badge/EEG-800k%20hours-1479CE?style=flat-square"></a>
  <a href="https://mind.eeg.fm/"><img alt="Data volume: 100 TB" src="https://img.shields.io/badge/Data-100%20TB-4F61CA?style=flat-square"></a>
  <a href="https://mind.eeg.fm/#results"><img alt="EEG Models: 61" src="https://img.shields.io/badge/EEG%20Models-61-6F42C1?style=flat-square"></a>
  <a href="https://eeg.fm/benchmarks/datasets/"><img alt="Downstream Tasks: 57" src="https://img.shields.io/badge/Downstream%20Tasks-57-138A75?style=flat-square"></a>
  <a href="https://huggingface.co/OrangeJuicy/mind-eeg"><img alt="Hugging Face weights" src="https://img.shields.io/badge/Hugging%20Face-Weights-FFD21E?style=flat-square&amp;logo=huggingface&amp;logoColor=FFD21E"></a>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2612.24072"><strong>📄&nbsp;Paper</strong></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://mind.eeg.fm/"><strong>🌐&nbsp;Project&nbsp;Page</strong></a>
</p>

<a name="benchmark-rankings"></a>

![MIND-EEG architecture and performance across pretraining hours. MIND-EEG-base leads the non-bipolar leaderboard and MIND-EEG-large leads the bipolar leaderboard.](assets/mind-overview.png)

We pretrained **MIND-EEG** on **800,000 hours of EEG** recorded with different electrode layouts and sampling rates. The encoder maps electrodes to a shared head space and encodes the time of each EEG patch in seconds.

<a name="highlights"></a>

## ✨ Highlights

- **Pretraining data.** The pretraining corpus spans **100 TB** and includes **800k hours of EEG** from 353 datasets. To our knowledge, it is the largest multi-domain corpus reported to date for pretraining a general-purpose EEG foundation model.
- **Data and model scaling.** Mean balanced accuracy improved with both more pretraining data and larger models.
- **State-of-the-art performance.** On our large-scale benchmark, MIND-EEG achieved top scores in both cross-subject and within-subject evaluations with full fine-tuning and linear probing.

## 🤗 Pretrained Weights

| Model name | Pretraining hours | Hidden dim | Heads | Layers | Download link |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **MIND-Tiny** | 800k | 384 | 6 | 10 | [Download](https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-tiny.safetensors?download=true) |
| **MIND-Small** | 800k | 384 | 6 | 22 | [Download](https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-small.safetensors?download=true) |
| **MIND-Base** | 800k | 512 | 8 | 22 | [Download](https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-base.safetensors?download=true) |
| **MIND-Large** | 800k | 640 | 10 | 22 | [Download](https://huggingface.co/OrangeJuicy/mind-eeg/resolve/main/mind-large.safetensors?download=true) |
| **MIND-Huge** | 1000K | — | — | — | Coming Soon |
| **MIND-Giant** | 1000K | — | — | — | Coming Soon |

<a name="quick-start"></a>

## 🚀 Quick Start

### Step 1: 📦 Install [EEG-Arena](https://github.com/OrangeP0P/eeg-arena)

```bash
git clone https://github.com/OrangeP0P/eeg-arena.git
cd eeg-arena
pip install -r requirements.txt
```

### Step 2: 🗂️ Prepare the downstream datasets

#### Option 1: 🛠️ Build caches from raw data

You can build any task from raw recordings. Download the recordings from the sources below and follow each provider’s access terms. **<ins>EEG-Arena will automatically build the downstream dataset during evaluation.</ins>**

<details>
<summary><strong>📋 Download links and evaluation tasks for all 19 datasets</strong></summary>

| Dataset | Task | Dataset \| Task ID used in EEG-Arena | Classes | Source |
|:---|:---|:---|---:|:---|
| BCIC-IV-1 | Left-hand vs. foot imagery | <code>bcic_iv_1:<wbr>motor_imagery_left_foot_2class</code> | 2 | [BCI Competition](https://bbci.de/competition/iv/download/) |
| BCIC-IV-2A | Left- vs. right-hand imagery | <code>bcic_iv_2a:<wbr>motor_imagery_left_right_2class</code> | 2 | [BCI Competition](https://bbci.de/competition/iv/download/) |
| BCIC-IV-2B | Left- vs. right-hand imagery | <code>bcic_iv_2b:<wbr>motor_imagery_left_right_2class</code> | 2 | [BCI Competition](https://bbci.de/competition/iv/download/) |
| PhysioNet-MI | Left hand, right hand, both fists or both feet | <code>physionet_eegmmidb:<wbr>motor_imagery_left_right_both_fists_feet_4class</code> | 4 | [PhysioNet](https://physionet.org/content/eegmmidb/1.0.0/) |
| Large-MI | Individual-finger imagery | <code>figshare_largemi:<wbr>motor_imagery_fingers_5class</code> | 5 | [Figshare](https://springernature.figshare.com/collections/_/3917698) |
| SHU-MI | Left- vs. right-hand imagery | <code>figshare_shudb:<wbr>motor_imagery_left_right_2class</code> | 2 | [Figshare](https://doi.org/10.6084/m9.figshare.19228725.v1) |
| Meng2019 | Cursor control (minus vs. plus) | <code>figshare_meng2019:<wbr>cursor_control_minus_plus_2class</code> | 2 | [Figshare](https://figshare.com/articles/online_resource/7959572) |
| HGD | Left- vs. right-hand imagery | <code>other_highgammadataset:<wbr>motor_imagery_left_right_2class</code> | 2 | [G-Node](https://web.gin.g-node.org/robintibor/high-gamma-dataset/) |
| OpenBMI | Left- vs. right-hand imagery | <code>other_openbmi:<wbr>motor_imagery_left_right_2class</code> | 2 | [GigaDB](https://gigadb.org/dataset/100542) |
| CAP-Sleep | Cyclic alternating pattern detection (14 s) | <code>physionet_capslpdb:<wbr>cap_detection_14s_2class</code> | 2 | [PhysioNet](https://physionet.org/content/capslpdb/1.0.0/) |
| HMC-Sleep | Sleep vs. wake (30 s) | <code>physionet_hmcsleepstaging:<wbr>sleep_wake_detection_30s_2class</code> | 2 | [PhysioNet](https://physionet.org/content/hmc-sleep-staging/1.1/) |
| UCDDB-Sleep | Sleep staging (30 s) | <code>physionet_ucddb:<wbr>sleep_staging_30s_6class</code> | 6 | [PhysioNet](https://physionet.org/content/ucddb/1.0.0/) |
| TUSL | Background slowing detection | <code>tuh_eeg_slowing:<wbr>background_slowing_detection_2class</code> | 2 | [TUH](https://isip.piconepress.com/projects/nedc/html/tuh_eeg/) |
| TUEV | Epileptiform event detection | <code>tuh_eeg_events:<wbr>epileptiform_event_detection_2class</code> | 2 | [TUH](https://isip.piconepress.com/projects/nedc/html/tuh_eeg/) |
| EEGMat | Mental arithmetic vs. rest | <code>physionet_eegmat:<wbr>mental_arithmetic_rest_2class</code> | 2 | [PhysioNet](https://physionet.org/content/eegmat/1.0.0/) |
| KUL-AAD | Attended side (left vs. right) | <code>zenodo_kul:<wbr>auditory_attention_attended_side_2class</code> | 2 | [Zenodo](https://zenodo.org/records/4004271) |
| DTU-AAD | Attended speaker (male vs. female) | <code>zenodo_dtu:<wbr>auditory_attention_male_female_2class</code> | 2 | [Zenodo](https://zenodo.org/records/1199011) |
| Kaggle-INRIA | P300 feedback (correct vs. incorrect) | <code>kaggle_inria:<wbr>p300_feedback_correctness_2class</code> | 2 | [Kaggle](https://www.kaggle.com/c/inria-bci-challenge/data) |
| SEED | Emotion recognition | <code>other_seed:<wbr>emotion_recognition_3class</code> | 3 | [BCMI](https://bcmi.sjtu.edu.cn/home/seed/downloads.html) |

</details>

<details>
<summary><strong>📂 Where to put the raw files for each dataset</strong></summary>

Use the default `data/raw/` layout below, or specify a custom path for each dataset in EEG-Arena’s [`datasets/__init__.py`](https://github.com/OrangeP0P/eeg-arena/blob/main/datasets/__init__.py).

```text
data/raw/
├── bcic_iv_1/
│   ├── BCICIV_calib_ds1a_1000Hz.mat
│   ├── BCICIV_calib_ds1f_1000Hz.mat
│   └── …
├── bcic_iv_2a/
│   ├── A01T.gdf
│   ├── A01E.gdf
│   ├── A01E.mat
│   └── …
├── bcic_iv_2b/
│   ├── B0101T.gdf
│   ├── B0104E.gdf
│   ├── B0104E.mat
│   └── …
├── physionet_eegmmidb/
│   ├── S001/S001R04.edf
│   ├── S001/S001R04.edf.event
│   └── …
├── figshare_largemi/
│   ├── 5F-SubjectA-160405-5St-SGLHand.mat
│   └── …
├── figshare_shudb/
│   ├── edf/sub-001_ses-01_task_motorimagery_eeg.edf
│   ├── events/sub-001_ses-01_task_motorimagery_events.tsv
│   └── …
├── figshare_meng2019/
│   ├── Exp1/Subj10_S01_Exp1.mat
│   ├── Exp2/Subj22_S01_Exp2.mat
│   ├── Exp3/Subj42_S03_Exp3.mat
│   └── …
├── other_highgammadataset/
│   ├── High Gamma Dataset/train/1.edf
│   ├── High Gamma Dataset/test/1.edf
│   └── …
├── other_openbmi/OpenBMI/
│   ├── sess01_subj01_EEG_MI.mat
│   └── …
├── physionet_capslpdb/
│   ├── brux1.edf
│   ├── brux1.txt
│   └── …
├── physionet_hmcsleepstaging/
│   └── physionet.org/files/hmc-sleep-staging/1.1/recordings/
│       ├── SN001.edf
│       ├── SN001_sleepscoring.txt
│       └── …
├── physionet_ucddb/physionet.org/files/ucddb/1.0.0/
│   ├── ucddb002.rec
│   ├── ucddb002_stage.txt
│   └── …
├── tuh_eeg_slowing/
│   ├── v2.0.1/edf/*/*/*/*.edf
│   ├── v2.0.1/edf/*/*/*/*.csv
│   └── …
├── tuh_eeg_events/
│   ├── v2.0.1/edf/train/*/*.edf
│   ├── v2.0.1/edf/train/*/*.rec
│   ├── v2.0.1/edf/eval/*/*.edf
│   ├── v2.0.1/edf/eval/*/*.rec
│   └── …
├── physionet_eegmat/
│   ├── Subject00_1.edf
│   ├── Subject00_2.edf
│   ├── subject-info.csv
│   └── …
├── zenodo_kul/
│   ├── EEG/S1.mat
│   └── …
├── zenodo_dtu/Processed_EEG/
│   ├── S1_struct.mat
│   └── …
├── kaggle_inria/
│   ├── Data_S01_Sess01.csv
│   ├── TrainLabels.csv
│   └── …
└── other_seed/SEED_EEG/Preprocessed_EEG/
    ├── 1_20131027.mat
    ├── label.mat
    └── …
```

</details>

#### Option 2: ⚡ Download prebuilt caches

To speed up evaluation, we provide [prebuilt caches on ModelScope](https://www.modelscope.cn/datasets/orangeeg/eeg-arena) for selected datasets that permit redistribution.

<details>
<summary><strong>📥 Download the 13 task caches using ModelScope (~43 GB)</strong></summary>

```bash
# Download 13 task caches (~43 GB) into ./data/cache/
pip install modelscope-hub &&
mkdir -p ./data/cache &&
modelscope download orangeeg/eeg-arena --repo-type dataset --local-dir ./data/.mind-download \
  --include \
  caches/reve/physionet_eegmmidb/{locator.csv,'motor_imagery_left_right_both_fists_feet_4class/*'} \
  caches/reve/figshare_largemi/{locator.csv,'motor_imagery_fingers_5class/*'} \
  caches/reve/figshare_shudb/{locator.csv,'motor_imagery_left_right_2class/*'} \
  caches/reve/figshare_meng2019/{locator.csv,'cursor_control_minus_plus_2class/*'} \
  caches/reve/other_highgammadataset/{locator.csv,'motor_imagery_left_right_2class/*'} \
  caches/reve/other_openbmi/{locator.csv,'motor_imagery_left_right_2class/*'} \
  caches/reve/physionet_capslpdb/{locator.csv,'cap_detection_14s_2class/*'} \
  caches/reve/physionet_hmcsleepstaging/{locator.csv,'sleep_wake_detection_30s_2class/*'} \
  caches/reve/physionet_ucddb/{locator.csv,'sleep_staging_30s_6class/*'} \
  caches/reve/tuh_eeg_events/{locator.csv,'epileptiform_event_detection_2class/*'} \
  caches/reve/physionet_eegmat/{locator.csv,'mental_arithmetic_rest_2class/*'} \
  caches/reve/zenodo_kul/{locator.csv,'auditory_attention_attended_side_2class/*'} \
  caches/reve/zenodo_dtu/{locator.csv,'auditory_attention_male_female_2class/*'} &&
mv ./data/.mind-download/caches/reve/*/ ./data/cache/
```

</details>

### Step 3: 🧠 Prepare the model weights

From the EEG-Arena repository root, use the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/en/guides/cli) to download all four [MIND-EEG checkpoints](https://huggingface.co/OrangeJuicy/mind-eeg/tree/main) (1.17 GB).

```bash
hf download OrangeJuicy/mind-eeg --include "mind-*.safetensors" \
  --local-dir models/Weights/MIND
```

Directory structure in EEG-Arena

```text
eeg-arena/
└── models/
    └── Weights/
        └── MIND/
            ├── mind-tiny.safetensors
            ├── mind-small.safetensors
            ├── mind-base.safetensors
            └── mind-large.safetensors
```

### Step 4: ⚡ Run the experiments

**Fine-tune MIND-EEG-base on LargeMI for one epoch**

```bash
python -u run_single_experiment.py --model mind --variant base \
  --dataset figshare_largemi --task motor_imagery_fingers_5class \
  --split_mode ws --fold 4 --input_format raw --channel_system all \
  --cache_dir ./data/cache --batch_size 64 --epochs 1
```

<a name="reproduce-the-paper-benchmarks"></a>

**Reproduce the paper’s results using configs**

```bash
VARIANT=base  # tiny, small, base, or large

python -u run_batch_experiments.py \
  --config "configs/mind-eeg/mind__${VARIANT}.json" \
  --gpus 0 1 2 3 4 5 6 7 --processes-per-gpu 1 \
  --output-dir "./experiments/output/mind_${VARIANT}"
```

EEG-Arena provides a configuration file for each MIND-EEG variant to reproduce our results.

```text
eeg-arena/
└── configs/
    └── mind-eeg/
        ├── mind__tiny.json
        ├── mind__small.json
        ├── mind__base.json
        └── mind__large.json
```
