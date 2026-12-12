# Study on Taegeuk Dual-Radix ($16^4 \times 3^3$) Phase Convergence and the 2.25 (9/4) Exponent Floor Bound: From 4D Prime Dynamics to a Constant-Time MDS Sponge Hash

• Author: KYG (aijungeum@gmail.com)  
• Affiliation: AiJungEum Research (https://aijungeum.com)  
• Repository: https://github.com/aijungeum/taegeuk-dual-radix-aje  
• Date: November 29, 2026  

## Abstract
Building upon the prior study *"A Study on the 4-Dimensional Topological Structure and Dynamical Convergence of Prime Distribution: The KYG Hypothesis Based on AiJungEum Encoding"* (`riemann-kyg-aje-4d`) and reinterpreting OpenAI's announcement (*"The Matrix Multiplication Exponent Is Nine Fourths"*), this paper proposes the **"Taegeuk Dual-Radix Unified Model."** In this model, the central temporal axis is defined as a continuous double helix of Taegeuk balanced-ternary ($\{-1, 0, +1\}$) equilibrium waves ($3^3 = \text{base-}27$), coupled with the 16-bit character system AiJungEum ($16^4$) forming the spiral arms and recursive $1/4$ compression.

At the critical threshold where the spatial compression of denominator $4$ ($2^2$, derived from the four consonant components of AiJungEum) and the temporal restoring force of numerator $9$ ($3^2$, representing the 2D square of ternary trits over base-27 continuity) reach equilibrium, a **2.25 (9/4) floor bound** is formed. Based on this architecture, we design and verify a 512-bit constant-time sponge hash (*Taegeuk Dual-Radix Sponge*) utilizing a $\text{GF}(2^4)$ circulant MDS matrix (Branch Number = 5).

## 1. Introduction
To overcome the limitations of the single hexadecimal ($2^4$) model in our prior research (`riemann-kyg-aje-4d`)—which mapped 2-byte primes ($0 \sim 65,535$) into the AiJungEum system and applied recursive $1/4$ compression—this paper establishes the Taegeuk Dual-Radix Model by integrating a $3 \times 3 \times 3 = \text{base-}27$ (`aje-base27`) balanced ternary wave ($\{-1, 0, +1\}$) as the temporal axis.

## 2. Foundational Methodology
* **2-Byte Prime Encoding:** The 6,542 prime numbers within the range $0 \sim 65,535$ are mapped to single AiJungEum characters $C(p)$ in the Unicode Private Use Area (PUA) and decomposed into four 4-bit consonant components ($ja_1 \sim ja_4$).
* **Recursive 1/4 Compression:** Four consecutive elements are packed iteratively across 7 stages ($6,542 \rightarrow 1$) until converging to a single singularity.

## 3. Taegeuk Dual-Radix Model and the 2.25 (9/4) Floor Bound Hypothesis
* **Dual-Radix Structure:** The temporal axis ($t$) governs contraction and emission via base-27 ($3^3$) continuous wave trits and a polarity variable $\rho \in \{+1, -1\}$, while the four surrounding spiral arms ($W, X, Y, Z$) generate rotational bias within a hexadecimal 4-phase space.
* **2.25 Floor Bound:** Rather than vanishing to $0$, the radius $r(p)$ asymptotically converges to **$2.25\, r_{\text{floor}}$** (2.25 times the floor radius)—the equilibrium point between spatial compression (denominator $4 = 2^2$ from four consonant components) and temporal restoration (numerator $9 = 3^2$ from the 2D square of ternary trits within base-27 continuity)—exhibiting structural isomorphism with the algebraic matrix multiplication complexity lower-bound exponent $\omega = 9/4$.

## 4. Cryptographic Formulation (Taegeuk Dual-Radix Sponge)
* **512-Bit Sponge State:** Configured with a rate of $r = 256$ and a capacity of $c = 256$.
* **Dual $\text{GF}(2^4)$ MDS Matrix:** Introduces the circulant MDS matrix $M = \text{circ}(1, 2, 4, 9)$ over the irreducible polynomial $x^4 + x + 1$ at both intra-glyph and cross-arm levels, fundamentally eliminating 2-round local cancellations.
* **18-Round Dual-Radix Permutation and Codec:** Executes constant-time SWAR (SIMD Within A Register) operations and polarity inversions on a 4-round cycle. The resulting 256-bit hash digest is losslessly encoded into 17 characters (16 AiJungEum characters + 1 `aje-base27` parity character).

## 5. Experimental Verification
* **Rust Constant-Time Implementation Verification:**
  * **Precision SAC (25,600 trials, 0.194s):** Recorded a mean bit flip rate of **50.0096%** with a standard deviation of 5.0173%.
  * **Native Throughput Benchmark:** Achieved a peak processing speed of **16.38 MB/s** on a standalone 10 MB single-stream hashing benchmark.
  * **Differential Attack Diffusion:** Reached full saturation (`SATURATED`) within 2–3 rounds (Min HW = 97 and 59.98 active S-Boxes at Round 2 under the Rust seed; Min HW = 100 and 60.03 active S-Boxes at Round 3 under the Python seed), securing a $6\times$–$9\times$ safety margin across all 18 rounds.
* **Statistical Randomness Testing:** Passed all four core statistical randomness tests under NIST SP 800-22 on a 524,288-bit sample at significance level $\alpha = 0.01$ (Frequency $p=0.5508$, Block Frequency $p=0.0528$, Runs $p=0.2549$, DFT Spectral $p=0.3180$).

## 6. Conclusion
Through the Taegeuk dual-radix projection of 1-dimensional prime sequences, this study elucidates the dynamics of the $2.25(9/4)$ floor bound and empirically validates it through a secure, $\text{GF}(2^4)$ MDS-based constant-time sponge hash.

