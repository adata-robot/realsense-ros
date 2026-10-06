# Changelog / 變更紀錄

This file records every **tag** cut on this repository: what the tag contains,
and which upstream release it is built on. One section per tag, newest first.

本檔案記錄本 repo 每一個 **tag**：該 tag 包含什麼、建立在上游哪一個版本之上。
一個 tag 一節，新的在上面。

---

## Provenance / 專案來源

This repository is a **fork of the open-source project
[IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros)**.
All five packages (`realsense2_camera`, `realsense2_camera_msgs`,
`realsense2_description`, `realsense2_rgbd_plugin`,
`realsense2_ros_mqtt_bridge`) come from upstream; none is written in-house.

From `v1.0.0` onwards this repository uses **its own version line**, starting
at 1.0.0. Our version numbers are **not comparable** with upstream RealSense
version numbers — a tag of `v1.0.0` here is *newer*, not older, than upstream
`4.58.3`. The upstream baseline of each tag is stated in that tag's section
below.

The original upstream `CHANGELOG.rst` files inside each package are left
untouched on purpose: they are upstream's history and stop at the upstream
release we forked from. This `CHANGELOG.md` is the only place that describes
our tags.

本 repo **fork 自開源專案
[IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros)**。
五個套件（`realsense2_camera`、`realsense2_camera_msgs`、
`realsense2_description`、`realsense2_rgbd_plugin`、
`realsense2_ros_mqtt_bridge`）全部來自上游，沒有自行開發的套件。

自 `v1.0.0` 起，本 repo 改用**自己的版本線**，從 1.0.0 重新起算。我們的版號
與上游 RealSense 的版號**不可互相比較** — 這裡的 `v1.0.0` 比上游 `4.58.3`
**新**，不是舊。每個 tag 各自的上游基準版本，寫在下方該 tag 的小節裡。

各套件內原本的上游 `CHANGELOG.rst` 刻意保持不動：那是上游的歷史，停在我們
fork 的那個上游版本。我們自己的 tag 只記在本 `CHANGELOG.md`。

---

## v1.0.0 — 2026-10-06

First tag of our own version line, and the first time this repository is
tagged at all.

我們自有版本線的第一個 tag，也是本 repo 第一次打 tag。

### Upstream baseline / 上游基準

| | |
|---|---|
| Upstream project / 上游專案 | [IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros) |
| Upstream release / 上游版本 | **4.58.3** |
| Upstream commit / 上游 commit | `60c8509` (2026-07-20) |

This tag also **moves `main` up from upstream 4.56.4 to upstream 4.58.3**.
The previous `main` was forked at upstream `bafc210` (4.56.4, 2025-07-23) and
was never tagged.

本 tag 同時把 `main` 的上游基準**從 4.56.4 升到 4.58.3**。先前的 `main`
fork 自上游 `bafc210`（4.56.4, 2025-07-23），當時沒有打過 tag。

### Our changes on top of upstream / 我們在上游之上的修改

- **Auto-launch the RealSense camera** so the camera comes up with the robot
  bring-up instead of needing a separate launch.
  **開機自動啟動 RealSense 相機**，隨車輛 bring-up 一起起來，不必另外下 launch。
- **Expose a start-up delay parameter for dual-camera setups**, so the two
  cameras do not initialise at the same instant and contend for USB bandwidth.
  **雙相機啟動延遲參數化**，避免兩台相機同時初始化而搶 USB 頻寬。
- **Separate the depth resolution and the RGB parameters**, so each stream can
  be configured independently for the AMR's needs.
  **深度解析度與 RGB 參數分開設定**，兩條串流可依 AMR 需求各自調整。
- **Adopt our own version line**: every `package.xml` reset to `1.0.0`.
  **改採自有版本線**：所有 `package.xml` 版本重設為 `1.0.0`。

### Package versions / 套件版本

| Package | Version | Origin / 來源 |
|---|---|---|
| `realsense2_camera` | 1.0.0 | upstream 4.58.3 |
| `realsense2_camera_msgs` | 1.0.0 | upstream 4.58.3 |
| `realsense2_description` | 1.0.0 | upstream 4.58.3 |
| `realsense2_rgbd_plugin` | 1.0.0 | upstream 4.58.3 |
| `realsense2_ros_mqtt_bridge` | 1.0.0 | upstream 4.58.3 |

### Notes / 注意事項

- `realsense2_camera/include/constants.h` still reports
  `REALSENSE_ROS_VERSION = 4.58.3`. That constant is the **upstream librealsense
  ROS wrapper version** and is checked against the camera firmware, so it is
  deliberately left alone. It is not our package version.
  `realsense2_camera/include/constants.h` 仍回報
  `REALSENSE_ROS_VERSION = 4.58.3`。該常數代表**上游 librealsense ROS wrapper
  的版本**，會與相機韌體對應檢查，因此刻意不動。它不是我們的套件版本。
- The package version goes **downwards** (4.58.3 → 1.0.0). If these packages
  are ever deployed as `.deb` via bloom/apt, an already-installed 4.58.3 will
  **not** be upgraded to 1.0.0 automatically — purge first, or use
  `--allow-downgrades`. Building from source is unaffected.
  套件版號是**往下走**的（4.58.3 → 1.0.0）。若日後透過 bloom/apt 以 `.deb`
  佈署，已安裝 4.58.3 的機器**不會**自動升級到 1.0.0 — 需先移除，或使用
  `--allow-downgrades`。從原始碼編譯不受影響。
