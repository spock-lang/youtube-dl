from __future__ import unicode_literals

import unittest

from youtube_dl.aes import (
    BLOCK_SIZE_BYTES,
    aes_cbc_decrypt,
    aes_cbc_encrypt,
    aes_decrypt,
    aes_ecb_encrypt,
    key_expansion,
    pkcs7_padding,
)


def pkcs7_unpad(data):
    if not data or len(data) % BLOCK_SIZE_BYTES != 0:
        raise ValueError("Invalid padded length")
    pad = data[-1]
    if pad < 1 or pad > BLOCK_SIZE_BYTES or data[-pad:] != [pad] * pad:
        raise ValueError("Invalid PKCS#7 padding")
    return data[:-pad]


class TestAESPKCS7Padding(unittest.TestCase):
    def setUp(self):
        self.key = list(range(16))
        self.iv = list(range(16, 32))

    def test_cbc_encrypt_block_aligned_and_empty_inputs_emit_pkcs7_padding(self):
        for length in (0, 1, 15, 16, 17, 31, 32, 48):
            pt = [i % 256 for i in range(length)]
            ct = aes_cbc_encrypt(pt, self.key, self.iv)
            expected_len = ((length // BLOCK_SIZE_BYTES) + 1) * BLOCK_SIZE_BYTES
            self.assertEqual(len(ct), expected_len)
            decrypted = aes_cbc_decrypt(ct, self.key, self.iv)
            self.assertEqual(decrypted, pkcs7_padding(pt))
            self.assertEqual(pkcs7_unpad(decrypted), pt)

    def test_ecb_encrypt_block_aligned_and_empty_inputs_emit_pkcs7_padding(self):
        expanded = key_expansion(self.key)
        for length in (0, 1, 15, 16, 17, 32):
            pt = [i % 256 for i in range(length)]
            ct = aes_ecb_encrypt(pt, self.key)
            expected_len = ((length // BLOCK_SIZE_BYTES) + 1) * BLOCK_SIZE_BYTES
            self.assertEqual(len(ct), expected_len)
            decrypted = []
            for i in range(0, len(ct), BLOCK_SIZE_BYTES):
                decrypted += aes_decrypt(ct[i:i + BLOCK_SIZE_BYTES], expanded)
            self.assertEqual(decrypted, pkcs7_padding(pt))
            self.assertEqual(pkcs7_unpad(decrypted), pt)


if __name__ == "__main__":
    unittest.main()
