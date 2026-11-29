import os
import struct
import hmac
from taegeuk_dual_radix_aje import AiJungEumCodec, TaegeukDualRadixSponge


class DualRadixCipher:
    """Taegeuk Dual-Radix Sponge 기반 스트림 암·복호화 및 AI정음 인코딩 래퍼"""

    def __init__(self, password: str):
        self.hasher = TaegeukDualRadixSponge(rounds=18)
        # 비밀번호를 32바이트(256비트) 마스터 키로 파생
        self.master_key = self.hasher.hash_bytes(b"KEY_DERIVE:" + password.encode("utf-8"))

    def _generate_keystream(self, nonce: bytes, length: int) -> bytes:
        """마스터 키 + 난스(Nonce)로 평문 길이만큼의 난수 키스트림 생성"""
        stream = bytearray()
        counter = 0
        while len(stream) < length:
            counter_bytes = struct.pack(">I", counter)
            block = self.hasher.hash_bytes(self.master_key + nonce + counter_bytes)
            stream.extend(block)
            counter += 1
        return bytes(stream[:length])

    def encrypt_to_aje(self, plaintext: str) -> str:
        """
        평문 문자열 -> 암호화(XOR 키스트림 + 무결성 태그) -> AI정음(16^4) 문자열 출력
        패킷 구조: [16바이트 Nonce] + [암호문 바이트] + [16바이트 인증 태그(MAC)]
        """
        pt_bytes = plaintext.encode("utf-8")
        nonce = os.urandom(16)  # 매번 다른 암호문이 나오도록 하는 128비트 일회용 난수

        # 키스트림 생성 및 평문 암호화
        keystream = self._generate_keystream(nonce, len(pt_bytes))
        ciphertext = bytes(p ^ k for p, k in zip(pt_bytes, keystream))

        # 데이터 변조 및 비밀번호 오류 검증용 16바이트 인증 태그(MAC) 생성
        mac_full = self.hasher.hash_bytes(self.master_key + b"AUTH:" + nonce + ciphertext)
        auth_tag = mac_full[:16]

        # 전체 패킷 조립 (2바이트 단위 정렬을 위해 홀수 길이면 패딩 플래그 1바이트 추가)
        raw_packet = bytearray(nonce + ciphertext + auth_tag)
        if len(raw_packet) % 2 == 1:
            raw_packet.append(0x01)  # 1바이트 패딩됨 표시
        else:
            raw_packet.extend(b"\x00\x00")  # 패딩 없음 표시 (항상 짝수 바이트 유지)

        # 바이트 패킷을 AI정음(16^4) + Base27(3^3) 유니코드 문자열로 인코딩
        u16_words = struct.unpack(f">{len(raw_packet) // 2}H", raw_packet)
        aje_encoded = "".join(AiJungEumCodec.encode_u16(w) for w in u16_words)
        parity_char = AiJungEumCodec.encode_base27(len(pt_bytes))

        return aje_encoded + parity_char

    def decrypt_from_aje(self, aje_ciphertext: str) -> str:
        """AI정음 암호문을 디코딩하여 비밀번호 검증 후 원본 평문으로 복호화"""
        # AI정음 문자열을 원본 바이트 패킷으로 디코딩
        body_chars = aje_ciphertext[:-1]
        _parity = AiJungEumCodec.decode_base27(aje_ciphertext[-1])

        u16_words = [AiJungEumCodec.decode_u16(ch) for ch in body_chars]
        raw_packet = bytearray(struct.pack(f">{len(u16_words)}H", *u16_words))

        # 패딩 제거
        if raw_packet[-1] == 0x01:
            raw_packet = raw_packet[:-1]
        else:
            raw_packet = raw_packet[:-2]

        if len(raw_packet) < 32:
            raise ValueError("손상된 암호문 패킷입니다.")

        # Nonce(16B), 암호문, 인증 태그(16B) 분리
        nonce = bytes(raw_packet[:16])
        auth_tag = bytes(raw_packet[-16:])
        ciphertext = bytes(raw_packet[16:-16])

        # 비밀번호 및 무결성 태그 검증 (타이밍 공격 방지 상수 시간 비교)
        expected_mac = self.hasher.hash_bytes(self.master_key + b"AUTH:" + nonce + ciphertext)[:16]
        if not hmac.compare_digest(auth_tag, expected_mac):
            raise ValueError("복호화 실패: 비밀번호가 틀렸거나 암호문이 변조되었습니다!")

        # 키스트림 재생성 및 평문 복호화
        keystream = self._generate_keystream(nonce, len(ciphertext))
        pt_bytes = bytes(c ^ k for c, k in zip(ciphertext, keystream))
        return pt_bytes.decode("utf-8")


# ==========================================
# 실행 데모 ("hello" 평문 + 비밀번호 설정)
# ==========================================
def main():
    plaintext = "hello"
    password = "my_secret_password_2026"
    wrong_password = "wrong_password_1234"

    print("=========================================================")
    print(" Taegeuk Dual-Radix Sponge v3 & AI정음 암·복호화 데모")
    print("=========================================================")
    print(f"• 원본 평문     : '{plaintext}'")
    print(f"• 설정 비밀번호 : '{password}'\n")

    # 1. 암호화 (평문 -> AI정음 문자열)
    cipher = DualRadixCipher(password)
    encrypted_aje = cipher.encrypt_to_aje(plaintext)
    print(f" [암호화 완료]")
    print(f"• AI정음 암호문 : {encrypted_aje}")
    print(f"• 암호문 길이   : {len(encrypted_aje)}글자 (Nonce + 암호문 + 무결성 태그 포함)\n")

    # 2. 올바른 비밀번호로 복호화
    decrypted_text = cipher.decrypt_from_aje(encrypted_aje)
    print(f" [올바른 비밀번호로 복호화]")
    print(f"• 복호화 결과   : '{decrypted_text}' (원본 일치: {plaintext == decrypted_text})\n")

    # 3. 틀린 비밀번호로 복호화 시도 (보안 차단 테스트)
    print(f" [틀린 비밀번호('{wrong_password}')로 복호화 시도]")
    wrong_cipher = DualRadixCipher(wrong_password)
    try:
        wrong_cipher.decrypt_from_aje(encrypted_aje)
    except ValueError as e:
        print(f"• 보안 차단 성공: {e}")
    print("=========================================================")


if __name__ == "__main__":
    main()


