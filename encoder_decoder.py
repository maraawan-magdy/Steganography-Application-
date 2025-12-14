

# Simple Image Steganography Application (BMP Only)



def hide_text_in_image():

    print("\n--- HIDE MESSAGE MODE ---")

    input_image = input("Enter input BMP image name: ")
    output_image = input("Enter output image name: ")

    # I added .upper() to make the users can type 'm' or 'M'
    choice = input("Enter message manually (M) or from file (F): ").upper()

    if choice == "M":
        secret_text = input("Enter secret message: ")

    elif choice == "F":
        text_file = input("Enter text file name: ")
        try:
            f = open(text_file, "r")
            secret_text = f.read()
            f.close()
        except:
            print("Error: Text file not found.")
            return
    else:
        print("Error: Invalid choice.")
        return

    #  Check if message is empty 
    if secret_text == "":
        print("Error: Message is empty.")
        return

    #  Try to open and read the image file
    try:
        img = open(input_image, "rb")
        image_bytes = bytearray(img.read())
        img.close()
    except:
        print("Error: Image file not found.")
        return

    #  BMP files start with 'BM' (which is 66 and 77 in ASCII)
    #  Here I check this to make sure it's actually a BMP file
    if len(image_bytes) < 54 or image_bytes[0] != 66 or image_bytes[1] != 77:
        print("Error: Not a valid BMP file.")
        return

    # Convert each character to 8-bit binary
    # Example: 'A' (ASCII 65) becomes '01000001'
    binary_message = ""

    for char in secret_text:
        ascii_value = ord(char)
        # Only support basic ASCII characters (0-127)
        if ascii_value > 127:
            print("Error: Unsupported character detected.")
            return
        binary_message += format(ascii_value, "08b")

    # Add null terminator so decoder knows where message ends
    binary_message += "00000000"

     # Calculate how many characters can fit in this image
    available_bytes = len(image_bytes) - 54         # 54 is the BMP header size
    max_chars = available_bytes // 8           # Each character needs 8 bits


     #   Show capacity info  helped me during testing
    print("\nImage capacity:", max_chars, "characters")
    print("Message length:", len(secret_text), "characters")

     #  Check if message fits
    if len(binary_message) > available_bytes:
        print("Error: The essage is too long for this image.")
        return

     # Hide the message by modifying the least significant bit (LSB)
    # BMP stores pixels as Blue, Green, Red bytes
    # I modify one byte at a time starting after the header
    index = 54   # Start after BMP header



        #  I use bitwise AND with 254 (11111110) to clear the last bit
        #  Then OR with the new bit value to set it
        #  This only changes the pixel color by +/- 1 which is invisible
    for bit in binary_message:
        image_bytes[index] = (image_bytes[index] & 254) | int(bit)
        index += 1

    #  Save the modified image
    try:
        out = open(output_image, "wb")
        out.write(image_bytes)
        out.close()
    except:
        print("Error: Could not write output image.")
        return

    print("Message hidden successfully.\n")


def decode_text_from_image():

    print("\n--- DECODE MESSAGE MODE ---")

    image_name = input("Enter stego image name: ")

    # Read the image file
    try:
        img = open(image_name, "rb")
        image_bytes = img.read()
        img.close()
    except:
        print("Error: Image file not found.")
        return

    # Ensure that it's a BMP file (same as encoding)
    if len(image_bytes) < 54 or image_bytes[0] != 66 or image_bytes[1] != 77:
        print("Error: Not a valid BMP file.")
        return

    bits = ""
    message = ""
    index = 54         # Skip BMP header
    # Extract the LSB from each byte
    # Keep going until we find the null terminator (00000000)
    while index < len(image_bytes):
        bits += str(image_bytes[index] & 1)          # Get the last bit using AND with 1


            # When we collect 8 bits, convert to a character
        if len(bits) == 8:                
            if bits == "00000000":           # Stop if we found the end marker
                break
             # Convert 8 bits to ASCII character
            message += chr(int(bits, 2))
            bits = ""      # Reset for next character
        index += 1


    # Display result
    if message == "":
        print("No hidden message found.")
    else:
        print("\nHidden message:")
        print(message)
        print()


# Terminal Menue
# I added this so users can encode/decode multiple times without restarting

while True:
    print("\n=================================")
    print(" Simple Steganography Application ")
    print("=================================")
    print("1 - Hide Message")
    print("2 - Decode Message")
    print("3 - Exit")  

    choice = input("Choose an option: ")
    
    if choice == "1":
        hide_text_in_image()
    elif choice == "2":
        decode_text_from_image()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid option selected.")