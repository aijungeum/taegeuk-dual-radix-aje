# /// script
# requires-python = ">=3.15"
# dependencies = [
#     "numpy>=2.5.5",
# ]
# ///
import math
import time
from collections import Counter
import numpy as np

from taegeuk_dual_radix_aje import AiJungEumCodec, TaegeukDualRadixSponge


def verify_codec():
    """AI정음(16^4) + Base27(3^3) 인코딩 및 무손실 디코딩 검증"""
    hasher = TaegeukDualRadixSponge(rounds=18)
    sample = b"Taegeuk Dual-Radix Sponge v3 Integrity Check"

    digest, parity = hasher.hash_with_parity(sample)
    aje_str = AiJungEumCodec.encode_digest(digest, parity)
    restored_digest, restored_parity = AiJungEumCodec.decode_digest(aje_str)

    assert digest == restored_digest and parity == restored_parity, "코덱 무손실 복원 실패!"
    print("[1] AI정음 인코딩·디코딩 무결성 검증 [PASS]")
    print(f"  • Hex (64자)    : {digest.hex()}")
    print(f"  • AI정음 (17자) : {aje_str} (압축 및 복원 확인)\n")


def run_differential_analysis(round_list=(1, 2, 3, 4, 6, 18), pairs_per_round: int = 4000):
    """축소 라운드 차분 공격(Differential Cryptanalysis) 확산 및 포화 분석"""
    rng = np.random.default_rng(777)
    input_diffs = (
        (0, 0x01),
        (0, 0x03),
        (0, 0x0F),
        (15, 0x80),
    )

    print("[2] 축소 라운드 차분 공격(Differential Cryptanalysis) 확산 분석 (4,000쌍/라운드)")
    print(f"{'Rounds':<8} | {'Min HW':<8} | {'Avg HW (목표:128)':<17} | {'Active S-Box (64)':<18} | {'Max DP':<10} | {'상태 판정'}")
    print("-" * 86)

    for r_count in round_list:
        hasher = TaegeukDualRadixSponge(rounds=r_count)
        hamming_weights = list()
        active_sboxes_list = list()
        diff_counter = Counter()

        samples_per_diff = pairs_per_round // len(input_diffs)
        for byte_idx, xor_mask in input_diffs:
            for _ in range(samples_per_diff):
                m1 = bytearray(rng.bytes(32))
                m2 = bytearray(m1)
                m2[byte_idx] ^= xor_mask

                y1 = hasher.hash_bytes(bytes(m1))
                y2 = hasher.hash_bytes(bytes(m2))
                dy = bytes(a ^ b for a, b in zip(y1, y2))

                diff_counter[dy] += 1
                hamming_weights.append(sum(b.bit_count() for b in dy))

                active_n = 0
                for b in dy:
                    if (b >> 4) != 0:
                        active_n += 1
                    if (b & 0xF) != 0:
                        active_n += 1
                active_sboxes_list.append(active_n)

        _top_diff, top_count = next(iter(diff_counter.most_common(1)))
        max_dp = top_count / len(hamming_weights)
        min_hw = min(hamming_weights)
        avg_hw = float(np.mean(hamming_weights))
        avg_sb = float(np.mean(active_sboxes_list))
        status = "SATURATED (SAFE)" if (min_hw >= 85 and 125.0 <= avg_hw <= 131.0) else "DIFFUSING"

        print(
            f"{r_count:<8} | "
            f"{min_hw:<8} | "
            f"{avg_hw:<17.2f} | "
            f"{avg_sb:<18.2f} | "
            f"{max_dp:<10.5f} | "
            f"{status}"
        )
    print()


def run_precision_sac_and_nist(trials: int = 25600):
    """정밀 SAC(25,600회) 및 NIST SP 800-22 통계적 무작위성 검정"""
    print(f"[3] 정밀 엄격한 눈사태 효과 (Precision SAC, 총 {trials:,}회 측정)")
    t0 = time.perf_counter()
    hasher = TaegeukDualRadixSponge(rounds=18)
    flip_matrix = np.zeros((256, 256), dtype=np.int64)
    rng = np.random.default_rng(20261129)

    samples_per_bit = max(1, trials // 256)
    bit_outputs = list()

    for in_bit in range(256):
        if in_bit % 32 == 0:
            print(f"  > 진행률: {(in_bit / 256) * 100:5.1f}%", end="\r")
        byte_pos = in_bit // 8
        bit_mask = 1 << (in_bit % 8)

        for _ in range(samples_per_bit):
            msg = bytearray(rng.bytes(32))
            b1 = np.unpackbits(np.frombuffer(hasher.hash_bytes(bytes(msg)), dtype=np.uint8))
            if len(bit_outputs) < 2048:  # 524,288 bits 수집
                bit_outputs.append(b1)

            msg[byte_pos] ^= bit_mask
            b2 = np.unpackbits(np.frombuffer(hasher.hash_bytes(bytes(msg)), dtype=np.uint8))
            flip_matrix[in_bit] += (b1 ^ b2)

    prob_matrix = flip_matrix / float(samples_per_bit)
    elapsed = time.perf_counter() - t0
    theo_std = math.sqrt(0.25 / samples_per_bit) * 100.0

    print(f"  > 진행률: 100.0% ({elapsed:.2f}초 소요)   ")
    print(f"  > 평균 비트 변화율     : {float(np.mean(prob_matrix)) * 100:.4f}% (이론치: 50.0000%)")
    print(f"  > 실측 출력 표준편차   : {float(np.std(prob_matrix)) * 100:.4f}% (이론치: {theo_std:.4f}%)")
    print(f"  > 최대 SAC 편향 (Bias) : {float(np.max(np.abs(prob_matrix - 0.5))):.4f}\n")

    # NIST SP 800-22 핵심 4종 검정
    bit_stream = np.concatenate(bit_outputs)
    n = len(bit_stream)
    print(f"[4] NIST SP 800-22 통계적 무작위성 검정 (샘플: {n:,} bits, α = 0.01)")

    # 1. Monobit
    s_n = int(np.sum(2 * bit_stream.astype(np.int32) - 1))
    p_mono = math.erfc((abs(s_n) / math.sqrt(n)) / math.sqrt(2.0))

    # 2. Block Frequency (M=128)
    m_blk = 128
    n_blk = n // m_blk
    blocks = bit_stream[: n_blk * m_blk].reshape((n_blk, m_blk))
    chi_sq = 4.0 * m_blk * float(np.sum((np.mean(blocks, axis=1) - 0.5) ** 2))
    p_block = 0.5 * math.erfc(((chi_sq - n_blk) / math.sqrt(2.0 * n_blk)) / math.sqrt(2.0))

    # 3. Runs Test
    pi = float(np.mean(bit_stream))
    v_obs = 1 + int(np.sum(bit_stream[:-1] != bit_stream[1:]))
    p_runs = math.erfc(abs(v_obs - 2.0 * n * pi * (1.0 - pi)) / (2.0 * math.sqrt(2.0 * n) * pi * (1.0 - pi)))

    # 4. DFT Spectral Test
    x_seq = 2 * bit_stream.astype(np.float64) - 1.0
    spec = np.abs(np.fft.fft(x_seq))[: n // 2]
    thresh = math.sqrt(math.log(1.0 / 0.05) * n)
    d_stat = (float(np.sum(spec < thresh)) - 0.95 * (n / 2.0)) / math.sqrt(n * 0.95 * 0.05 / 4.0)
    p_dft = math.erfc(abs(d_stat) / math.sqrt(2.0))

    tests = (
        ("1. Frequency (Monobit)", p_mono),
        ("2. Block Frequency (M=128)", p_block),
        ("3. Runs Test", p_runs),
        ("4. DFT (Spectral) Test", p_dft),
    )
    for name, p_val in tests:
        print(f"  > {name:<27}: p-value = {p_val:.4f}  [{'PASS' if p_val >= 0.01 else 'FAIL'}]")


def main():
    print("=========================================================================")
    print(" Taegeuk Dual-Radix Sponge (MDS Matrix 보강) 통합 검증 스위트")
    print("=========================================================================\n")
    verify_codec()
    run_differential_analysis()
    run_precision_sac_and_nist(trials=25600)
    print("\n=========================================================================")


if __name__ == "__main__":
    main()

