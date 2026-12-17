# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository contents

- `index.html` — a single-file shopping list web app (the only source code in this repo), backed by a Supabase Postgres database
- `AI_기술_트렌드_요약.pptx` — a slide deck; not source code
- `이미지/` — reference images used alongside the deck

There is no `package.json`, build tool, linter, or test suite. There is nothing to install or build.

## Running

`index.html` is fully self-contained (inline `<style>` and `<script>`), with a single external dependency loaded from a CDN: the `@supabase/supabase-js` UMD build (`<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2">`). Open it directly in a browser, or serve it with any static file server, e.g.:

```
npx serve .
```

An internet connection is required both to load the Supabase client script and to reach the Supabase project itself.

## Supabase backend

- Project: `ryujel's Project` (ref `cwzkfcpgodxtmosunzwg`, region `ap-northeast-2`).
- Table: `public.shopping_items` — `id bigint generated always as identity primary key`, `text text not null`, `checked boolean not null default false`, `created_at timestamptz not null default now()`.
- RLS is enabled with a permissive `for all` policy granted to the `anon` role, since the app has no authentication and the `SUPABASE_URL/SUPABASE_KEY` constants at the top of `index.html`'s script are the public publishable (anon) key — safe to expose client-side because access is scoped entirely by that RLS policy, not by key secrecy.
- Managed via the Supabase MCP server (`mcp__supabase__*` tools) rather than a local migrations folder.

## Architecture of index.html

- All state lives in a single in-memory array of `{ id, text, checked }` items (`id` is the DB row's bigint id). The array is a client-side cache of `public.shopping_items`; every mutation writes through to Supabase via the `db` client (`createClient` from supabase-js) and every load (`loadItems`, called once on startup) reads from it — there is no `localStorage` persistence.
- `render()` does a full re-render of `<ul id="list">` from the `items` array on every mutation — there is no diffing, so any state change is followed by a `render()` call to stay in sync.
- Mutations (`addItem`, `toggleItem`, `removeItem`, `clearChecked`) are `async` and await the corresponding Supabase call (`insert`/`update`/`delete`); `toggleItem` updates local state optimistically and reverts + re-renders if the Supabase call fails, and the others log to `console.error` on failure without rolling back.
- List interactions (checkbox toggle, delete) use a single delegated click listener on `#list` rather than per-item listeners; `li.dataset.id` (coerced with `Number(...)`, since Supabase returns numeric ids) maps a DOM node back to its item.
- Item removal plays a CSS `fadeOut` animation before the item is actually spliced out of `items` (`removeItem` waits on `animationend`), so the array mutation — and the Supabase `delete` — is deferred relative to the click.

## 이미지 생성 제외 단어 (2부류)

새 단어가 나오면 아래 두 부류 중 하나에 해당할 때 이미지 생성 단어에서 제외한다.

1. **기존 이미지가 있는 단어** — Supabase `word_images`에 이미 있는 단어(뜻이 다른 동음이의어·(식재료) 식자재 행은 별개). 매번 DB와 대조한다.
2. **단어로 추출됐지만 불필요해 삭제한 단어** — `docs/삭제단어_기억.md`(= 엑셀 `예외단어` 시트)에 기록. 새로 지우면 두 곳에 함께 기록한다.

GPT가 제외·통합한 단어는 클로드가 다시 추가하지 않는다(충돌하면 GPT 의견 우선).

## 자막 단어 추출 규칙 (2026-12-02)

- 자막에 **실제로 쓰인 단어만**, 자막에 나온 순서로 추출한다. 줄 앞 화자(`나무꾼:`)는 단어에서 뺀다.
- **명사+하다 동사는 명사로 추출**한다(긴장하다 → 긴장, 생각하다 → 생각). 형용사형(따뜻하다 등)은 그대로 둔다.
- 추출한 단어가 `word_hanja`에 없으면 **신규 단어로 등록**(`word_pool`, status `new`). 단, 이미지 있는 단어·`docs/삭제단어_기억.md` 제외 단어는 등록하지 않는다.
- 스크립트: `백업/ebook_links_정리_스크립트.js`(잘못 붙은 태그 제거), `백업/ebook_단어추출_보정_스크립트.js`(하다→명사 + 신규 등록). 적용 전 `ebook_links` 백업 필수.

## 일상생활 자료 엑셀 양식 (2026-12-04)

- 일상생활(DB 작품번호 20000번대, 단원 1001-00 → 21001) 자료를 엑셀로 줄 때는 **항상 사용자가 가장 최근에 준 양식**으로 준다. 현재 최신 양식(2026-12-06, `백업/일상생활_이미지프롬프트_v7.3/2_사이트반영용_DB엑셀.xlsx`): 시트 `장면`(목차와 합침: no=`LifeStory-1001-00-F01` / 영역 / 소제목 / 장면 / 내용 / 대화 / 이미지파일(`LifeStory-1001-00-F01.webp`) / 이미지프롬프트) · `변경내역`(no / 영역 전 / 영역 후 / 소제목 전 / 소제목 후, 달라진 단원만). 대화 칸은 한 줄에 `화자: “대사”`, 줄바꿈으로 구분.
  - 만들기: `rest('ebook_stories?select=*&id=gte.20000&order=id')` 결과를 `/tmp/daily_db.json`에 저장 → `python3.13 백업/일상생활_v7/export_daily_excel_lite.py /tmp/daily_db.json <출력.xlsx> <비교 기준 엑셀>` (기준 엑셀을 주면 변경내역에 달라진 단원이 들어가고, DB에 프롬프트가 없을 때 기준 엑셀의 프롬프트를 쓴다).
  - 사용자가 또 새 양식의 엑셀을 주면 그 양식이 최신이다(이 목록과 스크립트를 갱신).
- 그림 파일 이름: 일상생활은 `LifeStory-{단원}-{NN}`(예 `LifeStory-1001-00-F01.webp`), Ebook(`10001-01-F01.webp`)과 섞이지 않게 접두를 쓴다. 업로드 경로는 `{작품번호}/{파일명}` = `21001/LifeStory-1001-00-F01.webp`. 사이트 그림 등록(`Ebook/admin.html`, `api/_lib/ebook.js`)이 이 이름을 받는다.
- 이전(2026-12-04 오전) 양식 `korlec_354_v2.xlsx`(시트 목차·장면표·생성목록·수정내역·수정요약, 이미지프롬프트 포함): `export_daily_excel.py`로 만든다. 이미지프롬프트는 DB에 없어 원본(`백업/일상생활_v7/korlec_354_v2.xlsx`)에서 가져온다.
- 일상생활 DB 등록: `백업/일상생활_v7/build_daily_rows.py`(엑셀 → ebook_stories 행). 그림 이름 규칙은 `21033/21033-01-F01.webp`.
- 사용자가 엑셀을 주면 DB와 비교(영역·소제목·장면 내용)해 달라진 곳만 `ebook_stories`에 반영한다(반영은 사용자가 ㅍ 한 뒤, 적용 전 백업).
- **역할(2026-12-04)**: 일상생활 자료는 사용자가 준 파일을 **그대로 올리는 것**이 일이다. 내용(소제목·자막·영역 등)에 대한 의견·수정 제안은 하지 않는다. 달라진 곳이 DB와 몇 개인지만 확인해 그대로 반영한다(백업 후, ㅍ 뒤).

## 이미지 없는 신규 단어 추출 (2026-12-14)

반대어·유사어·파생어·이미지 포함 단어에서 **DB 이미지에 없는 새 단어**를 뽑을 때는 항상 `docs/이미지없는_신규단어_추출.md`의 규칙으로 한다(제외 기준 · 구절 분리 · `~하다`/`~한`/`~히`/`~적` 어근 처리 · 조합어 분리 · 결과 엑셀 형식). 스크립트: `백업/이미지없는_단어_추출_스크립트.py`. 규칙을 바꾸면 그 MD도 같이 고친다.

**판단 순서**: 항상 원형·명사(어근)를 먼저 생각하고, 부사·관형사·형용사·파생어·복합어는 그 카드의 세부내역으로 처리한다. 변형·파생·복합어는 새 단어로 올리지 않는다(자세한 규칙은 위 MD).
