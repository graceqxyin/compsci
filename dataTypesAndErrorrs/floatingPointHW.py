##FLOATING POINT AND BINARY

##Q1 BASE 10 TO BINARY

##5.25
##0 101 . 01
##2^2
##0 010 0101

##15.0625
##0 1111 . 0001
##2^3
##0 011 1110 LOSS OF PRECISION
##--> 15

##-7.6875
##1 111 . 1011
##2^2
##1 010 1110 LOSS OF PRECISION
##--> -7.5

##-5.75
##1 101 . 11
##2^2
##1 010 0111

##BINARY TO BASE 10

##0 001 1111 no bias
##+ 2^1 11.111
##3.875

##1 100 0010 no bias
##- 2^4 10010.
##-18

##1 100 0010 yes bias
##- 2^1 10.010
##-2.25

##0 011 1001 yes bias
##+ 2^0 1.1001
##1.5625

##Q2
##0.1 cannot be converted
##not a power of 2

##precision lost because 8 bit
##cannot hold more digits

##Q3
##two different results will naturally
##have different bit patterns
##one result may have diff bit patterns
##because it may be with bias

##benefit of the implicit 1 of significand
##is that it saves us 1 whole digit
##very valuable for 8-bit

##Q4

##-5.75 --> 1101 0111
##exp part of binary is not exp

##0001 1100 --> 1.5
##0 2^1 11.1 --> 5.5
##implicit 1 was explicitly stated
