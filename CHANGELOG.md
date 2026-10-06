## v1.0.0 — 2026-10-06

| | |
|---|---|
| Upstream project | [IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros) |
| Upstream release | 4.58.3 |
| Upstream commit | `60c8509` (2026-07-20) |
| Previous `main` baseline | upstream 4.56.4 (`bafc210`, 2025-07-23), never tagged |

| Package | Version | Origin |
|---|---|---|
| `realsense2_camera` | 1.0.0 | upstream 4.58.3 |
| `realsense2_camera_msgs` | 1.0.0 | upstream 4.58.3 |
| `realsense2_description` | 1.0.0 | upstream 4.58.3 |
| `realsense2_rgbd_plugin` | 1.0.0 | upstream 4.58.3 |
| `realsense2_ros_mqtt_bridge` | 1.0.0 | upstream 4.58.3 |

This repository is a fork of the open-source project
[IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros),
starting from upstream release **4.58.3**. All five packages come from
upstream; none is written in-house.

This is the first tag ever cut on this repository, and the start of our own
version line. Our version numbers are **not comparable** with upstream
RealSense version numbers — `v1.0.0` here is *newer* than upstream `4.58.3`,
not older. This tag also moves `main` up from the older upstream 4.56.4 base
to 4.58.3.

Our changes on top of upstream:

- Auto-launch the RealSense camera, so it comes up with the robot bring-up
  instead of needing a separate launch.
- Expose a start-up delay parameter for dual-camera setups, so the two cameras
  do not initialise at the same instant and contend for USB bandwidth.
- Separate the depth resolution from the RGB parameters, so each stream can be
  configured independently for the AMR's needs.
- Reset every `package.xml` version to `1.0.0`.

Notes:

- The upstream `CHANGELOG.rst` inside each package is left untouched. It is
  upstream's history and stops at the release we forked from; our tags are
  recorded only here.
- `realsense2_camera/include/constants.h` still reports
  `REALSENSE_ROS_VERSION = 4.58.3`. That constant is the upstream librealsense
  ROS wrapper version and is checked against the camera firmware, so it is
  deliberately left alone. It is not our package version.
- The package version goes **downwards** (4.58.3 → 1.0.0). If these packages
  are ever deployed as `.deb` via bloom/apt, an already-installed 4.58.3 will
  not be upgraded to 1.0.0 automatically — purge first, or use
  `--allow-downgrades`. Building from source is unaffected.

本 repo fork 自開源專案
[IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros)，
起始於上游版本 **4.58.3**。五個套件全部來自上游，沒有自行開發的套件。

這是本 repo 第一次打 tag，也是我們自有版本線的起點。我們的版號與上游 RealSense
的版號**不可互相比較** — 這裡的 `v1.0.0` 比上游 `4.58.3` **新**，不是舊。本 tag
同時把 `main` 的上游基準從較舊的 4.56.4 升到 4.58.3。

我們在上游之上的修改：

- 開機自動啟動 RealSense 相機，隨車輛 bring-up 一起起來，不必另外下 launch。
- 雙相機啟動延遲參數化，避免兩台相機同時初始化而搶 USB 頻寬。
- 深度解析度與 RGB 參數分開設定，兩條串流可依 AMR 需求各自調整。
- 所有 `package.xml` 版本重設為 `1.0.0`。

注意事項：

- 各套件內的上游 `CHANGELOG.rst` 保持不動。那是上游的歷史，停在我們 fork 的那個
  版本；我們自己的 tag 只記在本檔案。
- `realsense2_camera/include/constants.h` 仍回報
  `REALSENSE_ROS_VERSION = 4.58.3`。該常數代表上游 librealsense ROS wrapper 的
  版本，會與相機韌體對應檢查，因此刻意不動。它不是我們的套件版本。
- 套件版號是**往下走**的（4.58.3 → 1.0.0）。若日後透過 bloom/apt 以 `.deb` 佈署，
  已安裝 4.58.3 的機器不會自動升級到 1.0.0 — 需先移除，或使用
  `--allow-downgrades`。從原始碼編譯不受影響。
