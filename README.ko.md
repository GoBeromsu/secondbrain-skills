<p align="center">
  <img src="assets/brand/splash.jpg" alt="달빛 비치는 돌 테라스의 촛불 켠 책상에서 펼친 책들이 은하수 아래로 날아가고, 가는 빛의 선이 책들을 서로 이어 별자리로 이어지는 Blender 렌더" width="100%">
</p>

<p align="center">
  <a href="https://github.com/GoBeromsu/secondbrain-skills/actions/workflows/validate.yml"><img alt="validate" src="https://github.com/GoBeromsu/secondbrain-skills/actions/workflows/validate.yml/badge.svg"></a>
  <a href="https://github.com/GoBeromsu/secondbrain-skills/releases"><img alt="release" src="https://img.shields.io/github/v/release/GoBeromsu/secondbrain-skills?include_prereleases&amp;label=release&amp;color=7c3aed"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-f0b85a"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/format-Agent%20Skills-1d1936"></a>
  <a href="CODE_OF_CONDUCT.md"><img alt="Contributor Covenant 2.1" src="https://img.shields.io/badge/Contributor%20Covenant-2.1-4f8f7a"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>한국어</b>
  <br>
  <a href="#빠른-시작">빠른 시작</a> · <a href="#동작-방식">동작 방식</a> · <a href="#패키지">패키지</a> · <a href="#설치">설치</a> · <a href="CONTRIBUTING.md">기여하기</a> · <a href="ACKNOWLEDGEMENTS.md#감사의-말">감사의 말</a>
</p>

**secondbrain-skills**는 사서가 도서관을 꾸리듯 에이전트가 Obsidian 볼트를 꾸리고, 그 안의 지식을 서로 잇게 해 주는 Agent Skill 모음입니다. 자료는 반납함으로 들어오고 원문은 손대지 않은 채 서고에 보존됩니다. 그 원문으로 엮은 페이지는 관련된 페이지, 인물, 저작과 하나하나 연결되어, 흩어진 노트가 하나의 별자리처럼 읽히게 됩니다. 질문에는 그 연결을 따라가며 서가의 출처를 달아 답합니다.

세컨드 브레인은 노트 더미가 아니라 노트 사이의 연결입니다. 이 스킬들은 그 연결을 만들고 지킵니다.

패키지 하나는 한 가지 일을 맡는 `SKILL.md` 하나입니다. 루트 스킬도, 공유 런타임도 없습니다. 디스패처는 직접 켤 때만 도는 `secondbrain-mode` 하나입니다. 에이전트는 그 작업에 필요한 패키지만 불러옵니다.

## 빠른 시작

```sh
claude plugin marketplace add GoBeromsu/secondbrain-skills
claude plugin install secondbrain-skills@secondbrain-skills
```

> [!TIP]
> 그다음에는 평소 말로 시키면 됩니다. *"이 탭들 capture 해줘."* · *"이 글 ingest 해줘."* · *"내 볼트에 간격 반복에 대해 뭐라고 적혀 있어?"* · *"AI 폴더 lint 해줘."*

다른 런타임은 [설치](#설치)를 보십시오.

## 동작 방식

<p align="center">
  <img src="assets/demo/workflow.svg" alt="네 구역: 반납함(capture, ingest의 Inbox 일괄 처리), 서고(ingest가 Raw 원문을 그대로 보존), 별자리(위키 페이지, Entity, Map이 하나의 네트워크로 연결), 열람실(query가 연결을 따라가며 출처를 달아 답함)과 서가 관리 순환(lint, audit, verify)" width="100%">
</p>

| 원칙 | 실제로 뜻하는 것 |
| --- | --- |
| **판단은 스킬이 맡습니다.** | 무엇을 고르고, 어떻게 분류하고, 언제 멈출지는 Markdown에 적습니다. 스크립트는 질문 하나에만 답하고 실행을 막지 않습니다. |
| **원문은 남습니다.** | ingest 하거나 저장하라고 건넨 자료는 무엇을 쓰기 전에 먼저 Raw 노트로 원문 그대로 보존합니다. 조사하며 읽은 웹 페이지는 링크로만 남습니다. |
| **형식을 안다고 써도 되는 것은 아닙니다.** | 패키지는 작업이 허락한 정확한 위치에만 쓰고, 쓴 결과를 다시 읽습니다. |
| **증거가 없으면 성공이 아닙니다.** | 파싱은 렌더링이 아니고, 종료 코드는 쓰기의 증거가 아닙니다. 패키지는 어느 수준까지 확인했는지 밝힙니다. |

## 패키지

독립된 패키지 스물한 개입니다. 각 행은 그 패키지를 정의하는 `SKILL.md`로 이어지고, 에이전트는 그 `description`을 보고 패키지를 고릅니다. `principle-*` 원칙은 스스로 불리지 않고, 패키지의 단계나 `secondbrain-mode`가 이름을 댈 때 읽힙니다.

| 서가 | 패키지 | 맡는 일 |
| --- | --- | --- |
| **모으기** | [`capture`](plugin/skills/capture/SKILL.md) | 탭, URL, 파일, 대화, 에이전트 세션을 Inbox 후보로 저장합니다. |
| **엮기** | [`ingest`](plugin/skills/ingest/SKILL.md) | 자료 하나나 고른 Inbox 묶음을 보존된 Raw 노트와 위키 페이지, Entity, Map으로 만들고 qmd 색인을 새로 고칩니다. |
| | [`onboard`](plugin/skills/onboard/SKILL.md) | 새 볼트를 소유자 인터뷰로 세팅하고, 소유자의 `Me.md`를 만들거나 고치고, 기존 볼트를 진단합니다. |
| | [`term`](plugin/skills/term/SKILL.md) | 분야 용어를 조사해 Term 페이지를 쓰거나 고칩니다. |
| | [`concept`](plugin/skills/concept/SKILL.md) | 아이디어나 방법론을 조사해 Concept 페이지를 쓰거나 고칩니다. |
| | [`entity`](plugin/skills/entity/SKILL.md) | 이름 있는 대상을 조사해 타입별 템플릿으로 Entity 페이지를 쓰거나 고칩니다. |
| **묻기** | [`query`](plugin/skills/query/SKILL.md) | 위키에서 출처를 달아 답하고, 빈 곳을 위키로 되돌립니다. |
| **모드** | [`secondbrain-mode`](plugin/skills/secondbrain-mode/SKILL.md) | 켜 두면 새 단어, 방법론, 이름 있는 대상의 위키 작업을 서브에이전트에 맡깁니다. 하나면 포그라운드에서, 둘 이상이면 백그라운드에서 실행합니다. 상위 에이전트는 말없이 기다린 뒤 기록 결과를 한 줄로 보고합니다. |
| **서가 관리** | [`lint`](plugin/skills/lint/SKILL.md) | 링크, 위치, frontmatter, 색인·로그 동기화 같은 기계적 건강 검사, 또는 개수만 보여 주는 상태 요약. |
| | [`audit`](plugin/skills/audit/SKILL.md) | Map 묶음별로 위키 페이지를 표본 추출해 품질을 매깁니다(읽기 전용). |
| | [`verify`](plugin/skills/verify/SKILL.md) | 한 페이지의 주장을 인용한 증거와 대조합니다. |
| **원칙** | [`principle-editing`](plugin/skills/principle-editing/SKILL.md) | 쓰기 전에 대상을 확정하고, 요청한 것만 바꾸고, 다시 읽어 확인합니다. |
| | [`principle-knowledge-notes`](plugin/skills/principle-knowledge-notes/SKILL.md) | Term, Concept, Guide, Entity 구분, Entity 타입, 볼트 영역별 허용 쓰기. |
| | [`principle-archival`](plugin/skills/principle-archival/SKILL.md) | 기록의 출처, 원질서, 계층, 집합 기술. |
| | [`principle-writing`](plugin/skills/principle-writing/SKILL.md) | 혼자 읽히는 노트, 조사 기록 배제, 저자의 목소리, 고쳐 통합하기. |
| | [`principle-markdown`](plugin/skills/principle-markdown/SKILL.md) | 프런트매터, 링크, 블록, TL;DR, 인용, 노트 모양, 다이어그램. |
| **Obsidian** | [`obsidian-bases`](plugin/skills/obsidian-bases/SKILL.md) | Obsidian Bases: `.base` 파일과 임베드된 base 블록. |
| | [`obsidian-cli`](plugin/skills/obsidian-cli/SKILL.md) | 공식 `obsidian` CLI로 실행 중인 데스크톱 앱을 다룹니다. |
| | [`obsidian-clipper`](plugin/skills/obsidian-clipper/SKILL.md) | Web Clipper 템플릿 JSON을 쓰고 고칩니다. |
| | [`obsidian-sync`](plugin/skills/obsidian-sync/SKILL.md) | `ob` 클라이언트로 하는 헤드리스 Obsidian Sync. |
| | [`obsidian-visualize`](plugin/skills/obsidian-visualize/SKILL.md) | JSON Canvas, Excalidraw, Pele mermaid 시각화. |

## 설치

각 런타임의 공식 플러그인·스킬 레지스트리로 설치하고, 업데이트도 같은 경로로 합니다. 이 저장소는 설치 스크립트를 제공하지 않습니다. 플러그인과 함께 스킬 디렉터리에 복사본을 두면 복사본이 플러그인을 가립니다.

<details open>
<summary><b>Claude Code</b></summary>

```sh
claude plugin marketplace add GoBeromsu/secondbrain-skills
claude plugin install secondbrain-skills@secondbrain-skills
# 업데이트
claude plugin marketplace update secondbrain-skills
claude plugin update secondbrain-skills@secondbrain-skills
```
</details>

<details>
<summary><b>Codex</b></summary>

```sh
codex plugin marketplace add GoBeromsu/secondbrain-skills
codex plugin add secondbrain-skills@secondbrain-skills
# 업데이트
codex plugin marketplace upgrade secondbrain-skills
codex plugin add secondbrain-skills@secondbrain-skills
```
</details>

<details>
<summary><b>GJC</b></summary>

```sh
gjc plugin marketplace add GoBeromsu/secondbrain-skills
gjc plugin install secondbrain-skills@secondbrain-skills
# 업데이트
gjc plugin marketplace update secondbrain-skills
gjc plugin upgrade secondbrain-skills@secondbrain-skills
```
</details>

<details>
<summary><b>Grok Build</b></summary>

```sh
grok plugin marketplace add GoBeromsu/secondbrain-skills
```

설치와 업데이트는 Marketplace 탭에서 합니다.
</details>

<details>
<summary><b>Hermes</b></summary>

```sh
hermes plugins install "https://github.com/GoBeromsu/secondbrain-skills#plugin" --enable
```

portable 플러그인이며 스킬은 `<namespace>:<name>`으로 불리고, `plugins.auto_apply: true`면 자동으로 업데이트됩니다. Hermes에는 `v0.1.0` 태그를 설치하지 마십시오.
</details>

<details>
<summary><b>그 밖의 런타임</b> (Cursor, 일반 Agent Skills, Aside)</summary>

플러그인 레지스트리가 없는 런타임은 스킬 디렉터리의 `skills/<name>/` 폴더를 읽습니다. 그 런타임이 문서화한 가져오기 방법을 쓰십시오. Aside는 `<account root>/skills/user/<name>/SKILL.md`를 읽습니다.
</details>

## 검증된 것

모든 push와 pull request는 CI에서 [`validate`](.github/workflows/validate.yml)를 돌립니다.

| 검사 | 도구 |
| --- | --- |
| 플러그인 형식 | `claude plugin validate . --strict` |
| 매니페스트가 파싱되고 이름과 버전이 모두 같은지 | [`scripts/validate.py`](scripts/validate.py) |
| `plugin/skills/<name>/SKILL.md`의 frontmatter `name`이 폴더 이름과 같고 description이 1,024자 이내인지 | `scripts/validate.py` |
| 모든 패키지가 두 README에 실려 있고 상대 링크가 모두 이어지는지 | `scripts/validate.py` |
| 모든 이미지가 [에셋 원장](assets/asset-ledger.json)에 기록됐는지, SVG에 스크립트·외부 참조가 없는지, 아이콘이 정사각형 PNG인지 | `scripts/validate.py` |
| 함께 싣는 스크립트가 컴파일되는지, 선택 시 `link-lint.py`가 [평가셋](evals/README.md)을 그대로 재현하는지 | `scripts/validate.py` |

같은 검사를 로컬에서 `python3 scripts/validate.py`로 돌릴 수 있습니다.

테스트용 볼트는 저장소 밖의 `<dir>/fixture-vault/`와 `<dir>/lint-links/`에 둡니다. 린트 회귀 검사까지 돌리려면 `SB_EVAL_FIXTURES="<dir>" python3 scripts/validate.py`로 실행합니다. [볼트를 사용하는 평가 스크립트](evals/README.md)에는 환경 변수보다 우선하는 `--fixtures <dir>`도 넘길 수 있습니다.

> [!NOTE]
> 모두 정적 검사이며 런타임 로드를 주장하지 않습니다. 변경을 무엇에 대해 실행했는지는 그 변경의 커밋 메시지에 적습니다.

릴리스: `main`에서 `scripts/release.sh <version>`을 실행하면 모든 매니페스트의 버전을 맞추고(스킬에는 버전이 없습니다), 검증기를 돌리고, 태그를 달아 push한 뒤 프리릴리스를 게시합니다.

## 기여와 감사

이슈와 pull request를 환영합니다. [CONTRIBUTING.md](CONTRIBUTING.md)부터 읽어 주시고, 보안 문제는 [SECURITY.md](SECURITY.md)에 적힌 대로 비공개로 알려 주십시오. 참여하는 모든 분은 [행동 강령](CODE_OF_CONDUCT.md)을 따릅니다.

이 도서관은 다른 사람들의 서가 위에 서 있습니다. kepano의 obsidian-skills, 구요한의 cmds-llm-wiki, Andrej Karpathy의 LLM Wiki 패턴 등입니다. 누가 무엇을 어떤 라이선스로 기여했는지는 [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md#감사의-말)에, 원 저작물 고지는 [NOTICE](NOTICE)에 있습니다.

## 라이선스

[MIT](LICENSE). 원 저작물의 허가 고지는 [NOTICE](NOTICE)에 있습니다. `assets/`의 그림은 모두 직접 제작한 원본으로 [에셋 원장](assets/asset-ledger.json)에 기록되어 있습니다. 배너는 외부 에셋 없이 절차적으로 만든 Blender 장면 [`scripts/art/showcase.py`](scripts/art/showcase.py)를 Cycles로 렌더링한 것이며, 스크린샷은 하나도 없습니다.
