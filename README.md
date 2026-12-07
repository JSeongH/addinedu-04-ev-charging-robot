# 전기차를 충전해 주는 자율주행 로봇 (보관본)

> **📦 보관본 안내**
> 애드인에듀 ROS·AI 자율주행 과정 3기의 **최종 팀 프로젝트** 저장소 3개를 하나로 모은 보관본입니다. 커밋 기록은 모두 그대로입니다.
>
> | 항목 | 내용 |
> |---|---|
> | 기간 · 인원 | 2023.12.26 ~ 2024.01.25 · 6명 (**팀장**) |
> | 내 역할 | 팀 운영(WBS·회의록·설계 문서), FastDDS 기반 ROS2 다중 로봇(3대)–관제 PC 통신, 관제 GUI, 주차장 테스트 환경 설계 |
> | 기술 | ROS2 Humble, Python, OpenCV(ArUco), PyQt5, Raspberry Pi 4, Arduino |

## 📂 코드 보기 (`code/`)

당시 팀은 기능별 브랜치에서 개발하고 main에는 문서만 두었습니다. 처음 오신 분이 바로 코드를 볼 수 있도록 대표 브랜치 4개의 마지막 상태를 `code/` 폴더에 복사해 두었습니다. 전체 기록은 각 브랜치에 그대로 있습니다.

| 폴더 | 원래 브랜치 (마지막 커밋) | 내용 | 내 커밋 |
|---|---|---|---|
| [`code/01_network_gui`](code/01_network_gui) | `net-gui-aruco` (2024-01-23) | 로봇 3대–관제 PC 통신, PyQt5 관제 GUI, ArUco 마커 위치 추정 | 45 / 70 |
| [`code/02_integration`](code/02_integration) | `dev_branch` (2024-01-13) | 통신·GUI·자율주행·센서 패키지 8개를 합친 통합본 | 26 / 51 |
| [`code/03_auto_control`](code/03_auto_control) | `auto_control` (2024-01-24) | Nav2 주행, 라이다·초음파·비전 장애물 회피 | 8 / 62 |
| [`code/04_bringup_sim`](code/04_bringup_sim) | `bringup` (2024-01-23) | 로봇 실행 설정, 로봇 모델(URDF), Gazebo 시뮬레이션 | 8 / 8 |

> 실행하려면 Ubuntu 22.04, ROS2 Humble, 실제 로봇(Raspberry Pi 4)이 필요합니다. DB 접속 정보는 환경 변수로 읽으며, 과거 기록에 있던 접속 정보는 모두 지웠습니다(당시 DB는 이미 삭제됨).

## 🌿 브랜치 안내

| 브랜치 | 원본 | 내용 |
|---|---|---|
| `network`, `net-gui`, `net-gui-aruco`, `communication` | `addinedu-ros-3rd/ros-repo-2` | 로봇–관제 통신과 관제 GUI (내 커밋이 가장 많은 브랜치) |
| `dev_branch`, `gui-branch`, `auto_control`, `bringup`, `multy_spawn`, `aruco_branch`, `localization` 등 | `addinedu-ros-3rd/ros-repo-2` | 통합, 자율주행, 실행 설정, ArUco 위치 추정 |
| `final_project/*` | `Team-Delivevery-Final-Project/Final_Project` | 기획 문서·시나리오·다이어그램(`final_project/main`의 README), 로봇 제어, 데이터 수신 |
| `final_commit/*` | `Team-Delivevery-Final-Project/final_commit` | 발표 직전 정리본 (대부분 ros-repo-2와 같은 기록) |

아래는 당시 팀 README 원문입니다.

---

# final_commit