import hmac
import hashlib

secret_key = b"mysecretkey"

message = input("Enter the message: ").encode()


mac = hmac.new(secret_key, message, hashlib.sha256).hexdigest()

print("\nGenerated MAC (HMAC-SHA256):")
print(mac)



print("\n----- Verify Message -----")
received_message = input("Enter the received message: ").encode()
received_mac = input("Enter the received MAC: ")


new_mac = hmac.new(secret_key, received_message, hashlib.sha256).hexdigest()


if hmac.compare_digest(received_mac, new_mac):
    print("\nMessage Verified Successfully!")
    print("Integrity and Authenticity are Maintained.")
else:
    print("\nVerification Failed!")
    print("Message has been Modified or Incorrect MAC.")