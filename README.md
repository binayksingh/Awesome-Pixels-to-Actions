# Awesome Pixels-to-Actions (P2A) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated, continuously updated list of papers on **spatiotemporal understanding**, from visual perception to Vision-Language-Action (VLA) models, organized by the **Pixels-to-Actions (P2A) hierarchy** introduced in the review:

> **From Pixels to Actions: A Comprehensive Review of Spatiotemporal Understanding from Visual Perception to Vision-Language-Action Models.**
> Binay Kumar Singh and Niels Da Vitoria Lobo. *Journal of Imaging* (MDPI), Special Issue "From Visual Perception to Spatiotemporal Understanding" (under review).
> Preprint: [doi:10.20944/preprints202611.2452.v1](https://doi.org/10.20944/preprints202611.2452.v1) · GitHub: [binayksingh/Awesome-Pixels-to-Actions](https://github.com/binayksingh/Awesome-Pixels-to-Actions)

![P2A overview](graphical_abstract.png)

## The P2A hierarchy

| Level | Capability | Typical tasks |
|---|---|---|
| **L1** | Visual perception | Detection, segmentation, open-vocabulary grounding |
| **L2** | Temporal perception | Tracking, point tracking, video object segmentation |
| **L3** | Spatial & 4D understanding | Depth, pose, feed-forward 3D/4D reconstruction, occupancy |
| **L4** | Spatiotemporal reasoning | Video LLMs, temporal grounding, spatial reasoning in MLLMs |
| **L5** | Predictive world modeling | Video/occupancy world models, trajectory forecasting |
| **L6** | Embodied action | VLA models for manipulation, navigation, and driving |

Currently listed: **286 papers**, sorted newest first within each section. All entries were verified against arXiv, CVF, NeurIPS, OpenReview, PMLR, ACL Anthology, RSS, IEEE, Springer, Nature, and other publisher records (December 2026).

## Contents

- [Related Surveys](#related-surveys)
- [Foundations: Backbones, Alignment, Tokenization, Sequence Models](#foundations-backbones-alignment-tokenization-sequence-models)
- [L1 — Visual Perception](#l1--visual-perception)
- [L2 — Temporal Perception](#l2--temporal-perception)
- [L3 — Spatial and 4D Understanding](#l3--spatial-and-4d-understanding)
- [L4 — Spatiotemporal Reasoning](#l4--spatiotemporal-reasoning)
- [L5 — Predictive World Modeling](#l5--predictive-world-modeling)
- [L6 — Embodied Action (Robotics and Driving)](#l6--embodied-action-robotics-and-driving)
- [Cross-Level Transfer and Streaming](#cross-level-transfer-and-streaming)
- [Applications: Medical, Remote Sensing, AR/VR, Surveillance, Digital Twins](#applications-medical-remote-sensing-arvr-surveillance-digital-twins)
- [Datasets and Benchmarks](#datasets-and-benchmarks)
- [Cross-Level Evidence Map](#cross-level-evidence-map)
- [Benchmark Results](#benchmark-results-from-the-review)
- [Citation](#citation)
- [Contributing](#contributing)

## Cross-Level Evidence Map

Which lower-level capabilities have been shown to improve higher-level ones? Line style shows the strength of the published evidence (Tables 25–26 of the review).

![Evidence map](evidence_map.png)

## Related Surveys

| Year | Title | Venue | Link |
|---|---|---|---|
| 2027 | **Urban State Representation for Autonomous Mobility: A Survey of Multimodal Perception, Architectures, Datasets, and Benchmarks** — Binay Kumar Singh, Niels Da Vitoria Lobo | IEEE/CVF WACV Workshops | [arXiv](https://arxiv.org/abs/2611.28129) |
| 2026 | **A Survey on Video Temporal Grounding with Multimodal Large Language Model** — Jianlong Wu, Wei Liu, Ye Liu et al. | IEEE Trans. Pattern Anal. Mach. Intell. | [DOI](https://doi.org/10.1109/TPAMI.2025.3615586) |
| 2026 | **A Survey on Vision-Language-Action Models for Embodied AI** — Yueen Ma, Zixing Song, Yuzheng Zhuang et al. | IEEE Trans. Neural Netw. Learn. Syst. | [DOI](https://doi.org/10.1109/TNNLS.2025.3650584) |
| 2026 | **Efficiency and Temporal Reasoning in Transformer-Based Video Object Detection: A Systematic Review** — Yiannis Keravnos, Anastasia Ioannou, Andreas Papadopoulos et al. | J. Imaging | [DOI](https://doi.org/10.3390/jimaging12090419) |
| 2026 | **Vision-Language-Action in Robotics: A Survey of Datasets, Benchmarks, and Data Engines** — Ziyao Wang, Bingying Wang, Hanrong Zhang et al. | Trans. Mach. Learn. Res. |  |
| 2025 | **3D and 4D World Modeling: A Survey** — Lingdong Kong, Wesley Yang, Jianbiao Mei et al. | arXiv | [arXiv](https://arxiv.org/abs/2509.07996) |
| 2025 | **A Comprehensive Survey on World Models for Embodied AI** — Xinqing Li, Xin He, Le Zhang et al. | arXiv | [arXiv](https://arxiv.org/abs/2510.16732) |
| 2025 | **A Survey on Efficient Vision-Language-Action Models** — Zhaoshu Yu, Bo Wang, Pengpeng Zeng et al. | arXiv | [arXiv](https://arxiv.org/abs/2510.24795) |
| 2025 | **A Survey on Vision-Language-Action Models for Autonomous Driving** — Sicong Jiang, Zilin Huang, Kangan Qian et al. | IEEE/CVF ICCV Workshops |  |
| 2025 | **A Survey on Vision-Language-Action Models: An Action Tokenization Perspective** — Yifan Zhong, Fengshuo Bai, Shaofei Cai et al. | arXiv | [arXiv](https://arxiv.org/abs/2507.01925) |
| 2025 | **An Anatomy of Vision-Language-Action Models: From Modules to Milestones and Challenges** — Chao Xu, Suyu Zhang, Yang Liu et al. | arXiv | [arXiv](https://arxiv.org/abs/2512.11362) |
| 2025 | **Large VLM-based Vision-Language-Action Models for Robotic Manipulation: A Survey** — Rui Shao, Wei Li, Lingsen Zhang et al. | arXiv | [arXiv](https://arxiv.org/abs/2508.13073) |
| 2025 | **Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks** — Xu Zheng, Zihao Dongfang, Lutao Jiang et al. | arXiv | [arXiv](https://arxiv.org/abs/2510.25760) |
| 2025 | **Pure Vision Language Action (VLA) Models: A Comprehensive Survey** — Dapeng Zhang, Jing Sun, Chenghui Hu et al. | arXiv | [arXiv](https://arxiv.org/abs/2509.19012) |
| 2025 | **Reconstructing 4D Spatial Intelligence: A Survey** — Yukang Cao, Jiahao Lu, Zhisheng Huang et al. | arXiv | [arXiv](https://arxiv.org/abs/2507.21045) |
| 2025 | **Spatial Reasoning in Multimodal Large Language Models: A Survey of Tasks, Benchmarks and Methods** — Weichen Liu, Qiyao Xue, Haoming Wang et al. | arXiv | [arXiv](https://arxiv.org/abs/2511.15722) |
| 2025 | **Video Understanding with Large Language Models: A Survey** — Yunlong Tang, Jing Bi, Siting Xu et al. | IEEE Trans. Circuits Syst. Video Technol. | [DOI](https://doi.org/10.1109/TCSVT.2025.3566695) |
| 2025 | **Vision-Language-Action (VLA) Models: Concepts, Progress, Applications and Challenges** — Ranjan Sapkota, Yang Cao, Konstantinos I. Roumeliotis et al. | arXiv | [arXiv](https://arxiv.org/abs/2505.04769) |
| 2024 | **From Seconds to Hours: Reviewing MultiModal Large Language Models on Comprehensive Long Video Understanding** — Heqing Zou, Tianze Luo, Guiyang Xie et al. | arXiv | [arXiv](https://arxiv.org/abs/2409.18938) |
| 2022 | **Event-Based Vision: A Survey** — Guillermo Gallego, Tobi Delbruck, Garrick Orchard et al. | IEEE Trans. Pattern Anal. Mach. Intell. | [DOI](https://doi.org/10.1109/TPAMI.2020.3008413) |

## Foundations: Backbones, Alignment, Tokenization, Sequence Models

| Year | Title | Venue | Link |
|---|---|---|---|
| 2026 | **DINOv3** — Oriane Simeoni, Huy V. Vo, Maximilian Seitzer et al. | NeurIPS | [arXiv](https://arxiv.org/abs/2508.10104) |
| 2024 | **DINOv2: Learning Robust Visual Features without Supervision** — Maxime Oquab, Timothee Darcet, Theo Moutakanni et al. | Trans. Mach. Learn. Res. |  |
| 2024 | **InternVideo2: Scaling Foundation Models for Multimodal Video Understanding** — Yi Wang, Kunchang Li, Xinhao Li et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-73013-9_23) |
| 2024 | **Language Model Beats Diffusion – Tokenizer is Key to Visual Generation** — Lijun Yu, Jose Lezama, Nitesh B. Gundavarapu et al. | ICLR |  |
| 2024 | **LLaMA-VID: An Image is Worth 2 Tokens in Large Language Models** — Yanwei Li, Chengyao Wang, Jiaya Jia | ECCV | [DOI](https://doi.org/10.1007/978-3-031-72952-2_19) |
| 2024 | **Mamba: Linear-Time Sequence Modeling with Selective State Spaces** — Albert Gu, Tri Dao | COLM |  |
| 2024 | **MovieChat: From Dense Token to Sparse Memory for Long Video Understanding** — Enxin Song, Wenhao Chai, Guanhong Wang et al. | CVPR |  |
| 2024 | **Revisiting Feature Prediction for Learning Visual Representations from Video** — Adrien Bardes, Quentin Garrido, Jean Ponce et al. | Trans. Mach. Learn. Res. |  |
| 2024 | **RoFormer: Enhanced Transformer with Rotary Position Embedding** — Jianlin Su, Murtadha Ahmed, Yu Lu et al. | Neurocomputing |  |
| 2024 | **VideoMamba: State Space Model for Efficient Video Understanding** — Kunchang Li, Xinhao Li, Yi Wang et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-73347-5_14) |
| 2024 | **Vision Mamba: Efficient Visual Representation Learning with Bidirectional State Space Model** — Lianghui Zhu, Bencheng Liao, Qian Zhang et al. | ICML |  |
| 2023 | **BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models** — Junnan Li, Dongxu Li, Silvio Savarese et al. | ICML |  |
| 2023 | **Occ3D: A Large-Scale 3D Occupancy Prediction Benchmark for Autonomous Driving** — Xiaoyu Tian, Tao Jiang, Longfei Yun et al. | NeurIPS D&B |  |
| 2023 | **Sigmoid Loss for Language Image Pre-Training** — Xiaohua Zhai, Basil Mustafa, Alexander Kolesnikov et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV51070.2023.01100) |
| 2023 | **Token Merging: Your ViT But Faster** — Daniel Bolya, Cheng-Yang Fu, Xiaoliang Dai et al. | ICLR |  |
| 2023 | **Visual Instruction Tuning** — Haotian Liu, Chunyuan Li, Qingyang Wu et al. | NeurIPS |  |
| 2022 | **BEVFormer: Learning Bird's-Eye-View Representation from Multi-Camera Images via Spatiotemporal Transformers** — Zhiqi Li, Wenhai Wang, Hongyang Li et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-20077-9_1) |
| 2022 | **Flamingo: A Visual Language Model for Few-Shot Learning** — Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc et al. | NeurIPS |  |
| 2022 | **FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness** — Tri Dao, Daniel Y. Fu, Stefano Ermon et al. | NeurIPS |  |
| 2022 | **Masked Autoencoders Are Scalable Vision Learners** — Kaiming He, Xinlei Chen, Saining Xie et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52688.2022.01553) |
| 2022 | **Video Swin Transformer** — Ze Liu, Jia Ning, Yue Cao et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52688.2022.00320) |
| 2022 | **VideoMAE: Masked Autoencoders are Data-Efficient Learners for Self-Supervised Video Pre-Training** — Zhan Tong, Yibing Song, Jue Wang et al. | NeurIPS |  |
| 2021 | **An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale** — Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov et al. | ICLR |  |
| 2021 | **Is Space-Time Attention All You Need for Video Understanding?** — Gedas Bertasius, Heng Wang, Lorenzo Torresani | ICML |  |
| 2021 | **Learning Transferable Visual Models From Natural Language Supervision** — Alec Radford, Jong Wook Kim, Chris Hallacy et al. | ICML |  |
| 2021 | **Swin Transformer: Hierarchical Vision Transformer Using Shifted Windows** — Ze Liu, Yutong Lin, Yue Cao et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV48922.2021.00986) |
| 2021 | **Taming Transformers for High-Resolution Image Synthesis** — Patrick Esser, Robin Rombach, Bjorn Ommer | CVPR | [DOI](https://doi.org/10.1109/CVPR46437.2021.01268) |
| 2021 | **ViViT: A Video Vision Transformer** — Anurag Arnab, Mostafa Dehghani, Georg Heigold et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV48922.2021.00676) |
| 2019 | **SlowFast Networks for Video Recognition** — Christoph Feichtenhofer, Haoqi Fan, Jitendra Malik et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV.2019.00630) |
| 2017 | **Attention Is All You Need** — Ashish Vaswani, Noam Shazeer, Niki Parmar et al. | NeurIPS |  |
| 2017 | **Neural Discrete Representation Learning** — Aaron van den Oord, Oriol Vinyals, Koray Kavukcuoglu | NeurIPS |  |
| 2017 | **Quo Vadis, Action Recognition? A New Model and the Kinetics Dataset** — Joao Carreira, Andrew Zisserman | CVPR | [DOI](https://doi.org/10.1109/CVPR.2017.502) |

## L1 — Visual Perception

| Year | Title | Venue | Link |
|---|---|---|---|
| 2026 | **Context-Aware Feature-Fusion for Co-occurring Object Detection in Autonomous Driving** — Binay Kumar Singh, Niels Da Vitoria Lobo | CVPR Workshops (Precognition) | [arXiv](https://arxiv.org/abs/2606.12628) |
| 2026 | **Contextually Enhanced Unknown Aware Contrastive Learning-Based Co-Occurring Object Detection** — Binay Kumar Singh, Niels Da Vitoria Lobo | IEEE Access | [DOI](https://doi.org/10.1109/ACCESS.2026.3718368) |
| 2026 | **SAM 3: Segment Anything with Concepts** — Nicolas Carion, Laura Gustafson, Yuan-Ting Hu et al. | ICLR |  |
| 2024 | **DETRs Beat YOLOs on Real-time Object Detection** — Yian Zhao, Wenyu Lv, Shangliang Xu et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.01605) |
| 2024 | **Florence-2: Advancing a Unified Representation for a Variety of Vision Tasks** — Bin Xiao, Haiping Wu, Weijian Xu et al. | CVPR |  |
| 2024 | **Grounding DINO: Marrying DINO with Grounded Pre-training for Open-Set Object Detection** — Shilong Liu, Zhaoyang Zeng, Tianhe Ren et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-72970-6_3) |
| 2024 | **YOLO-World: Real-Time Open-Vocabulary Object Detection** — Tianheng Cheng, Lin Song, Yixiao Ge et al. | CVPR |  |
| 2023 | **BEVFusion: Multi-Task Multi-Sensor Fusion with Unified Bird's-Eye View Representation** — Zhijian Liu, Haotian Tang, Alexander Amini et al. | ICRA |  |
| 2023 | **DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection** — Hao Zhang, Feng Li, Shilong Liu et al. | ICLR |  |
| 2023 | **Evaluating Object Hallucination in Large Vision-Language Models** — Yifan Li, Yifan Du, Kun Zhou et al. | EMNLP | [DOI](https://doi.org/10.18653/v1/2023.emnlp-main.20) |
| 2023 | **Segment Anything** — Alexander Kirillov, Eric Mintun, Nikhila Ravi et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV51070.2023.00371) |
| 2022 | **Grounded Language-Image Pre-Training** — Liunian Harold Li, Pengchuan Zhang, Haotian Zhang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52688.2022.01069) |
| 2022 | **Masked-Attention Mask Transformer for Universal Image Segmentation** — Bowen Cheng, Ishan Misra, Alexander G. Schwing et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52688.2022.00135) |
| 2022 | **Simple Open-Vocabulary Object Detection with Vision Transformers** — Matthias Minderer, Alexey Gritsenko, Austin Stone et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-20080-9_42) |
| 2021 | **Center-Based 3D Object Detection and Tracking** — Tianwei Yin, Xingyi Zhou, Philipp Krahenbuhl | CVPR | [DOI](https://doi.org/10.1109/CVPR46437.2021.01161) |
| 2021 | **Deformable DETR: Deformable Transformers for End-to-End Object Detection** — Xizhou Zhu, Weijie Su, Lewei Lu et al. | ICLR |  |
| 2021 | **DETR3D: 3D Object Detection from Multi-view Images via 3D-to-2D Queries** — Yue Wang, Vitor Campagnolo Guizilini, Tianyuan Zhang et al. | CoRL |  |
| 2020 | **End-to-End Object Detection with Transformers** — Nicolas Carion, Francisco Massa, Gabriel Synnaeve et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-030-58452-8_13) |
| 2020 | **nuScenes: A Multimodal Dataset for Autonomous Driving** — Holger Caesar, Varun Bankiti, Alex H. Lang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR42600.2020.01164) |
| 2019 | **Generalized Intersection Over Union: A Metric and a Loss for Bounding Box Regression** — Hamid Rezatofighi, Nathan Tsoi, JunYoung Gwak et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR.2019.00075) |
| 2019 | **LVIS: A Dataset for Large Vocabulary Instance Segmentation** — Agrim Gupta, Piotr Dollar, Ross Girshick | CVPR | [DOI](https://doi.org/10.1109/CVPR.2019.00550) |
| 2019 | **PointPillars: Fast Encoders for Object Detection from Point Clouds** — Alex H. Lang, Sourabh Vora, Holger Caesar et al. | CVPR |  |
| 2019 | **Reasoning-RCNN: Unifying Adaptive Global Reasoning into Large-Scale Object Detection** — Hang Xu, Chenhan Jiang, Xiaodan Liang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR.2019.00658) |
| 2018 | **Neural Motifs: Scene Graph Parsing with Global Context** — Rowan Zellers, Mark Yatskar, Sam Thomson et al. | CVPR |  |
| 2018 | **Relation Networks for Object Detection** — Han Hu, Jiayuan Gu, Zheng Zhang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR.2018.00378) |
| 2018 | **Structure Inference Net: Object Detection Using Scene-Level Context and Instance-Level Relationships** — Yong Liu, Ruiping Wang, Shiguang Shan et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR.2018.00730) |
| 2017 | **Mask R-CNN** — Kaiming He, Georgia Gkioxari, Piotr Dollar et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV.2017.322) |
| 2017 | **Scene Graph Generation by Iterative Message Passing** — Danfei Xu, Yuke Zhu, Christopher B. Choy et al. | CVPR |  |
| 2017 | **Spatial Memory for Context Reasoning in Object Detection** — Xinlei Chen, Abhinav Gupta | ICCV | [DOI](https://doi.org/10.1109/ICCV.2017.440) |
| 2016 | **You Only Look Once: Unified, Real-Time Object Detection** — Joseph Redmon, Santosh Divvala, Ross Girshick et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR.2016.91) |
| 2015 | **Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks** — Shaoqing Ren, Kaiming He, Ross Girshick et al. | NeurIPS |  |
| 2014 | **Microsoft COCO: Common Objects in Context** — Tsung-Yi Lin, Michael Maire, Serge Belongie et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-319-10602-1_48) |

## L2 — Temporal Perception

| Year | Title | Venue | Link |
|---|---|---|---|
| 2025 | **MegaSaM: Accurate, Fast and Robust Structure and Motion from Casual Dynamic Videos** — Zhengqi Li, Richard Tucker, Forrester Cole et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52734.2025.00981) |
| 2025 | **SAM 2: Segment Anything in Images and Videos** — Nikhila Ravi, Valentin Gabeur, Yuan-Ting Hu et al. | ICLR |  |
| 2024 | **CoTracker: It is Better to Track Together** — Nikita Karaev, Ignacio Rocco, Benjamin Graham et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-73033-7_2) |
| 2024 | **Putting the Object Back into Video Object Segmentation** — Ho Kei Cheng, Seoung Wug Oh, Brian Price et al. | CVPR |  |
| 2024 | **SpatialTracker: Tracking Any 2D Pixels in 3D Space** — Yuxi Xiao, Qianqian Wang, Shangzhan Zhang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.01929) |
| 2023 | **Observation-Centric SORT: Rethinking SORT for Robust Multi-Object Tracking** — Jinkun Cao, Jiangmiao Pang, Xinshuo Weng et al. | CVPR |  |
| 2023 | **TAPIR: Tracking Any Point with Per-Frame Initialization and Temporal Refinement** — Carl Doersch, Yi Yang, Mel Vecerik et al. | ICCV |  |
| 2022 | **ByteTrack: Multi-Object Tracking by Associating Every Detection Box** — Yifu Zhang, Peize Sun, Yi Jiang et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-20047-2_1) |
| 2022 | **MOTR: End-to-End Multiple-Object Tracking with TRansformer** — Fangao Zeng, Bin Dong, Yuang Zhang et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-19812-0_38) |
| 2022 | **Particle Video Revisited: Tracking Through Occlusions Using Point Trajectories** — Adam W. Harley, Zhaoyuan Fang, Katerina Fragkiadaki | ECCV | [DOI](https://doi.org/10.1007/978-3-031-20047-2_4) |
| 2022 | **TAP-Vid: A Benchmark for Tracking Any Point in a Video** — Carl Doersch, Ankush Gupta, Larisa Markeeva et al. | NeurIPS D&B | [DOI](https://doi.org/10.52202/068431-0989) |
| 2022 | **TrackFormer: Multi-Object Tracking with Transformers** — Tim Meinhardt, Alexander Kirillov, Laura Leal-Taixe et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52688.2022.00864) |
| 2022 | **XMem: Long-Term Video Object Segmentation with an Atkinson-Shiffrin Memory Model** — Ho Kei Cheng, Alexander G. Schwing | ECCV | [DOI](https://doi.org/10.1007/978-3-031-19815-1_37) |
| 2021 | **HOTA: A Higher Order Metric for Evaluating Multi-object Tracking** — Jonathon Luiten, Aljosa Osep, Patrick Dendorfer et al. | Int. J. Comput. Vis. | [DOI](https://doi.org/10.1007/s11263-020-01375-2) |
| 2020 | **RAFT: Recurrent All-Pairs Field Transforms for Optical Flow** — Zachary Teed, Jia Deng | ECCV | [DOI](https://doi.org/10.1007/978-3-030-58536-5_24) |
| 2019 | **Sequence Level Semantics Aggregation for Video Object Detection** — Haiping Wu, Yuntao Chen, Naiyan Wang et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV.2019.00931) |
| 2018 | **YouTube-VOS: Sequence-to-Sequence Video Object Segmentation** — Ning Xu, Linjie Yang, Yuchen Fan et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-030-01228-1_36) |
| 2017 | **Flow-Guided Feature Aggregation for Video Object Detection** — Xizhou Zhu, Yujie Wang, Jifeng Dai et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV.2017.52) |
| 2017 | **Simple Online and Realtime Tracking with a Deep Association Metric** — Nicolai Wojke, Alex Bewley, Dietrich Paulus | ICIP | [DOI](https://doi.org/10.1109/ICIP.2017.8296962) |
| 2017 | **The 2017 DAVIS Challenge on Video Object Segmentation** — Jordi Pont-Tuset, Federico Perazzi, Sergi Caelles et al. | arXiv | [arXiv](https://arxiv.org/abs/1704.00675) |
| 2016 | **MOT16: A Benchmark for Multi-Object Tracking** — Anton Milan, Laura Leal-Taixe, Ian Reid et al. | arXiv | [arXiv](https://arxiv.org/abs/1603.00831) |
| 2016 | **Simple Online and Realtime Tracking** — Alex Bewley, Zongyuan Ge, Lionel Ott et al. | ICIP | [DOI](https://doi.org/10.1109/ICIP.2016.7533003) |
| 2015 | **ImageNet Large Scale Visual Recognition Challenge** — Olga Russakovsky, Jia Deng, Hao Su et al. | Int. J. Comput. Vis. | [DOI](https://doi.org/10.1007/s11263-015-0816-y) |

## L3 — Spatial and 4D Understanding

| Year | Title | Venue | Link |
|---|---|---|---|
| 2025 | **Continuous 3D Perception Model with Persistent State** — Qianqian Wang, Yifei Zhang, Aleksander Holynski et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52734.2025.00983) |
| 2025 | **Depth Pro: Sharp Monocular Metric Depth in Less Than a Second** — Alexey Bochkovskiy, Amael Delaunoy, Hugo Germain et al. | ICLR |  |
| 2025 | **MonST3R: A Simple Approach for Estimating Geometry in the Presence of Motion** — Junyi Zhang, Charles Herrmann, Junhwa Hur et al. | ICLR |  |
| 2025 | **VGGT: Visual Geometry Grounded Transformer** — Jianyuan Wang, Minghao Chen, Nikita Karaev et al. | CVPR |  |
| 2024 | **4D Gaussian Splatting for Real-Time Dynamic Scene Rendering** — Guanjun Wu, Taoran Yi, Jiemin Fang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.01920) |
| 2024 | **Depth Anything V2** — Lihe Yang, Bingyi Kang, Zilong Huang et al. | NeurIPS | [DOI](https://doi.org/10.52202/079017-0688) |
| 2024 | **Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data** — Lihe Yang, Bingyi Kang, Zilong Huang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.00987) |
| 2024 | **DUSt3R: Geometric 3D Vision Made Easy** — Shuzhe Wang, Vincent Leroy, Yohann Cabon et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.01956) |
| 2024 | **Dynamic 3D Gaussians: Tracking by Persistent Dynamic View Synthesis** — Jonathon Luiten, Georgios Kopanas, Bastian Leibe et al. | 3DV |  |
| 2024 | **Grounding Image Matching in 3D with MASt3R** — Vincent Leroy, Yohann Cabon, Jerome Revaud | ECCV | [DOI](https://doi.org/10.1007/978-3-031-73220-1_5) |
| 2024 | **Repurposing Diffusion-Based Image Generators for Monocular Depth Estimation** — Bingxin Ke, Anton Obukhov, Shengyu Huang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.00907) |
| 2023 | **3D Gaussian Splatting for Real-Time Radiance Field Rendering** — Bernhard Kerbl, Georgios Kopanas, Thomas Leimkuhler et al. | ACM Trans. Graph. | [DOI](https://doi.org/10.1145/3592433) |
| 2023 | **Metric3D: Towards Zero-shot Metric 3D Prediction from A Single Image** — Wei Yin, Chi Zhang, Hao Chen et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV51070.2023.00830) |
| 2023 | **SurroundOcc: Multi-Camera 3D Occupancy Prediction for Autonomous Driving** — Yi Wei, Linqing Zhao, Wenzhao Zheng et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV51070.2023.01986) |
| 2023 | **Tri-Perspective View for Vision-Based 3D Semantic Occupancy Prediction** — Yuanhui Huang, Wenzhao Zheng, Yunpeng Zhang et al. | CVPR |  |
| 2022 | **Towards Robust Monocular Depth Estimation: Mixing Datasets for Zero-Shot Cross-Dataset Transfer** — Rene Ranftl, Katrin Lasinger, David Hafner et al. | IEEE Trans. Pattern Anal. Mach. Intell. | [DOI](https://doi.org/10.1109/TPAMI.2020.3019967) |
| 2021 | **D-NeRF: Neural Radiance Fields for Dynamic Scenes** — Albert Pumarola, Enric Corona, Gerard Pons-Moll et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR46437.2021.01018) |
| 2021 | **DROID-SLAM: Deep Visual SLAM for Monocular, Stereo, and RGB-D Cameras** — Zachary Teed, Jia Deng | NeurIPS |  |
| 2021 | **ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual–Inertial, and Multimap SLAM** — Carlos Campos, Richard Elvira, Juan J. Gomez Rodriguez et al. | IEEE Trans. Robot. | [DOI](https://doi.org/10.1109/TRO.2021.3075644) |
| 2021 | **Vision Transformers for Dense Prediction** — Rene Ranftl, Alexey Bochkovskiy, Vladlen Koltun | ICCV | [DOI](https://doi.org/10.1109/ICCV48922.2021.01196) |
| 2020 | **NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis** — Ben Mildenhall, Pratul P. Srinivasan, Matthew Tancik et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-030-58452-8_24) |
| 2016 | **Structure-from-Motion Revisited** — Johannes L. Schonberger, Jan-Michael Frahm | CVPR | [DOI](https://doi.org/10.1109/CVPR.2016.445) |
| 2014 | **Depth Map Prediction from a Single Image using a Multi-Scale Deep Network** — David Eigen, Christian Puhrsch, Rob Fergus | NeurIPS |  |

## L4 — Spatiotemporal Reasoning

| Year | Title | Venue | Link |
|---|---|---|---|
| 2026 | **From Where Things Are to What They Are For: Benchmarking Spatial-Functional Intelligence in Multimodal LLMs** — Le Zhang, Jihan Yang, Soundarya Krishnan et al. | CVPR |  |
| 2026 | **MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence** — Sihan Yang, Runsen Xu, Yiman Xie et al. | ICLR |  |
| 2026 | **OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs** — Yifei Li, Pengyiang Liu, Yuhang Zang et al. | arXiv | [arXiv](https://arxiv.org/abs/2606.03890) |
| 2026 | **SpaCE-10: A Comprehensive Benchmark for Multimodal Large Language Models in Compositional Spatial Intelligence** — Ziyang Gong, Wenhao Li, Xianzheng Ma et al. | ICLR |  |
| 2026 | **SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence** — Haoning Wu, Xiao Huang, Yaohui Chen et al. | CVPR |  |
| 2026 | **SpatialWorld: Benchmarking Interactive Spatial Reasoning of Multimodal Agents in Real-World Tasks** — Hongcheng Gao, Hailong Qu, Jingyi Tang et al. | arXiv | [arXiv](https://arxiv.org/abs/2606.09669) |
| 2025 | **LLaVA-OneVision: Easy Visual Task Transfer** — Bo Li, Yuanhan Zhang, Dong Guo et al. | Trans. Mach. Learn. Res. |  |
| 2025 | **LLaVA-Video: Video Instruction Tuning With Synthetic Data** — Yuanhan Zhang, Jinming Wu, Wei Li et al. | Trans. Mach. Learn. Res. |  |
| 2025 | **Long Context Transfer from Language to Vision** — Peiyuan Zhang, Kaichen Zhang, Bo Li et al. | Trans. Mach. Learn. Res. |  |
| 2025 | **Qwen2.5-VL Technical Report** — Shuai Bai, Keqin Chen, Xuejing Liu et al. | arXiv | [arXiv](https://arxiv.org/abs/2502.13923) |
| 2025 | **Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces** — Jihan Yang, Shusheng Yang, Anjali W. Gupta et al. | CVPR |  |
| 2025 | **Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis** — Chaoyou Fu, Yuhan Dai, Yongdong Luo et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52734.2025.02245) |
| 2024 | **An Embodied Generalist Agent in 3D World** — Jiangyong Huang, Silong Yong, Xiaojian Ma et al. | ICML |  |
| 2024 | **DriveLM: Driving with Graph Visual Question Answering** — Chonghao Sima, Katrin Renz, Kashyap Chitta et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-72943-0_15) |
| 2024 | **Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context** — Google Gemini Team | arXiv | [arXiv](https://arxiv.org/abs/2403.05530) |
| 2024 | **LongVideoBench: A Benchmark for Long-context Interleaved Video-Language Understanding** — Haoning Wu, Dongxu Li, Bei Chen et al. | NeurIPS D&B |  |
| 2024 | **MVBench: A Comprehensive Multi-modal Video Understanding Benchmark** — Kunchang Li, Yali Wang, Yinan He et al. | CVPR |  |
| 2024 | **NuScenes-QA: A Multi-modal Visual Question Answering Benchmark for Autonomous Driving Scenario** — Tianwen Qian, Jingjing Chen, Linhai Zhuo et al. | AAAI | [DOI](https://doi.org/10.1609/aaai.v38i5.28253) |
| 2024 | **Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution** — Peng Wang, Shuai Bai, Sinan Tan et al. | arXiv | [arXiv](https://arxiv.org/abs/2409.12191) |
| 2024 | **SpatialRGPT: Grounded Spatial Reasoning in Vision-Language Models** — An-Chieh Cheng, Hongxu Yin, Yang Fu et al. | NeurIPS | [DOI](https://doi.org/10.52202/079017-4293) |
| 2024 | **SpatialVLM: Endowing Vision-Language Models with Spatial Reasoning Capabilities** — Boyuan Chen, Zhuo Xu, Sean Kirmani et al. | CVPR |  |
| 2024 | **TimeChat: A Time-sensitive Multimodal Large Language Model for Long Video Understanding** — Shuhuai Ren, Linli Yao, Shicheng Li et al. | CVPR |  |
| 2024 | **Video-ChatGPT: Towards Detailed Video Understanding via Large Vision and Language Models** — Muhammad Maaz, Hanoona Rasheed, Salman Khan et al. | ACL | [DOI](https://doi.org/10.18653/v1/2024.acl-long.679) |
| 2024 | **Video-LLaVA: Learning United Visual Representation by Alignment Before Projection** — Bin Lin, Yang Ye, Bin Zhu et al. | EMNLP | [DOI](https://doi.org/10.18653/v1/2024.emnlp-main.342) |
| 2024 | **VTimeLLM: Empower LLM to Grasp Video Moments** — Bin Huang, Xin Wang, Hong Chen et al. | CVPR |  |
| 2023 | **3D-LLM: Injecting the 3D World into Large Language Models** — Yining Hong, Haoyu Zhen, Peihao Chen et al. | NeurIPS |  |
| 2023 | **EgoSchema: A Diagnostic Benchmark for Very Long-form Video Language Understanding** — Karttikeya Mangalam, Raiymbek Akshulakov, Jitendra Malik | NeurIPS D&B |  |
| 2023 | **Perception Test: A Diagnostic Benchmark for Multimodal Video Models** — Viorica Patraucean, Lucas Smaira, Ankush Gupta et al. | NeurIPS D&B |  |
| 2023 | **Video-LLaMA: An Instruction-tuned Audio-Visual Language Model for Video Understanding** — Hang Zhang, Xin Li, Lidong Bing | EMNLP Demo | [DOI](https://doi.org/10.18653/v1/2023.emnlp-demo.49) |
| 2023 | **VideoChat: Chat-Centric Video Understanding** — KunChang Li, Yinan He, Yi Wang et al. | arXiv | [arXiv](https://arxiv.org/abs/2305.06355) |
| 2022 | **Ego4D: Around the World in 3,000 Hours of Egocentric Video** — Kristen Grauman, Andrew Westbury, Eugene Byrne et al. | CVPR |  |
| 2022 | **ScanQA: 3D Question Answering for Spatial Scene Understanding** — Daichi Azuma, Taiki Miyanishi, Shuhei Kurita et al. | CVPR |  |
| 2021 | **Detecting Moments and Highlights in Videos via Natural Language Queries** — Jie Lei, Tamara L. Berg, Mohit Bansal | NeurIPS |  |
| 2021 | **Physion: Evaluating Physical Prediction from Vision in Humans and Machines** — Daniel M. Bear, Elias Wang, Damian Mrowca et al. | NeurIPS D&B |  |
| 2020 | **CATER: A diagnostic dataset for Compositional Actions & TEmporal Reasoning** — Rohit Girdhar, Deva Ramanan | ICLR |  |
| 2020 | **CLEVRER: Collision Events for Video Representation and Reasoning** — Kexin Yi, Chuang Gan, Yunzhu Li et al. | ICLR |  |
| 2017 | **Dense-Captioning Events in Videos** — Ranjay Krishna, Kenji Hata, Frederic Ren et al. | ICCV |  |
| 2017 | **TALL: Temporal Activity Localization via Language Query** — Jiyang Gao, Chen Sun, Zhenheng Yang et al. | ICCV |  |

## L5 — Predictive World Modeling

| Year | Title | Venue | Link |
|---|---|---|---|
| 2025 | **Cosmos World Foundation Model Platform for Physical AI** — NVIDIA | arXiv | [arXiv](https://arxiv.org/abs/2501.03575) |
| 2025 | **Mastering Diverse Control Tasks through World Models** — Danijar Hafner, Jurgis Pasukonis, Jimmy Ba et al. | Nature | [DOI](https://doi.org/10.1038/s41586-025-08744-2) |
| 2025 | **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning** — Mido Assran, Adrien Bardes, David Fan et al. | arXiv | [arXiv](https://arxiv.org/abs/2506.09985) |
| 2024 | **DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving** — Xiaofeng Wang, Zheng Zhu, Guan Huang et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-73195-2_4) |
| 2024 | **Genie: Generative Interactive Environments** — Jake Bruce, Michael D. Dennis, Ashley Edwards et al. | ICML |  |
| 2024 | **Learning Interactive Real-World Simulators** — Sherry Yang, Yilun Du, Kamyar Ghasemipour et al. | ICLR |  |
| 2024 | **OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving** — Wenzhao Zheng, Weiliang Chen, Yuanhui Huang et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-72624-8_4) |
| 2024 | **TD-MPC2: Scalable, Robust World Models for Continuous Control** — Nicklas Hansen, Hao Su, Xiaolong Wang | ICLR |  |
| 2024 | **Video Generation Models as World Simulators** — Tim Brooks, Bill Peebles, Connor Holmes et al. | OpenAI Technical Report | [Link](https://openai.com/research/video-generation-models-as-world-simulators) |
| 2024 | **Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability** — Shenyuan Gao, Jiazhi Yang, Li Chen et al. | NeurIPS |  |
| 2023 | **GAIA-1: A Generative World Model for Autonomous Driving** — Anthony Hu, Lloyd Russell, Hudson Yeo et al. | arXiv | [arXiv](https://arxiv.org/abs/2309.17080) |
| 2023 | **Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets** — Andreas Blattmann, Tim Dockhorn, Sumith Kulal et al. | arXiv | [arXiv](https://arxiv.org/abs/2311.15127) |
| 2023 | **Wayformer: Motion Forecasting via Simple & Efficient Attention Networks** — Nigamaa Nayakanti, Rami Al-Rfou, Aurick Zhou et al. | ICRA |  |
| 2022 | **Motion Transformer with Global Intention Localization and Local Movement Refinement** — Shaoshuai Shi, Li Jiang, Dengxin Dai et al. | NeurIPS |  |
| 2022 | **Scene Transformer: A Unified Architecture for Predicting Future Trajectories of Multiple Agents** — Jiquan Ngiam, Vijay Vasudevan, Benjamin Caine et al. | ICLR |  |
| 2021 | **Argoverse 2: Next Generation Datasets for Self-Driving Perception and Forecasting** — Benjamin Wilson, William Qi, Tanmay Agarwal et al. | NeurIPS D&B |  |
| 2021 | **Large Scale Interactive Motion Forecasting for Autonomous Driving: The Waymo Open Motion Dataset** — Scott Ettinger, Shuyang Cheng, Benjamin Caine et al. | ICCV |  |
| 2020 | **Denoising Diffusion Probabilistic Models** — Jonathan Ho, Ajay N. Jain, Pieter Abbeel | NeurIPS |  |
| 2020 | **Dream to Control: Learning Behaviors by Latent Imagination** — Danijar Hafner, Timothy Lillicrap, Jimmy Ba et al. | ICLR |  |
| 2018 | **Recurrent World Models Facilitate Policy Evolution** — David Ha, Jurgen Schmidhuber | NeurIPS |  |

## L6 — Embodied Action (Robotics and Driving)

| Year | Title | Venue | Link |
|---|---|---|---|
| 2025 | **EMMA: End-to-End Multimodal Model for Autonomous Driving** — Jyh-Jing Hwang, Runsheng Xu, Hubert Lin et al. | Trans. Mach. Learn. Res. |  |
| 2025 | **FAST: Efficient Action Tokenization for Vision-Language-Action Models** — Karl Pertsch, Kyle Stachowicz, Brian Ichter et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2025.XXI.012) |
| 2025 | **Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success** — Moo Jin Kim, Chelsea Finn, Percy Liang | RSS | [DOI](https://doi.org/10.15607/RSS.2025.XXI.017) |
| 2025 | **Gemini Robotics: Bringing AI into the Physical World** — Gemini Robotics Team | arXiv | [arXiv](https://arxiv.org/abs/2503.20020) |
| 2025 | **GR00T N1: An Open Foundation Model for Generalist Humanoid Robots** — NVIDIA | arXiv | [arXiv](https://arxiv.org/abs/2503.14734) |
| 2025 | **Latent Action Pretraining from Videos** — Seonghyeon Ye, Joel Jang, Byeongguk Jeon et al. | ICLR |  |
| 2025 | **RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation** — Songming Liu, Lingxuan Wu, Bangguo Li et al. | ICLR |  |
| 2025 | **SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Models** — Delin Qu, Haoming Song, Qizhi Chen et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2025.XXI.011) |
| 2025 | **π0.5: A Vision-Language-Action Model with Open-World Generalization** — Physical Intelligence | CoRL |  |
| 2025 | **π0: A Vision-Language-Action Flow Model for General Robot Control** — Kevin Black, Noah Brown, Danny Driess et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2025.XXI.010) |
| 2024 | **3D-VLA: A 3D Vision-Language-Action Generative World Model** — Haoyu Zhen, Xiaowen Qiu, Peihao Chen et al. | ICML |  |
| 2024 | **Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving** — Xiaosong Jia, Zhenjie Yang, Qifeng Li et al. | NeurIPS D&B |  |
| 2024 | **CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation** — Qixiu Li, Yaobo Liang, Zeyu Wang et al. | arXiv | [arXiv](https://arxiv.org/abs/2411.19650) |
| 2024 | **DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models** — Xiaoyu Tian, Junru Gu, Bailin Li et al. | CoRL |  |
| 2024 | **DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset** — Alexander Khazatsky, Karl Pertsch, Suraj Nair et al. | RSS |  |
| 2024 | **Evaluating Real-World Robot Manipulation Policies in Simulation** — Xuanlin Li, Kyle Hsu, Jiayuan Gu et al. | CoRL |  |
| 2024 | **GR-2: A Generative Video-Language-Action Model with Web-Scale Knowledge for Robot Manipulation** — Chi-Lam Cheang, Guangzeng Chen, Ya Jing et al. | arXiv | [arXiv](https://arxiv.org/abs/2410.06158) |
| 2024 | **LMDrive: Closed-Loop End-to-End Driving with Large Language Models** — Hao Shao, Yuxuan Hu, Letian Wang et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.01432) |
| 2024 | **NaVid: Video-based VLM Plans the Next Step for Vision-and-Language Navigation** — Jiazhao Zhang, Kunyu Wang, Rongtao Xu et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2024.XX.079) |
| 2024 | **NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking** — Daniel Dauner, Marcel Hallgarten, Tianyu Li et al. | NeurIPS D&B |  |
| 2024 | **Octo: An Open-Source Generalist Robot Policy** — Octo Model Team | RSS | [DOI](https://doi.org/10.15607/RSS.2024.XX.090) |
| 2024 | **Open X-Embodiment: Robotic Learning Datasets and RT-X Models** — Open X-Embodiment Collaboration | ICRA |  |
| 2024 | **OpenVLA: An Open-Source Vision-Language-Action Model** — Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti et al. | CoRL |  |
| 2024 | **Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation** — Hongtao Wu, Ya Jing, Chilam Cheang et al. | ICLR |  |
| 2023 | **BridgeData V2: A Dataset for Robot Learning at Scale** — Homer Rich Walke, Kevin Black, Tony Z. Zhao et al. | CoRL |  |
| 2023 | **Code as Policies: Language Model Programs for Embodied Control** — Jacky Liang, Wenlong Huang, Fei Xia et al. | ICRA |  |
| 2023 | **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion** — Cheng Chi, Siyuan Feng, Yilun Du et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2023.XIX.026) |
| 2023 | **Flow Matching for Generative Modeling** — Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu et al. | ICLR |  |
| 2023 | **Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow** — Xingchao Liu, Chengyue Gong, Qiang Liu | ICLR |  |
| 2023 | **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware** — Tony Z. Zhao, Vikash Kumar, Sergey Levine et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2023.XIX.016) |
| 2023 | **LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning** — Bo Liu, Yifeng Zhu, Chongkai Gao et al. | NeurIPS D&B |  |
| 2023 | **PaLM-E: An Embodied Multimodal Language Model** — Danny Driess, Fei Xia, Mehdi S. M. Sajjadi et al. | ICML |  |
| 2023 | **Planning-Oriented Autonomous Driving** — Yihan Hu, Jiazhi Yang, Li Chen et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52729.2023.01712) |
| 2023 | **Rethinking the Open-Loop Evaluation of End-to-End Autonomous Driving in nuScenes** — Jiang-Tian Zhai, Ze Feng, Jinhao Du et al. | arXiv | [arXiv](https://arxiv.org/abs/2305.10430) |
| 2023 | **RT-1: Robotics Transformer for Real-World Control at Scale** — Anthony Brohan, Noah Brown, Justice Carbajal et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2023.XIX.025) |
| 2023 | **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control** — Brianna Zitkovich, Tianhe Yu, Sichun Xu et al. | CoRL |  |
| 2023 | **TransFuser: Imitation With Transformer-Based Sensor Fusion for Autonomous Driving** — Kashyap Chitta, Aditya Prakash, Bernhard Jaeger et al. | IEEE Trans. Pattern Anal. Mach. Intell. | [DOI](https://doi.org/10.1109/TPAMI.2022.3200245) |
| 2023 | **VAD: Vectorized Scene Representation for Efficient Autonomous Driving** — Bo Jiang, Shaoyu Chen, Qing Xu et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV51070.2023.00766) |
| 2023 | **VIMA: Robot Manipulation with Multimodal Prompts** — Yunfan Jiang, Agrim Gupta, Zichen Zhang et al. | ICML |  |
| 2023 | **VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models** — Wenlong Huang, Chen Wang, Ruohan Zhang et al. | CoRL |  |
| 2022 | **A Generalist Agent** — Scott Reed, Konrad Zolna, Emilio Parisotto et al. | Trans. Mach. Learn. Res. |  |
| 2022 | **CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks** — Oier Mees, Lukas Hermann, Erick Rosete-Beas et al. | IEEE Robot. Autom. Lett. | [DOI](https://doi.org/10.1109/LRA.2022.3180108) |
| 2022 | **Do As I Can, Not As I Say: Grounding Language in Robotic Affordances** — Brian Ichter, Anthony Brohan, Yevgen Chebotar et al. | CoRL |  |
| 2022 | **Perceiver-Actor: A Multi-Task Transformer for Robotic Manipulation** — Mohit Shridhar, Lucas Manuelli, Dieter Fox | CoRL |  |
| 2021 | **CLIPort: What and Where Pathways for Robotic Manipulation** — Mohit Shridhar, Lucas Manuelli, Dieter Fox | CoRL |  |
| 2019 | **Habitat: A Platform for Embodied AI Research** — Manolis Savva, Abhishek Kadian, Oleksandr Maksymets et al. | ICCV |  |
| 2018 | **Vision-and-Language Navigation: Interpreting Visually-Grounded Navigation Instructions in Real Environments** — Peter Anderson, Qi Wu, Damien Teney et al. | CVPR |  |
| 2017 | **CARLA: An Open Urban Driving Simulator** — Alexey Dosovitskiy, German Ros, Felipe Codevilla et al. | CoRL |  |
| 2017 | **Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World** — Josh Tobin, Rachel Fong, Alex Ray et al. | IROS |  |

## Cross-Level Transfer and Streaming

| Year | Title | Venue | Link |
|---|---|---|---|
| 2027 | **Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving** — Binay Kumar Singh, Niels Da Vitoria Lobo | IEEE/CVF WACV Workshops | [arXiv](https://arxiv.org/abs/2611.24840) |
| 2026 | **Streaming Visual Geometry Transformer** — Dong Zhuo, Wenzhao Zheng, Jiahe Guo et al. | ICLR | [arXiv](https://arxiv.org/abs/2507.11539) |
| 2025 | **3D Reconstruction with Spatial Memory** — Hengyi Wang, Lourdes Agapito | 3DV | [DOI](https://doi.org/10.1109/3DV66043.2025.00013) |
| 2025 | **Flash-VStream: Efficient Real-Time Understanding for Long Video Streams** — Haoji Zhang, Yiqin Wang, Yansong Tang et al. | ICCV | [DOI](https://doi.org/10.1109/ICCV51701.2025.01957) |
| 2025 | **Point3R: Streaming 3D Reconstruction with Explicit Spatial Pointer Memory** — Yuqi Wu, Wenzhao Zheng, Jie Zhou et al. | NeurIPS |  |
| 2025 | **StreamMem: Query-Agnostic KV Cache Memory for Streaming Video Understanding** — Yanlai Yang, Zhuokai Zhao, Satya Narayan Shukla et al. | arXiv | [arXiv](https://arxiv.org/abs/2508.15717) |
| 2024 | **3D Diffusion Policy: Generalizable Visuomotor Policy Learning via Simple 3D Representations** — Yanjie Ze, Gu Zhang, Kangning Zhang et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2024.XX.067) |
| 2024 | **Any-point Trajectory Modeling for Policy Learning** — Chuan Wen, Xingyu Lin, John Ian Reyes So et al. | RSS | [DOI](https://doi.org/10.15607/RSS.2024.XX.092) |
| 2024 | **Is Ego Status All You Need for Open-Loop End-to-End Autonomous Driving?** — Zhiqi Li, Zhiding Yu, Shiyi Lan et al. | CVPR |  |
| 2024 | **Robotic Control via Embodied Chain-of-Thought Reasoning** — Michal Zawalski, William Chen, Karl Pertsch et al. | CoRL |  |
| 2024 | **StreamingBench: Assessing the Gap for MLLMs to Achieve Streaming Video Understanding** — Junming Lin, Zheng Fang, Chi Chen et al. | arXiv | [arXiv](https://arxiv.org/abs/2411.03628) |
| 2024 | **VideoLLM-online: Online Video Large Language Model for Streaming Video** — Joya Chen, Zhaoyang Lv, Shiwei Wu et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR52733.2024.01742) |
| 2023 | **MOTRv2: Bootstrapping End-to-End Multi-Object Tracking by Pretrained Object Detectors** — Yuang Zhang, Tiancai Wang, Xiangyu Zhang | CVPR | [DOI](https://doi.org/10.1109/CVPR52729.2023.02112) |
| 2017 | **What Uncertainties Do We Need in Bayesian Deep Learning for Computer Vision?** — Alex Kendall, Yarin Gal | NeurIPS |  |

## Applications: Medical, Remote Sensing, AR/VR, Surveillance, Digital Twins

| Year | Title | Venue | Link |
|---|---|---|---|
| 2025 | **MedSAM2: Segment Anything in 3D Medical Images and Videos** — Jun Ma, Zongxin Yang, Sumin Kim et al. | arXiv | [arXiv](https://arxiv.org/abs/2504.03600) |
| 2025 | **SRT-H: A Hierarchical Framework for Autonomous Surgery via Language-Conditioned Imitation Learning** — Ji Woong Kim, Juo-Tung Chen, Pascal Hansen et al. | Sci. Robot. | [DOI](https://doi.org/10.1126/scirobotics.adt5254) |
| 2024 | **CityGaussian: Real-time High-quality Large-Scale Scene Rendering with Gaussians** — Yang Liu, Chuanchen Luo, Lue Fan et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-031-72640-8_15) |
| 2024 | **Deform3DGS: Flexible Deformation for Fast Surgical Scene Reconstruction with Gaussian Splatting** — Shuojue Yang, Qian Li, Daiyun Shen et al. | MICCAI | [DOI](https://doi.org/10.1007/978-3-031-72089-5_13) |
| 2024 | **Ego-Exo4D: Understanding Skilled Human Activity from First- and Third-Person Perspectives** — Kristen Grauman, Andrew Westbury, Lorenzo Torresani et al. | CVPR |  |
| 2024 | **Gaussian Splatting SLAM** — Hidenobu Matsuki, Riku Murai, Paul H. J. Kelly et al. | CVPR |  |
| 2024 | **GeoChat: Grounded Large Vision-Language Model for Remote Sensing** — Kartik Kuckreja, Muhammad Sohail Danish, Muzammal Naseer et al. | CVPR |  |
| 2024 | **Segment Anything in Medical Images** — Jun Ma, Yuting He, Feifei Li et al. | Nat. Commun. | [DOI](https://doi.org/10.1038/s41467-024-44824-z) |
| 2024 | **SkySense: A Multi-Modal Remote Sensing Foundation Model Towards Universal Interpretation for Earth Observation Imagery** — Xin Guo, Jiangwei Lao, Bo Dang et al. | CVPR |  |
| 2024 | **SplaTAM: Splat Track & Map 3D Gaussians for Dense RGB-D SLAM** — Nikhil Keetha, Jay Karhade, Krishna Murthy Jatavallabhula et al. | CVPR |  |
| 2024 | **VadCLIP: Adapting Vision-Language Models for Weakly Supervised Video Anomaly Detection** — Peng Wu, Xuerong Zhou, Guansong Pang et al. | AAAI | [DOI](https://doi.org/10.1609/aaai.v38i6.28423) |
| 2023 | **Aria Digital Twin: A New Benchmark Dataset for Egocentric 3D Machine Perception** — Xiaqing Pan, Nicholas Charron, Yongqian Yang et al. | ICCV |  |
| 2022 | **Block-NeRF: Scalable Large Scene Neural View Synthesis** — Matthew Tancik, Vincent Casser, Xinchen Yan et al. | CVPR |  |
| 2022 | **Neural Rendering for Stereo 3D Reconstruction of Deformable Tissues in Robotic Surgery** — Yuehao Wang, Yonghao Long, Siu Hin Fan et al. | MICCAI | [DOI](https://doi.org/10.1007/978-3-031-16449-1_41) |
| 2022 | **NICE-SLAM: Neural Implicit Scalable Encoding for SLAM** — Zihan Zhu, Songyou Peng, Viktor Larsson et al. | CVPR |  |
| 2022 | **SatMAE: Pre-training Transformers for Temporal and Multi-Spectral Satellite Imagery** — Yezhen Cong, Samar Khanna, Chenlin Meng et al. | NeurIPS |  |
| 2022 | **Surgical-VQA: Visual Question Answering in Surgical Scenes using Transformer** — Lalithkumar Seenivasan, Mobarakol Islam, Adithya K. Krishna et al. | MICCAI | [arXiv](https://arxiv.org/abs/2206.11053) |
| 2020 | **A Spatial-Temporal Attention-Based Method and a New Dataset for Remote Sensing Image Change Detection** — Hao Chen, Zhenwei Shi | Remote Sens. | [DOI](https://doi.org/10.3390/rs12101662) |
| 2020 | **MOT20: A Benchmark for Multi Object Tracking in Crowded Scenes** — Patrick Dendorfer, Hamid Rezatofighi, Anton Milan et al. | arXiv | [arXiv](https://arxiv.org/abs/2003.09003) |
| 2020 | **Not only Look, but also Listen: Learning Multimodal Violence Detection under Weak Supervision** — Peng Wu, Jing Liu, Yujia Shi et al. | ECCV | [DOI](https://doi.org/10.1007/978-3-030-58577-8_20) |
| 2018 | **Real-World Anomaly Detection in Surveillance Videos** — Waqas Sultani, Chen Chen, Mubarak Shah | CVPR | [DOI](https://doi.org/10.1109/CVPR.2018.00678) |

## Datasets and Benchmarks

| Year | Title | Venue | Link |
|---|---|---|---|
| 2023 | **Benchmarking Robustness of 3D Object Detection to Common Corruptions** — Yinpeng Dong, Caixin Kang, Jinlai Zhang et al. | CVPR |  |
| 2022 | **Occluded Video Instance Segmentation: A Benchmark** — Jiyang Qi, Yan Gao, Yao Hu et al. | Int. J. Comput. Vis. | [DOI](https://doi.org/10.1007/s11263-022-01629-1) |
| 2021 | **NExT-QA: Next Phase of Question-Answering to Explaining Temporal Actions** — Junbin Xiao, Xindi Shang, Angela Yao et al. | CVPR |  |
| 2019 | **Benchmarking Neural Network Robustness to Common Corruptions and Perturbations** — Dan Hendrycks, Thomas Dietterich | ICLR |  |
| 2018 | **On Evaluation of Embodied Navigation Agents** — Peter Anderson, Angel Chang, Devendra Singh Chaplot et al. | arXiv | [arXiv](https://arxiv.org/abs/1807.06757) |
| 2018 | **Towards Accurate Generative Models of Video: A New Metric & Challenges** — Thomas Unterthiner, Sjoerd van Steenkiste, Karol Kurach et al. | arXiv | [arXiv](https://arxiv.org/abs/1812.01717) |
| 2017 | **GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium** — Martin Heusel, Hubert Ramsauer, Thomas Unterthiner et al. | NeurIPS |  |
| 2017 | **On Calibration of Modern Neural Networks** — Chuan Guo, Geoff Pleiss, Yu Sun et al. | ICML |  |
| 2017 | **ScanNet: Richly-Annotated 3D Reconstructions of Indoor Scenes** — Angela Dai, Angel X. Chang, Manolis Savva et al. | CVPR | [DOI](https://doi.org/10.1109/CVPR.2017.261) |
| 2016 | **Performance Measures and a Data Set for Multi-Target, Multi-Camera Tracking** — Ergys Ristani, Francesco Solera, Roger S. Zou et al. | ECCV Workshops | [DOI](https://doi.org/10.1007/978-3-319-48881-3_2) |
| 2012 | **A Benchmark for the Evaluation of RGB-D SLAM Systems** — Jurgen Sturm, Nikolas Engelhard, Felix Endres et al. | IROS | [DOI](https://doi.org/10.1109/IROS.2012.6385773) |
| 2012 | **Are We Ready for Autonomous Driving? The KITTI Vision Benchmark Suite** — Andreas Geiger, Philip Lenz, Raquel Urtasun | CVPR | [DOI](https://doi.org/10.1109/CVPR.2012.6248074) |
| 2008 | **Evaluating Multiple Object Tracking Performance: The CLEAR MOT Metrics** — Keni Bernardin, Rainer Stiefelhagen | EURASIP J. Image Video Process. | [DOI](https://doi.org/10.1155/2008/246309) |
| 2004 | **Image Quality Assessment: From Error Visibility to Structural Similarity** — Zhou Wang, Alan C. Bovik, Hamid R. Sheikh et al. | IEEE Trans. Image Process. | [DOI](https://doi.org/10.1109/TIP.2003.819861) |

## Benchmark Results (from the review)

Values are copied from the original papers as reported in the review; models differ in backbone, data, and protocol, so comparisons are indicative. † = preprint at the time of writing.

### L1 — Detection (COCO / LVIS)

| Model | Setting | COCO AP | LVIS AP | Speed (hardware) |
|---|---|---|---|---|
| **Closed-set, trained on COCO** | | | | |
| DETR | ResNet-50, 500 epochs | 42.0 | – | 28 FPS |
| Deformable DETR | ResNet-50, 50 epochs, two-stage | 46.2 | – | 19 FPS (V100) |
| DINO | ResNet-50, 4-scale, 12 epochs | 49.0 | – | 24 FPS (A100) |
| RT-DETR | ResNet-50, 640×640 | 53.1 | – | 108 FPS (T4, TensorRT FP16) |
| **Open-vocabulary, zero-shot** | | | | |
| GLIP-L | Swin-L; FourODs, GoldG, Cap24M | 49.8 | 37.3 | – |
| OWL-ViT | ViT-L/14; O365, VG | – | 34.6 | – |
| Grounding DINO-T | Swin-T; O365, GoldG, Cap4M | 48.4 | 27.4 | – |
| Grounding DINO-L | Swin-L; O365, OI, GoldG | 52.5 | – | – |
| YOLO-World-L | O365, GoldG | – | 35.0 | 52.0 FPS (V100) |

### L2 — Tracking and video segmentation

| Benchmark | Model | Result | Speed (hardware) |
|---|---|---|---|
| DAVIS 2017 val | XMem | J&F 86.2 | 22.6 FPS |
|  | Cutie-base | J&F 88.8 | 36.4 FPS (V100) |
|  | SAM 2 (Hiera-L) | J&F 91.6 | 30.2 FPS (A100) |
| MOT17 test | MOTR | HOTA 57.8 / MOTA 73.4 / IDF1 68.6 | – |
|  | ByteTrack | HOTA 63.1 / MOTA 80.3 / IDF1 77.3 | 29.6 FPS (V100) |
|  | OC-SORT | HOTA 63.2 / MOTA 78.0 / IDF1 77.5 | – |
| TAP-Vid-DAVIS | PIPs | AJ 42.2 / <δ_avg 64.8 | – |
|  | TAPIR | AJ 56.2 / <δ_avg 70.0 | – |
|  | CoTracker | AJ 62.2 / <δ_avg 75.7 | – |

### L3 — Depth and camera pose

| Model | Type | NYUv2 | KITTI |
|---|---|---|---|
| Depth Anything (ViT-L) | Relative | 0.043 / 0.981 | 0.076 / 0.947 |
| Depth Anything V2 (ViT-L) | Relative | 0.045 / 0.979 | 0.074 / 0.946 |
| Marigold | Relative (diffusion) | 0.055 / 0.964 | 0.099 / 0.916 |
| Metric3D (ConvNeXt-L) | Metric | 0.083 / 0.944 | 0.058 / 0.964 |
| **Feed-forward camera pose** | | | |
| Model | Runtime | Re10K AUC@30 | CO3Dv2 AUC@30 |
| DUSt3R | ≈7 s | 67.7 | 76.7 |
| MASt3R | ≈9 s | 76.4 | 81.8 |
| CUT3R | ≈0.6 s | 75.3 | 82.8 |
| VGGT | ≈0.2 s | 85.3 | 88.2 |

### L4 — Video and spatial reasoning

| Model | Video-MME | VSI-Bench | Charades-STA R@1 (0.5 / 0.7) |
|---|---|---|---|
| GPT-4o (proprietary) | 71.9 | 34.0 | – |
| Gemini 1.5 Pro† | 75.0 | 45.4 | – |
| Qwen2-VL-72B† | 71.2 | – | – |
| LLaVA-Video-72B | 70.5 | 40.9 | – |
| LLaVA-OneVision-72B | 66.2 | 40.2 | – |
| TimeChat-7B | – | – | 32.2 / 13.4 |
| VTimeLLM-13B | – | – | 34.3 / 14.7 |
| Human | – | 79.2 | – |

### Human–model gap on spatial intelligence benchmarks

| Benchmark | Setting | Scale | Top model | Human | Human protocol | Main bottleneck |
|---|---|---|---|---|---|---|
| VSI-Bench | Egocentric video QA | 5000+ QA pairs | Gemini-1.5 Pro: 45.4 | 79.2 | Evaluated on a subset (VSI-Bench tiny) | Spatial reasoning |
| MMSI-Bench | Multi-image QA | 1000 questions | GPT-5: 41.9 | 97.2 | Five evaluators, unlimited time | Grounding, scene reconstruction |
| SpatialScore | Aggregated QA, 30 tasks | 5025 samples | Gemini-3-Pro: 60.1 | 86.6 | As reported by the authors | Broad spatial weaknesses |
| SpaCE-10 | Compositional QA | 5000+ QA pairs | LLaVA-OneVision-72B: 52.8 | 85.3 | Average of two people | Counting |
| OVO-S-Bench† | Streaming egocentric video | 1680 questions | Gemini-3.1-Pro: 59.2 | 92.2 | Experts with access to the video up to the question; 86.6 when answering from memory | Allocentric mapping |
| SFI-Bench | Spatial–functional video QA | 1500+ questions | Gemini-3.1-Pro: 73.8 | n.r. | – | Integrating memory, function, knowledge |
| SpatialWorld† | Interactive agents | 760 tasks | GPT-5: 17.4 | n.r. | Humans verified task feasibility only | Exploration, long-horizon planning |

### L5 — World models and forecasting

| Model | Reported result |
|---|---|
| DriveDreamer | FID 52.6, FVD 452.0 |
| Vista | FID 6.9, FVD 89.4 |
| OccWorld | mIoU 17.14, IoU 26.63 (18.0 FPS) |
| MTR | mAP 0.413, minADE 0.605 m, minFDE 1.221 m, miss rate 0.135 |
| Wayformer | mAP 0.419, minADE 0.545 m, minFDE 1.128 m, miss rate 0.123 |

### L6 — Robot policies and driving

| Benchmark | Model | Result | Inference rate (hardware) |
|---|---|---|---|
| LIBERO | Diffusion Policy | 72.4% | – |
|  | Octo | 75.1% | – |
|  | OpenVLA | 76.5% | ≈6 Hz (RTX 4090) |
|  | π0 | 94.2% | 73 ms per 50-step chunk (RTX 4090) |
|  | OpenVLA-OFT | 97.1% | 109.7 Hz (A100) |
| SimplerEnv | RT-1 | 52.4% | – |
|  | RT-2-X | 46.3% | – |
|  | Octo-Base | 11.0% | – |
|  | OpenVLA | 34.3% | – |
|  | CogACT† | 74.8% | – |
| nuScenes (open loop) | UniAD | L2 1.03 m; collision 0.31% | 1.8 FPS (A100) |
|  | VAD-Base | L2 0.72 m; collision 0.22% | 4.5 FPS (RTX 3090) |
| Bench2Drive (closed loop) | UniAD-Base | DS 45.81; SR 16.36% | – |
|  | VAD | DS 42.35; SR 15.00% | – |

### Inference speed and memory

| Level | Model | Speed | Memory | Hardware and setting |
|---|---|---|---|---|
| L1 | RT-DETR-R50 | 108 FPS | n.r. | T4, TensorRT FP16, 640×640 |
| L1 | YOLO-World-L | 52.0 FPS | n.r. | V100, re-parameterized model |
| L2 | SAM 2 (Hiera-B+ / L) | 43.8 / 30.2 FPS | n.r. | A100, video, batch size 1 |
| L2 | ByteTrack | 29.6 FPS | n.r. | V100, MOT17 |
| L3 | Depth Pro | 0.34 s per image | n.r. | V100, 1536×1536 output |
| L3 | VGGT | 0.14 s (10 frames); 8.75 s (200 frames) | 3.6 GB; 40.6 GB | H100, 336×518 |
| L3 | CUT3R | 16.6 FPS | n.r. | A100, 512×144 |
| L3 | Spann3R | ≈65 FPS | 11 GB | RTX 4090 |
| L4 | VideoLLM-online | 13.5 FPS | 18.2 GB | A100, streaming dialogue |
| L5 | OccWorld | 18.0 FPS | n.r. | As reported by the authors |
| L6 | OpenVLA | ≈6 Hz | 16.8 GB | RTX 4090, bfloat16 |
| L6 | π0 | 73 ms per 50-step action chunk | n.r. | RTX 4090, three cameras |
| L6 | OpenVLA-OFT | 109.7 Hz | n.r. | A100, LIBERO |
| L6 | UniAD | 1.8 FPS | n.r. | A100, nuScenes |
| L6 | VAD-Tiny / VAD-Base | 16.8 / 4.5 FPS | n.r. | RTX 3090, nuScenes |
| L6 | TransFuser | 27.6 ms per frame | n.r. | RTX 3090, single model |

### Published ablations on cross-level transfer

| Link | Study | Varied component | Metric (data) | Without → with | Type |
|---|---|---|---|---|---|
| L1→L2 | MOTRv2 | YOLOX detections as queries for MOTR | HOTA (DanceTrack val) | 56.7 → 63.7 | C |
| L2→L6 | ATM | Predicted point tracks as policy input | Success, % (LIBERO-Long) | 16.7 → 39.3 | C |
| L3→L4 | SpatialRGPT | Relative-depth input | Direct distance, % (SpatialRGPT-Bench) | 35.1 → 41.2 | P |
| L3→L6 | DP3 | Point cloud vs image observation | Mean success, % (6 tasks) | 40.7 → 78.3 | C |
| L3→L6 | SpatialVLA | Ego3D position encoding | Success, % (SimplerEnv, Move Near, VA) | 66.7 → 79.2 | C |
| L4→L6 | ECoT | Embodied chain-of-thought | Success, % (OOD view) | 30 → 64 | C |
| L5→L6 | GR-1 | Video prediction + video pretraining | Avg. length (CALVIN ABCD→D) | 3.33 → 4.21 | C |
| L5→L6 | V-JEPA 2† | World model for planning (Cosmos vs V-JEPA 2-AC) | Success, % (pick-and-place) | 0 → 50 | P |
| L1–L5→L6 | UniAD | Tracking, mapping, motion, occupancy modules | Avg. collision, % (nuScenes) | 0.77 → 0.43 | C |
| L1–L5→L6 | Li et al. | Perception removed; ego status only (Ego-MLP) | Avg. L2, m (nuScenes, open loop) | UniAD 1.03; Ego-MLP 0.35 | N |

## Citation

If you find this list or the review useful, please cite:

```bibtex
@article{pixels2actions2026,
  author  = {Singh, Binay Kumar and Da Vitoria Lobo, Niels},
  title   = {From Pixels to Actions: A Comprehensive Review of Spatiotemporal Understanding from Visual Perception to Vision-Language-Action Models},
  journal = {J. Imaging},
  year    = {2026},
  note    = {Under review. Preprint: doi:10.20944/preprints202611.2452.v1}
}
```

GitHub also shows a **Cite this repository** button generated from `CITATION.cff`.

## How this list stays up to date

A GitHub Action (`.github/workflows/arxiv_watch.yml`) searches arXiv every Monday with the same search phrases used in the review. It opens an issue that lists new candidate papers not yet in the list, and the maintainers add the relevant ones. Watch or star this repository to follow the updates.

## Contributing

Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the format. Please place each paper under the **highest** P2A level it addresses and state which levels it spans.
