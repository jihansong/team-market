---
description: Financial Model(Excel) 최종본을 자동 작성한다. 셀 수식 100%, XIRR, QA 통과.
---

# /financial-model — Financial Model 자동 작성

레포 루트 `CLAUDE.md` 스펙 적용. Excel 모델 **최종본** 완성.

준수:
- §0 **값 복사 금지 — 모든 셀 수식**. Assumptions 시트 분리, 전 시트가 가정 참조
- §3/§4: **XIRR** 기반 IRR + **MOIC**(ROI 아님) + 민감도
- §5 툴체인: ExcelJS로 수식 주입, **QA 스크립트로 수식 무결성·합계 검증 PASS** 필수
- 천단위 콤마, 음수 △/괄호, 숫자 우정렬

산출: .xlsx 레포 저장 → commit → 전달 → QA 결과(수식 100%/XIRR/합계) 1줄 보고.
