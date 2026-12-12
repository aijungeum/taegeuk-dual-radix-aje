# taegeuk-dual-radix-aje


**태극 이중 진법(16⁴ × 3³) 위상 수렴과 2.25(9/4) 지수 바닥 경계에 관한 연구**  
*Study on Taegeuk Dual-Radix (16⁴ × 3³) Phase Convergence and the 2.25 (9/4) Exponent Floor Bound: From 4D Prime Dynamics to a Constant-Time MDS Sponge Hash*

* **Author:** KYG (aijungeum@gmail.com)
* **Affiliation:** AiJungEum Research (https://aijungeum.com)
* **Date:** November 29, 2026  
* **Papers:** [한국어 논문 (KO)](./PAPER_TAEGEUK_KO.md) | [English Paper (EN)](./PAPER_TAEGEUK_EN.md)

---

## Overview

This project formalizes the **Taegeuk Dual-Radix Unified Model**, which couples the four phase spiral arms of the 16-bit character system **AiJungEum ($16^4$)** with a **base-27 ($3^3$)** balanced ternary wave ($\{-1, 0, +1\}$) temporal axis, and provides Rust and Python implementations of the **512-bit constant-time MDS sponge hash (Taegeuk Dual-Radix Sponge)** designed upon this architecture.

* **2.25 (9/4) Floor Bound:** Models the asymptotic floor bound formed at the critical equilibrium point between spatial compression (denominator $4 = 2^2$) and temporal restoring force (numerator $9 = 3^2$).
* **512-bit Constant-Time Sponge:** Configured with a rate $r = 256$, capacity $c = 256$, an 18-round permutation, and a dual $\text{GF}(2^4)$ circulant MDS matrix ($M = \text{circ}(1, 2, 4, 9)$).
* **Lossless 17-Char Codec:** Losslessly encodes a 256-bit (32-byte) hash digest into 17 characters (16 AiJungEum characters + 1 `aje-base27` parity character).
* **AEAD Stream Cipher:** Provides an encryption and decryption module featuring master key derivation, nonce generation, and constant-time MAC authentication.

---

## 개요

본 프로젝트는 16비트 문자 체계 **AI정음(16⁴)**의 4개 위상 나선팔과 27진법(3³) 균형 3진 파동({-1, 0, +1}) 시간축을 결합한 **태극 이중 진법 통합 모델**을 정식화하고, 이를 기반으로 설계된 '512비트 상수 시간 MDS 스펀지 해시(Taegeuk Dual-Radix Sponge)'의 Rust 및 Python 구현체를 제공합니다.

* **2.25 (9/4) Floor Bound:** 공간 압축(분모 4 = 2²)과 시간 복원력(분자 9 = 3²)의 임계 평형점에서 형성되는 점근 바닥 경계 모델링
* **512-bit Constant-Time Sponge:** Rate r=256, Capacity c=256, 18라운드 치환 및 이중 GF(2⁴) 순환 MDS 행렬(M = circ(1, 2, 4, 9)) 적용
* **Lossless 17-Char Codec:** 256비트(32바이트) 해시 다이제스트를 17글자(AI정음 16자 + `aje-base27` 패리티 1자)로 무손실 인코딩
* **AEAD Stream Cipher:** 마스터 키 파생, 난스(Nonce), 상수 시간 MAC 인증을 포함한 암·복호화 모듈 제공

---

## Repository Structure

```text
taegeuk-dual-radix-aje/
├── PAPER_TAEGEUK_KO.md                 # 국문 연구 논문
├── PAPER_TAEGEUK_EN.md                 # 영문 연구 논문
├── taegeuk-dual-radix-aje-rs/          # Rust 상수 시간(Constant-Time) 프로덕션 구현 및 벤치마크
│   ├── Cargo.toml
│   └── src/
│       ├── lib.rs                      # 스펀지 해시, SWAR S-Box, MDS, AI정음 코덱, Zeroize
│       ├── cipher.rs                   # AEAD 스트림 암·복호화 예제
│       └── main.rs                     # 차분 공격, Precision SAC, 처리량 벤치마크
└── taegeuk-dual-radix-aje-py/          # Python 레퍼런스 구현 및 통계 검정 스위트
    ├── taegeuk_dual_radix_aje.py       # 해시 및 AI정음 코덱 참조 구현
    ├── example_encrypt_decrypt_tdra.py # 암·복호화 데모
    └── benchmark-tdra.py               # 차분 공격, SAC, NIST SP 800-22 통계 검정
```

---

## Quick Start

### 1. Rust (Constant-Time Release Benchmark)
```bash
cd taegeuk-dual-radix-aje-rs
cargo run --release
```

### 2. Python (Reference & NIST SP 800-22 Test Suite)
```bash
cd taegeuk-dual-radix-aje-py
python example_encrypt_decrypt_tdra.py
python benchmark-tdra.py
```
*(※ AI정음 PUA 문자의 정상적인 글리프 렌더링을 위해 [AiJungEum Font](https://github.com/aijungeum/font-aijungeum/tree/main/_output) 설치를 권장합니다.)*

---

## Benchmark Summary

| 항목 (Metric) | 실측 결과 (Measured Result) | 비고 (Notes) |
| :--- | :--- | :--- |
| **Precision SAC (25,600 trials)** | 평균 **50.0096%** (표준편차 5.0173%) | Rust 기준 **0.194초** 소요 (이론치: 50.0000%) |
| **Differential Saturation** | **2~3라운드** 내 완전 포화 (`SATURATED`) | 18라운드 구성으로 **6~9배** 안전성 마진 확보 |
| **NIST SP 800-22 (524,288 bits)** | 핵심 4종 검정 **ALL PASS** ($\alpha = 0.01$) | Monobit `0.5508`, Block `0.0528`, Runs `0.2549`, DFT `0.3180` |
| **Native Throughput (10 MB)** | 최대 **16.38 MB/s** | Rust `--release` 단일 스트림 기준 |

---

## License

This project is licensed under the **MIT License**.




