# ECAPO: Calibrating Sufficient Separation in Multimodal Preference Optimization

**Accepted to AAAI 2027 (Main Technical Track)**

**Authors:** Kaili Huang\*, Hongming Zhang\*, Rui Shen†, Linjun Dai, Jiahao Wang, Hanming Deng, Lewei Lu, Jingwen Bai, Chenfan Qu, Jingjing Liu, Jian Liu  
(*Equal contribution, †Corresponding author)  
*Shanghai Jiao Tong University · SenseTime Research · Ant Group*

---

## Status

> **Code, exact LCS preprocessing utilities, and training scripts are coming soon!**

---

## Overview

**Evidence-Calibrated Asymmetric Preference Optimization (ECAPO)** addresses two coupled limitations of Direct Preference Optimization (DPO) for Large Vision-Language Models (LVLMs):

1. **Evidence-Calibrated Sufficient Gap:** Uses order-preserving longest common subsequence (LCS) alignment to quantify effective contrastive evidence and calibrate a pair-specific sufficient separation target $\tau_i = \delta N_i^{\mathrm{eff}}$.
2. **Minimum-Intervention Asymmetric Control:** Selects the smallest feasible rejected-side coefficient subject to the pair-specific target, mitigating likelihood displacement while preserving chosen-response likelihood and general multimodal capabilities.

---

## Citation

```bibtex
@inproceedings{huang2027ecapo,
  title={{ECAPO}: Calibrating Sufficient Separation in Multimodal Preference Optimization},
  author={Huang, Kaili and Zhang, Hongming and Shen, Rui and Dai, Linjun and Wang, Jiahao and Deng, Hanming and Lu, Lewei and Bai, Jingwen and Qu, Chenfan and Liu, Jingjing and Liu, Jian},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence (AAAI)},
  year={2027}
}
```
