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
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-2EA44F?style=flat-square"></a>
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

<a name="pretrained-weights"></a>

## 🤗 Pretrained Weights

Use the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/en/guides/cli) to download all four MIND-EEG checkpoints.

```bash
hf download OrangeJuicy/mind-eeg --local-dir models/Weights/MIND
```

| Model name | Pretraining hours | Hidden dim | Heads | Layers | Weights |
| :--- | :---: | :---: | :---: | :---: | :---: |
| MIND-Tiny | 800k | 384 | 6 | 10 | [🤗 Hugging Face](https://huggingface.co/OrangeJuicy/mind-eeg) |
| MIND-Small | 800k | 384 | 6 | 22 | [🤗 Hugging Face](https://huggingface.co/OrangeJuicy/mind-eeg) |
| MIND-Base | 800k | 512 | 8 | 22 | [🤗 Hugging Face](https://huggingface.co/OrangeJuicy/mind-eeg) |
| MIND-Large | 800k | 640 | 10 | 22 | [🤗 Hugging Face](https://huggingface.co/OrangeJuicy/mind-eeg) |
| MIND-Huge | 1000K | — | — | — | Coming Soon |
| MIND-Giant | 1000K | — | — | — | Coming Soon |

<a name="quick-start"></a>

## 🚀 Quick Start

### Step 1: 📦 Install [EEG-Arena](https://github.com/OrangeP0P/eeg-arena)

EEG-Arena is a large-scale benchmarking platform for EEG models, covering **57 downstream tasks** and **74 EEG models**.

```bash
git clone https://github.com/OrangeP0P/eeg-arena.git
cd eeg-arena
pip install -r requirements.txt
```

### Step 2: 🗂️ Prepare the downstream datasets

#### Option 1: 🛠️ Build caches from raw data

You can build any task from raw recordings. Download the recordings from the sources below and follow each provider’s access terms. **<ins>EEG-Arena will automatically build the downstream dataset during evaluation.</ins>**

<details>
<summary><strong>📋 Download links and evaluation tasks for all evaluated datasets</strong></summary>

| Dataset | Task | Source | Dataset&nbsp;\|&nbsp;Task&nbsp;ID&nbsp;used&nbsp;in&nbsp;EEG&#8209;Arena |
|:---|:---|:---|:---|
| BCIC&#8209;IV&#8209;1 | Left&#8209;hand&nbsp;vs.&nbsp;foot&nbsp;imagery | [BCI&nbsp;Competition](https://bbci.de/competition/iv/download/) | `bcic_iv_1:motor_imagery_left_foot_2class` |
| BCIC&#8209;IV&#8209;2A | Left&#8209;&nbsp;vs.&nbsp;right&#8209;hand&nbsp;imagery | [BCI&nbsp;Competition](https://bbci.de/competition/iv/download/) | `bcic_iv_2a:motor_imagery_left_right_2class` |
| BCIC&#8209;IV&#8209;2B | Left&#8209;&nbsp;vs.&nbsp;right&#8209;hand&nbsp;imagery | [BCI&nbsp;Competition](https://bbci.de/competition/iv/download/) | `bcic_iv_2b:motor_imagery_left_right_2class` |
| PhysioNet&#8209;MI | Left&nbsp;hand,&nbsp;right&nbsp;hand,&nbsp;both&nbsp;fists&nbsp;or&nbsp;both&nbsp;feet | [PhysioNet](https://physionet.org/content/eegmmidb/1.0.0/) | `physionet_eegmmidb:motor_imagery_left_right_both_fists_feet_4class` |
| Large&#8209;MI | Individual&#8209;finger&nbsp;imagery | [Figshare](https://springernature.figshare.com/collections/_/3917698) | `figshare_largemi:motor_imagery_fingers_5class` |
| SHU&#8209;MI | Left&#8209;&nbsp;vs.&nbsp;right&#8209;hand&nbsp;imagery | [Figshare](https://doi.org/10.6084/m9.figshare.19228725.v1) | `figshare_shudb:motor_imagery_left_right_2class` |
| Meng2019 | Cursor&nbsp;control&nbsp;(minus&nbsp;vs.&nbsp;plus) | [Figshare](https://figshare.com/articles/online_resource/7959572) | `figshare_meng2019:cursor_control_minus_plus_2class` |
| HGD | Left&#8209;&nbsp;vs.&nbsp;right&#8209;hand&nbsp;imagery | [G&#8209;Node](https://web.gin.g-node.org/robintibor/high-gamma-dataset/) | `other_highgammadataset:motor_imagery_left_right_2class` |
| OpenBMI | Left&#8209;&nbsp;vs.&nbsp;right&#8209;hand&nbsp;imagery | [GigaDB](https://gigadb.org/dataset/100542) | `other_openbmi:motor_imagery_left_right_2class` |
| CAP&#8209;Sleep | Cyclic&nbsp;alternating&nbsp;pattern&nbsp;detection&nbsp;(14&nbsp;s) | [PhysioNet](https://physionet.org/content/capslpdb/1.0.0/) | `physionet_capslpdb:cap_detection_14s_2class` |
| HMC&#8209;Sleep | Sleep&nbsp;vs.&nbsp;wake&nbsp;(30&nbsp;s) | [PhysioNet](https://physionet.org/content/hmc-sleep-staging/1.1/) | `physionet_hmcsleepstaging:sleep_wake_detection_30s_2class` |
| UCDDB&#8209;Sleep | Sleep&nbsp;staging&nbsp;(30&nbsp;s) | [PhysioNet](https://physionet.org/content/ucddb/1.0.0/) | `physionet_ucddb:sleep_staging_30s_6class` |
| TUSL | Background&nbsp;slowing&nbsp;detection | [TUH](https://isip.piconepress.com/projects/nedc/html/tuh_eeg/) | `tuh_eeg_slowing:background_slowing_detection_2class` |
| TUEV | Epileptiform&nbsp;event&nbsp;detection | [TUH](https://isip.piconepress.com/projects/nedc/html/tuh_eeg/) | `tuh_eeg_events:epileptiform_event_detection_2class` |
| EEGMat | Mental&nbsp;arithmetic&nbsp;vs.&nbsp;rest | [PhysioNet](https://physionet.org/content/eegmat/1.0.0/) | `physionet_eegmat:mental_arithmetic_rest_2class` |
| KUL&#8209;AAD | Attended&nbsp;side&nbsp;(left&nbsp;vs.&nbsp;right) | [Zenodo](https://zenodo.org/records/4004271) | `zenodo_kul:auditory_attention_attended_side_2class` |
| DTU&#8209;AAD | Attended&nbsp;speaker&nbsp;(male&nbsp;vs.&nbsp;female) | [Zenodo](https://zenodo.org/records/1199011) | `zenodo_dtu:auditory_attention_male_female_2class` |
| Kaggle&#8209;INRIA | P300&nbsp;feedback&nbsp;(correct&nbsp;vs.&nbsp;incorrect) | [Kaggle](https://www.kaggle.com/c/inria-bci-challenge/data) | `kaggle_inria:p300_feedback_correctness_2class` |
| SEED | Emotion&nbsp;recognition | [BCMI](https://bcmi.sjtu.edu.cn/home/seed/downloads.html) | `other_seed:emotion_recognition_3class` |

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

From the EEG-Arena repository root, use the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/en/guides/cli) to download all four [MIND-EEG checkpoints](https://huggingface.co/OrangeJuicy/mind-eeg/tree/main) and their configuration (1.17 GB total).

```bash
hf download OrangeJuicy/mind-eeg --local-dir models/Weights/MIND
```

Directory structure in EEG-Arena

```text
eeg-arena/
└── models/
    └── Weights/
        └── MIND/
            ├── README.md
            ├── config.json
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

## 📜 License

The MIND-EEG code is released under the [MIT License](LICENSE).
