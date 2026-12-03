# Fernet + LSB Steganography

An educational Python tool that combines symmetric encryption and image steganography: a text message is first encrypted with Fernet, then the ciphertext is hidden in the pixels of a PNG image. Built as a two-person university project (CSC 489, King Saud University, 2026).

## How it works
1. **Key management:** a Fernet key is created on first use and saved to `secret_access.key`; later runs load the same key.
2. **Encrypt:** the message is encrypted with Fernet (AES-128-CBC with an HMAC-SHA256 authentication tag).
3. **Hide:** the encrypted bytes are embedded in the least significant bits of the image pixels with `stepic`, and the result is saved as a new PNG.
4. **Extract:** the hidden bytes are read back from the image and decrypted with the same key. If the payload was changed, decryption fails because the HMAC check does not pass.

## Requirements
Python 3, `Pillow`, `stepic`, `cryptography`.

```bash
pip install -r requirements.txt
```

## Run
1. Put a PNG image named `input.png` next to `Project.py` (any image works; it is not included in this repository).
2. Run `python Project.py`.
3. The script hides the sample text "CSC489 project" in `stego_output.png`. Press Enter to extract and decrypt it.

The first run creates `secret_access.key`. Keep this file private: it is listed in `.gitignore` and should never be committed.

## Limitations
- This is a learning project, not a production secure-messaging tool.
- LSB embedding is a well-known technique and can be detected with steganalysis tools; the security of the message comes from the encryption, not from the hiding.
- The key is stored as a plain file next to the script. Anyone with the key file and the image can read the message.
- The stego image must stay lossless (PNG). Re-saving it as JPEG, resizing it or compressing it destroys the hidden data.
- Capacity is limited by the image size.
- If `secret_access.key` is missing or replaced, extraction fails with a decryption error.

## Files
- `Project.py`: encryption, embedding and extraction logic.
- `requirements.txt`: Python dependencies.
- `.gitignore`: keeps the key and generated image out of the repository.
