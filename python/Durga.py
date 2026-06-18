# decimal to binary
a = bin(16)
print("decimal to binary  = ",a)

# decimal to octa
b = oct(10)
print("Convert decimal to octa = ", b)

#decimal to hexa
c = hex(100)
print("Convert decimal to hexa = ", c) 

# bin to decimal
bin_num = "1111"
decimal = int(bin_num, 2) # int(bin_num, 2) tells Python to treat bin_num as a base-2 (binary) number. (1 x 2^3 + 1 x 2^2 + 1 x 2^1 + 1 x 2^0 = 8 + 4 + 2 + 1 = 15)
print("binary to decimal = ", decimal)

# hexa to decimal 
hexa = "FF"
hexa_decimal = int(hexa, 16)
print("hexa to decimal = ", hexa_decimal)

#octa to decimal 
octa = "050"
octa_decimal = int(octa, 8)
print("Octa to decimal = ", octa_decimal)

#hexa to binary
hexa_val = bin(0xFF)
print("Hexa to binary = ", hexa_val)

