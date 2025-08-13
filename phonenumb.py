import phonenumbers
from phonenumbers import geocoder, carrier, timezone
p1=phonenumbers.parse("+91 7483772856")
print("phone number location")
print(geocoder.description_for_number(p1,"en"))


print("\n Location:")
print(geocoder.description_for_number(p1, "en"))

print("\n Carrier:")
print(carrier.name_for_number(p1, "en"))

print("\n Time Zone:")
print(timezone.time_zones_for_number(p1))

if phonenumbers.is_valid_number(p1):
    print("\nPhone Number is Valid")
else:
    print("\nPhone Number is Invalid")
    
print("\n I GOT YOU BUDDY!!")
