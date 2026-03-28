country_code = {
'india' : '0091',
'australia' : '0025',
'nepal' : '00977'
}

print("Country code for india")
print(country_code.get('india','country not present'))
print(country_code.get('japan',"coutnry code not present"))
#super simple code just uses .get and picks info