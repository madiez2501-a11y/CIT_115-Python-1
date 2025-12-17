#Author: Michael Diez
#Inter Planetary Weights

Mercury_gf = 0.38
Venus_gf = 0.91
Moon_gf = 0.165
Mars_gf = 0.38
Jupiter_gf = 2.34
Saturn_gf = 0.93
Uranus_gf = 0.92
Neptune_gf = 1.12
Pluto_gf = 0.066

name = input('What is your name:')
Earth_Weight = float(input("How much do you weigh:"))


print("Hello,",name,",here are your weights on different planets in our solar system!")

fMercury = Earth_Weight * Mercury_gf
fVenus = Earth_Weight * Venus_gf
fMoon = Earth_Weight * Moon_gf
fMars = Earth_Weight * Mars_gf
fJupiter = Earth_Weight * Jupiter_gf
fSaturn = Earth_Weight * Saturn_gf
fUranus = Earth_Weight * Uranus_gf
fNeptune = Earth_Weight * Neptune_gf
fPluto = Earth_Weight * Pluto_gf

print("{:10.2f}".format(fMercury))
print("{:10.2f}".format(fVenus))
print("{:10.2f}".format(fMoon))
print("{:10.2f}".format(fMars))
print("{:10.2f}".format(fJupiter))
print("{:10.2f}".format(fSaturn))
print("{:10.2f}".format(fUranus))
print("{:10.2f}".format(fNeptune))
print("{:10.2f}".format(fPluto))
