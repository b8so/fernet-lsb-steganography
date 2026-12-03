# Libraries: pip install Pillow stepic cryptography
from cryptography.fernet import Fernet
from PIL import Image
import stepic
import os


# 1. Key Management: Create or Load the key
def get_or_create_key():
    key_name = "secret_access.key"
    if not os.path.exists(key_name):
        # Generate new key and save it
        new_key = Fernet.generate_key()
        with open(key_name, "wb") as f:
            f.write(new_key)
        print(f"Done: Created a new key file ({key_name})")

    return open(key_name, "rb").read()


# 2. Hide Encrypted Message in Image
def hide_message(image_in, message_text, image_out):
    # Get the key and encrypt the text
    key = get_or_create_key()
    cipher = Fernet(key)
    encrypted_bytes = cipher.encrypt(message_text.encode())

    # Open image and hide data
    with Image.open(image_in) as img:
        img = img.convert('RGB')
        stego_img = stepic.encode(img, encrypted_bytes)
        stego_img.save(image_out)
    print(f"Done: Message is now hidden inside '{image_out}'")


# 3. Extract and Decrypt from Image
def extract_message(image_path):
    # Load the key from the file
    key = get_or_create_key()
    cipher = Fernet(key)

    # Extract hidden bytes from image pixels
    with Image.open(image_path) as img:
        hidden_payload = stepic.decode(img)

    # Decrypt bytes back to string
    return cipher.decrypt(hidden_payload).decode()


if __name__ == "__main__":
    original_photo = "input.png"  # Make sure this file is in your folder
    output_photo = "stego_output.png"
    secret_text = "CSC489 project"

    # Check if the input image exists
    if os.path.exists(original_photo):
        print("Step 1: Encrypting and Hiding")
        hide_message(original_photo, secret_text, output_photo)


        # Wait for user input to continue
        input("Press Enter to extract and decrypt the secret message from the image...")

        print("\nStep 2: Extraction and Decryption")
        try:
            recovered = extract_message(output_photo)
            print(f"Success The recovered text is: {recovered}")
        except Exception as e:
            print(f"Error during decryption: {e}")

    else:
        print(f"Error: Please put an image named '{original_photo}' in the folder first.")
