taegeuk-dual-radix-aje

Study on Taegeuk Dual-Radix (16^4 \times 3^3) Phase Convergence and the 2.25 (9/4) Exponent Floor Bound: From 4D Prime Dynamics to a Constant-Time MDS Sponge Hash  
<br>

Author: KYG  
Email: aijungeum@gmail.com  
Affiliation: https://aijungeum.com  
Date: November 29, 2026  

Papers: [한국어 논문](./PAPER_TAEGEUK_KO.md) | [English Paper](./PAPER_TAEGEUK_EN.md)  
<br>

Abstract  

Building upon the prior study "A Study on the 4-Dimensional Topological Structure and Dynamical Convergence of Prime Distribution: The KYG Hypothesis Based on AiJungEum Encoding" (riemann-kyg-aje-4d) and reinterpreting OpenAI's announcement ("The Matrix Multiplication Exponent Is Nine Fourths"), this paper proposes the "Taegeuk Dual-Radix Unified Model." In this model, the central temporal axis is defined as a continuous double helix of Taegeuk ternary balanced-trit ({-1, 0, +1}) equilibrium waves (3^3 = base-27)), coupled with the 16-bit character system AiJungEum (16^4) forming the spiral arms and recursive 1/4 compression.  

At the critical threshold where the spatial compression of denominator 4 (2^2)) and the temporal restoring force of numerator 9(3^2) reach equilibrium, a 2.25(9/4) floor bound is formed. Based on this architecture, we design and verify a 512-bit constant-time sponge hash (Taegeuk Dual-Radix Sponge) utilizing a GF(2^4) circulant MDS matrix (Branch Number = 5).  
<br>

1. Introduction  

To overcome the limitations of the single hexadecimal (2^4) model in our prior research (riemann-kyg-aje-4d)—which mapped 2-byte primes (0 ~ 65,535) into the AiJungEum system and applied recursive 1/4 compression—this paper establishes the Taegeuk Dual-Radix Model by integrating a 3 x 3 x 3 = base-27) (aje-base27) balanced ternary wave ({-1, 0, +1}) as the temporal axis.  
<br>

2. Foundational Methodology  

• 2-Byte Prime Encoding: The 6,542 prime numbers within the range 0 ~ 65,535 are mapped to single AiJungEum characters C(p) in the Unicode Private Use Area (PUA) and decomposed into four 4-bit components (ja_1 ~ ja_4).  
• Recursive 1/4 Compression: Four consecutive elements are packed iteratively across 8 stages (6542 -> 1) until converging to a single singularity.    
<br>

3. Taegeuk Dual-Radix Model and the 2.25 (9/4) Floor Bound Hypothesis  

• Dual-Radix Structure: The temporal axis (t) governs contraction and emission via base-27 trits and a polarity variable rho in {+1, -1}, while the four surrounding spiral arms (W, X, Y, Z) generate rotational bias within a hexadecimal 4-phase space.  
• 2.25 Floor Bound: Rather than vanishing to 0, the radius r(p) asymptotically converges to 2.25 r_floor (2.25 times the floor radius)—the equilibrium point between the binary compression term and the ternary restoration term—exhibiting structural isomorphism with the algebraic matrix multiplication complexity lower-bound exponent omega = 9/4.   
<br>

4. Cryptographic Formulation (Taegeuk Dual-Radix Sponge)  

• 512-Bit Sponge State: Configured with a rate of r = 256 and a capacity of c = 256.  
• Dual GF(2^4) MDS Matrix: Introduces the circulant MDS matrix M = circ(1, 2, 4, 9) over the irreducible polynomial x^4 + x + 1, fundamentally eliminating 2-round local cancellations.  
• 18-Round Dual-Radix Permutation and Codec: Executes constant-time SWAR (SIMD Within A Register) operations and polarity inversions on a 4-round cycle. The resulting hash digest is losslessly encoded into 17 characters (16 AiJungEum characters + 1 aje-base27 parity character).  
<br>

5. Experimental Verification  
* Rust Constant-Time Implementation Verification:  
   • Precision SAC (25,600 trials, 0.200s): Recorded a mean bit flip rate of 50.0096% with a standard deviation of 5.0173% (native throughput: 15.77 MB/s).  
   • Differential Attack Diffusion: Reached a Minimum Hamming Weight (Min HW) of 97 and 59.98 active S-Boxes within 2 rounds, achieving full saturation (SATURATED) and securing a 9× safety margin.  
* Statistical Randomness Testing: Passed all core statistical randomness tests under NIST SP 800-22.    
<br>

6. Conclusion  

Through the Taegeuk dual-radix projection of 1-dimensional prime sequences, this study elucidates the dynamics of the 2.25(9/4) floor bound and empirically validates it through a secure, GF(2^4) MDS-based constant-time sponge hash.  
<br><br>



# 태극 이중 진법(16⁴ × 3³) 위상 수렴과 2.25(9/4) 지수 바닥 경계에 관한 연구: 4D 소수 동역학에서 상수 시간 MDS 스펀지 해시까지  
<br> 

저자: KYG  
이메일: aijungeum@gmail.com  
소속: https://aijungeum.com  
날짜: 2026년 11월 29일  
<br> 

## 초록 (Abstract)  
본 연구는 소수 분포의 4차원 위상 구조 및 동역학적 수렴에 관한 연구: AI정음(AiJungEum) 인코딩 기반의 KYG 가설(riemann-kyg-aje-4d)을 기반으로,  OpenAI의 발표(The Matrix Multiplication Exponent Is Nine Fourths)를 재해석한것으로, 
중심축 시간축의 정의를, 태극 3진법 균형 트릿(-1, 0, +1) 균형 파동(3^3 = 27진법)상태의 연속 2중나선으로 정의하고, 
나선팔인 16비트 문자 체계 AI정음(16^4)과 재귀적 1/4 압축에  결합한 

'태극 이중 진법 통합 모델'을 제시한다. AI정음의 4개 자음 요소로 구성된 분모 4의 공간 압축과, aje-base27의 3진 트릿 3개(3×3)로 구성된 분자 9의 시간 복원력이 평형을 이루는 임계 지점에서 2.25(9/4) 바닥 경계가 형성되며, 이를 바탕으로 GF(2^4) 순환 MDS 행렬(Branch Number = 5)을 적용한 512비트 상수 시간 스펀지 해시(Taegeuk Dual-Radix Sponge)를 설계·검증하였다.  
<br>

## 1. 서론  
선행 연구(riemann-kyg-aje-4d)에서 2바이트 소수(0 ~ 65,535)를 AI정음 체계로 변환해 재귀적 1/4 압축을 적용한 단일 16진(2^4) 모델의 한계를 극복하고자, 본 논문에서는 3 x 3 x 3 = 27진법(aje-base27)의 밸런스드 3진 파동({-1, 0, +1})을 시간 축으로 결합한 태극 이중 진법 모델을 구축한다.  
<br>

## 2. 기초 방법론  
* 2바이트 소수 인코딩: 0 ~ 65,535 범위 소수 6,542개를 유니코드 PUA 영역의 단일 AI정음 문자 C(p)로 매핑하고 4개의 4비트 성분(ja1 ~ ja4)으로 분리한다.  
* 재귀적 1/4 압축: 연속된 4개 원소를 패킹하여 8단계(6542 → 1)를 거쳐 단일 싱귤래리티에 도달한다.  
<br>

## 3. 태극 이중 진법 모델 및 2.25(9/4) 바닥 경계 가설  
* 이중 진법 구조: 시간축(t)은 27진법 트릿과 극성 변수 rho in {+1, -1}로 수축/방출을 제어하며, 주변 4개 나선팔(W, X, Y, Z)은 16진 4위상 공간에서 회전 편향을 형성한다. 
* 2.25 바닥 경계: 반지름 r(p)는 0으로 소멸하지 않고 2진 압축 항과 3진 복원 항의 평형점인 '바닥 반지름의 2.25배(2.25 r_floor)'에 점근 수렴하며, 이는 대수적 행렬 곱셈 복잡도 하한 지수 omega = 9/4와 구조적 동형성을 이룬다.  
<br>

## 4. 암호학적 정식화 (Taegeuk Dual-Radix Sponge)  
* 512비트 스펀지 상태: Rate r=256, Capacity c=256으로 구성.  
* 이중 GF(2^4) MDS 행렬: 기약다항식 x^4 + x + 1 위의 순환 MDS 행렬 M = circ(1, 2, 4, 9)을 도입해 2라운드 국소 상쇄를 원천 제거.  
* 18라운드 이중 진법 치환 및 코덱: 상수 시간 SWAR 연산과 4라운드 주기의 극성 반전을 수행하며, 해시 다이제스트는 17글자(AI정음 16자 + aje-base27 패리티 1자)로 무손실 인코딩된다.  
<br> 

## 5. 구현 검증  
* Rust 상수 시간 구현 검증:  
   • Precision SAC (25,600회 측정, 0.200초): 평균 비트 변화율 50.0096%, 표준편차 5.0173% 기록 (네이티브 처리 속도 15.77 MB/s).  
   • 차분 공격 확산: 2라운드 만에 최소 해밍 무게(Min HW) 97, 활성 S-Box 59.98개에 도달하여 완전 포화(SATURATED) 상태를 달성하고 9배의 안전성 마진을 확보했다.  
* 통계적 무작위성 검정: NIST SP 800-22 핵심 통계 검정 항목을 모두 통과했다.  
<br> 

## 6. 결론  
1차원 소수 수열의 태극 이중 진법 투영을 통해 2.25(9/4) 바닥 경계의 동역학을 규명하고,이를 GF(2^4) MDS 기반의 안전한 상수 시간 스펀지 해시로 실증하였다.  


## License
Source code is licensed under the MIT License.





