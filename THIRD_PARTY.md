# 함께 배포하는 외부 구성 요소

| 구성 요소 | 어디에 | 라이선스 | 출처 |
|---|---|---|---|
| xdelta3 3.2.0 (Windows x64) | 설치 폴더의 `xdelta3.exe` (xdelta 패치 적용) | Apache-2.0 — 전문 [licenses/xdelta3-Apache-2.0.txt](licenses/xdelta3-Apache-2.0.txt) | https://github.com/jmacd/xdelta |
| Tauri 2 | 앱 본체 | MIT / Apache-2.0 | https://tauri.app |
| chd-rs (`chd`) | 앱 본체 (CHD 디스크 이미지 읽기·쓰기) | BSD-3-Clause, © 2022 Ronny Chan — 전문 [licenses/chd-rs-BSD-3-Clause.txt](licenses/chd-rs-BSD-3-Clause.txt) | https://github.com/SnowflakePowered/chd-rs |
| UnRAR 7.1 소스 (`unrar` 로 컴파일해 넣음) | 앱 본체 (rar 풀기만, RAR 압축은 만들지 않음) | UnRAR 라이선스, © Alexander Roshal — 전문 [licenses/unrar-license.txt](licenses/unrar-license.txt) | https://www.rarlab.com |

앱 본체에 함께 들어간 Rust·npm 라이브러리는 대부분 MIT / Apache-2.0 이에요(휴지통 `trash`, 압축 `flate2`·`zstd`·`tar`·`zip`,
해시 `sha1`·`sha2`·`md-5`·`crc32fast`·`blake3`(CC0-1.0 / Apache-2.0)·`adler2`(0BSD / MIT / Apache-2.0), 통신 `ureq`, React 등).
7z 풀기 `sevenz-rust2`, CHD 압축 코덱 `lzma-rust2`·`flacenc`·`claxon` 은 Apache-2.0, `zrip` 은 MIT, bzip2 `libbz2-rs-sys` 는 bzip2-1.0.6,
PPMd `ppmd-rust` 는 CC0-1.0 / MIT-0 이에요.
글꼴은 넣지 않아요 — 화면은 Windows 의 시스템 글꼴로 그려요.

## 함께 배포하지 않는 것 (사용자가 원할 때 공식 주소에서 받음)

- **adb (Android SDK Platform-Tools)**: 게임기 화면에서 Google 약관에 동의한 뒤 Google 공식 주소에서 받아요.
- **OpenAI Codex CLI** (Apache-2.0): 설정 → AI 에서 GitHub 의 OpenAI 공식 배포본을 받아요. 받은 파일이 공개된 SHA-256 과 같을 때만 설치해요.
- **DroidDeck 킹덤 하츠 2 준비에 쓰는 도구** (「DroidDeck · 킹덤 하츠 2 한글패치 준비」에서 「내려받기」를 누를 때만):
  - OpenKH release2-1818 (Apache-2.0): GitHub 의 OpenKH 공식 릴리스에서 받아요. 안의 LICENSE · NOTICE 도 그대로 태블릿에 넣어요.
  - .NET 8 Desktop Runtime 8.0.34 x64 (Microsoft): Microsoft 공식 주소에서 받아요. 앱이 다시 나눠 주지 않아요.
  - kh-droiddeck-cutscene-fix (GPL-3.0, Reddit Ok_Wolverine_9277): 원작자 글의 링크에서 받아요. 소스와 라이선스는 원작자 배포처에 있어요.

## 데이터

- **한글패치 목록** `patch-list.json`: 누구나 게임 이름과 배포 링크를 올리는 목록으로 만들어요.
  플랫폼·게임·버전·날짜·링크만 있고 패치 파일은 없어요.
