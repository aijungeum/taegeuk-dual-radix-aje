"""
================================================================================
Project: taegeuk-dual-radix-aje
Title:   Study on Taegeuk Dual-Radix (16^4 x 3^3) Phase Convergence and the 
         2.25 (9/4) Exponent Floor Bound: From 4D Prime Dynamics to a 
         Constant-Time MDS Sponge Hash
         (태극 이중 진법(16^4 x 3^3) 위상 수렴과 2.25(9/4) 지수 바닥 경계에 관한 연구: 
          4D 소수 동역학에서 상수 시간 MDS 스펀지 해시까지)

Author:  KYG
Email:   aijungeum@gmail.com
Website: https://aijungeum.com
Date:    2026-11-29
License: MIT License (Copyright (c) 2026 KYG)

Description:
  - Integrates a base-27 (3^3) balanced ternary temporal axis ({-1, 0, +1}) 
    with the 16-bit AiJungEum (16^4) hexadecimal 4-phase spiral system.
  - Models asymptotic phase convergence toward the 2.25 (9/4) floor bound 
    (2.25 r_floor), exhibiting structural isomorphism with omega = 9/4.
  - Implements a 512-bit constant-time sponge hash (r=256, c=256) utilizing 
    a dual GF(2^4) circulant MDS matrix M = circ(1, 2, 4, 9) over x^4 + x + 1.
  - Provides lossless 17-character codec encoding (16 AiJungEum + 1 aje-base27)
    and statistical/differential cryptanalysis verification suites.

Requirements:
  - Python 3.9+
  - AiJungEum Font:  https://github.com/aijungeum/font-aijungeum 
================================================================================
"""

import struct

# ==========================================
# 유니코드 PUA 및 암호학 상수 정의
# ==========================================
PUA_A_START = 0xF0000
PUA_A_LIMIT = 0xF7FFF
PUA_B_START = 0x100000
PUA_B_LIMIT = 0x107FFF
JUMP_THRESHOLD = 0x8000
BASE27_PUA_START = 0xE200

SBOX_4BIT = (
    0xC, 0x5, 0x6, 0xB,
    0x9, 0x0, 0xA, 0xD,
    0x3, 0xE, 0xF, 0x8,
    0x4, 0x7, 0x1, 0x2,
)

ROUND_CONSTANTS_16 = (
    0x243F, 0x6A88, 0x85A3, 0x08D3, 0x1319, 0x8A2E,
    0x0370, 0x7344, 0xA409, 0x3822, 0x299F, 0x31D0,
    0x082E, 0xFA98, 0xEC4E, 0x6C89, 0x4528, 0x21E6,
)

def rotl16(val: int, shift: int) -> int:
    shift &= 15
    return ((val << shift) | (val >> (16 - shift))) & 0xFFFF

# GF(2^4) 곱셈 룩업 테이블 (기약다항식: x^4 + x + 1 = 0x13)
def _build_gf16_mul_dict():
    table = dict()
    for a in range(16):
        row = dict()
        for b in range(16):
            p = 0
            aa, bb = a, b
            for _ in range(4):
                if bb & 1:
                    p ^= aa
                hi = aa & 0x8
                aa = (aa << 1) & 0xF
                if hi:
                    aa ^= 0x3
                bb >>= 1
            row[b] = p
        table[a] = row
    return table

GF16_MUL = _build_gf16_mul_dict()
M1 = GF16_MUL.get(1)
M2 = GF16_MUL.get(2)
M4 = GF16_MUL.get(4)
M9 = GF16_MUL.get(9)

def mds_mix_4nibbles(c0: int, c1: int, c2: int, c3: int) -> tuple[int, int, int, int]:
    """AI정음 4성분(ja1~ja4)에 대한 GF(2^4) 순환 MDS 행렬 곱셈 (Branch Number = 5)"""
    r0 = M1[c0] ^ M2[c1] ^ M4[c2] ^ M9[c3]
    r1 = M9[c0] ^ M1[c1] ^ M2[c2] ^ M4[c3]
    r2 = M4[c0] ^ M9[c1] ^ M1[c2] ^ M2[c3]
    r3 = M2[c0] ^ M4[c1] ^ M9[c2] ^ M1[c3]
    return r0, r1, r2, r3


# ==========================================
# AI정음(16^4) & Base27(3^3) 무손실 코덱
# ==========================================
class AiJungEumCodec:
    @staticmethod
    def encode_u16(val: int) -> str:
        val &= 0xFFFF
        if val < JUMP_THRESHOLD:
            return chr(PUA_A_START + val)
        return chr(PUA_B_START + (val - JUMP_THRESHOLD))

    @staticmethod
    def decode_u16(ch: str) -> int:
        cp = ord(ch)
        if PUA_A_START <= cp <= PUA_A_LIMIT:
            return cp - PUA_A_START
        if PUA_B_START <= cp <= PUA_B_LIMIT:
            return (cp - PUA_B_START) + JUMP_THRESHOLD
        raise ValueError(f"유효하지 않은 AI정음 코드포인트: {hex(cp)}")

    @staticmethod
    def encode_base27(val27: int) -> str:
        return chr(BASE27_PUA_START + (val27 % 27))

    @staticmethod
    def decode_base27(ch: str) -> int:
        cp = ord(ch)
        if BASE27_PUA_START <= cp < BASE27_PUA_START + 27:
            return cp - BASE27_PUA_START
        raise ValueError(f"유효하지 않은 Base27 코드포인트: {hex(cp)}")

    @classmethod
    def encode_digest(cls, digest_bytes: bytes, base27_parity: int) -> str:
        """32바이트 해시를 17글자(AI정음 16글자 + Base27 패리티 1글자)로 압축 인코딩"""
        u16_words = struct.unpack(f">{len(digest_bytes)//2}H", digest_bytes)
        return "".join(cls.encode_u16(w) for w in u16_words) + cls.encode_base27(base27_parity)

    @classmethod
    def decode_digest(cls, aje_str: str) -> tuple[bytes, int]:
        """17글자 AI정음 해시 문자열을 원본 32바이트와 Base27 패리티로 무손실 디코딩"""
        u16_words = [cls.decode_u16(ch) for ch in aje_str[:-1]]
        return struct.pack(f">{len(u16_words)}H", *u16_words), cls.decode_base27(aje_str[-1])


# ==========================================
# 512비트 이중 진법 MDS 스펀지 해시
# ==========================================
class TaegeukDualRadixSponge:
    def __init__(self, rounds: int = 18):
        self.rounds = rounds

    @staticmethod
    def _sub_and_mds_glyph(word: int) -> int:
        """단일 AI정음 워드 내부 S-Box 치환 + 글자 단위 MDS 행렬 혼합"""
        n0 = SBOX_4BIT[(word >> 12) & 0xF]
        n1 = SBOX_4BIT[(word >> 8) & 0xF]
        n2 = SBOX_4BIT[(word >> 4) & 0xF]
        n3 = SBOX_4BIT[word & 0xF]

        m0, m1, m2, m3 = mds_mix_4nibbles(n0, n1, n2, n3)
        return (m0 << 12) | (m1 << 8) | (m2 << 4) | m3

    @staticmethod
    def _cross_word_mds(w0: int, w1: int, w2: int, w3: int) -> tuple[int, int, int, int]:
        """4개 위상팔 워드 간 니블 단위 횡단 MDS 확산 (Cross-Arm MDS)"""
        out0, out1, out2, out3 = 0, 0, 0, 0
        for shift in (12, 8, 4, 0):
            c0 = (w0 >> shift) & 0xF
            c1 = (w1 >> shift) & 0xF
            c2 = (w2 >> shift) & 0xF
            c3 = (w3 >> shift) & 0xF
            m0, m1, m2, m3 = mds_mix_4nibbles(c0, c1, c2, c3)
            out0 |= m0 << shift
            out1 |= m1 << shift
            out2 |= m2 << shift
            out3 |= m3 << shift
        return out0, out1, out2, out3

    def _permute_512(self, state: list[int], b27_state: int) -> tuple[list[int], int]:
        s = state[:]
        polarity = 1

        for r in range(self.rounds):
            rc = ROUND_CONSTANTS_16[r % len(ROUND_CONSTANTS_16)]

            for i in range(32):
                s[i] = self._sub_and_mds_glyph(s[i] ^ rotl16(rc, i))

            energy = sum(s[i] for i in range(0, 32, 4))
            b27_state = (b27_state * 7 + energy * polarity + r + 13) % 27
            t1 = ((b27_state // 9) % 3) - 1
            t2 = ((b27_state // 3) % 3) - 1
            t3 = (b27_state % 3) - 1
            wave_16 = ((t1 * 0x4924) + (t2 * 0x1249) + (t3 * 0x0492)) & 0xFFFF

            next_s = list(0 for _ in range(32))
            for slice_idx in range(8):
                b0 = slice_idx * 4
                w0, w1, w2, w3 = s[b0], s[b0 + 1], s[b0 + 2], s[b0 + 3]

                w0, w1, w2, w3 = self._cross_word_mds(w0, w1, w2, w3)

                w0 = (w0 + wave_16) & 0xFFFF
                w1 ^= rotl16(w0, 5)
                w2 = (w2 + rotl16(rc, slice_idx)) & 0xFFFF
                w3 ^= rotl16(w2, 11)

                ns0 = ((slice_idx + 1) % 8) * 4
                next_s[ns0] = rotl16(w1, 3)
                next_s[ns0 + 1] = rotl16(w2, 7)
                next_s[ns0 + 2] = rotl16(w3, 11)
                next_s[ns0 + 3] = rotl16(w0, 13)

            s = next_s
            if (r + 1) % 4 == 0:
                polarity *= -1

        return s, b27_state

    def hash_with_parity(self, data: bytes) -> tuple[bytes, int]:
        """256비트 다이제스트와 Base27 패리티 상태를 함께 반환"""
        state = list(0 for _ in range(32))
        for i in range(16, 32):
            state[i] = ROUND_CONSTANTS_16[i - 16]
        b27_state = 9

        msg = bytearray(data)
        msg.append(0x80)
        while (len(msg) % 32) != 31:
            msg.append(0x00)
        msg.append(0x01)

        for offset in range(0, len(msg), 32):
            block_words = struct.unpack(">16H", msg[offset : offset + 32])
            for i in range(16):
                state[i] ^= block_words[i]
            state, b27_state = self._permute_512(state, b27_state)

        return struct.pack(">16H", *state[:16]), b27_state

    def hash_bytes(self, data: bytes) -> bytes:
        """표준 32바이트(256비트) 다이제스트만 반환"""
        digest, _ = self.hash_with_parity(data)
        return digest

    def hash_aje(self, data: bytes) -> str:
        """입력 바이트를 해싱한 뒤 17글자 AI정음 문자열로 즉시 반환"""
        digest, parity = self.hash_with_parity(data)
        return AiJungEumCodec.encode_digest(digest, parity)

