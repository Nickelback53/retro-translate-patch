# 함께 배포하는 외부 구성 요소

| 구성 요소 | 어디에 | 라이선스 | 출처 |
|---|---|---|---|
| xdelta3 3.2.0 (Windows x64) | 설치 폴더의 `xdelta3.exe` (xdelta 패치 적용) | Apache-2.0 — 전문 [licenses/xdelta3-Apache-2.0.txt](licenses/xdelta3-Apache-2.0.txt) | https://github.com/jmacd/xdelta |
| Tauri 2 | 앱 본체 | MIT / Apache-2.0 | https://tauri.app |

앱 본체에 함께 들어간 Rust·npm 라이브러리는 대부분 MIT / Apache-2.0 이에요(휴지통 `trash`, 압축 `flate2`·`zstd`·`tar`·`zip`,
해시 `sha1`·`sha2`·`md-5`·`crc32fast`·`blake3`(CC0-1.0 / Apache-2.0)·`adler2`(0BSD / MIT / Apache-2.0), 통신 `ureq`, React 등).
글꼴은 넣지 않아요 — 화면은 Windows 의 시스템 글꼴로 그려요.

## 함께 배포하지 않는 것 (사용자가 원할 때 공식 주소에서 받음)

- **adb (Android SDK Platform-Tools)**: 게임기 화면에서 Google 약관에 동의한 뒤 Google 공식 주소에서 받아요.
- **OpenAI Codex CLI** (Apache-2.0): 설정 → AI 에서 GitHub 의 OpenAI 공식 배포본을 받아요. 받은 파일이 공개된 SHA-256 과 같을 때만 설치해요.

## 데이터

- **한글패치 목록** `patch-list.json`: 누구나 게임 이름과 배포 링크를 올리는 목록으로 만들어요.
  플랫폼·게임·버전·날짜·링크만 있고 패치 파일은 없어요.
