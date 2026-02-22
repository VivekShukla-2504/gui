import phonenumbers
from test import number

from phonenumbers import geocoder
pepnumber=phonenumbers.parse(number)
yourlocation=geocoder.description_for_number(pepnumber,"en")
print(yourlocation)

### get service provider
from phonenumbers import carrier
service_provider=phonenumbers.parse(number)
print(carrier.name_for_number(service_provider,"en"))


from opencage.geocoder import OpencageGeocode
key='d367bd171cec4402b4bcbd6e1b6aff04'
geocoder=OpencageGeocode(key)

query=str(yourlocation)
results=geocoder.geocode(query)
#print(results)#
lat=results[0]['geometry']['lat']
lng=results[0]['geometry']['lng']
print(lat,lng)

