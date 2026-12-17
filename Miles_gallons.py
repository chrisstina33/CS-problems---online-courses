american_mile=1609.344 #metres
american_gallon=3.785411784 #liters
def liters_100km_to_miles_gallon(liters):
    #cati km are 1609.344 metri? R: 1609.344/1000=1.609344 km => 1 mile are 1.609344 km
    miles=100/american_mile/1000
    gallon=liters/american_gallon
    return miles/gallon

def miles_gallon_to_liters_100km(miles):
    km=miles*(american_mile/1000)
    liters=american_gallon
    return (liters/km)*100

print(liters_100km_to_miles_gallon(3.9))
print(liters_100km_to_miles_gallon(7.5))
print(liters_100km_to_miles_gallon(10.))
print(miles_gallon_to_liters_100km(60.3))
print(miles_gallon_to_liters_100km(31.4))
print(miles_gallon_to_liters_100km(23.5))

