import re
mystr='''Tata Steel Limited is an Indian multinational steel-making company, based in Jamshedpur, Jharkhand and headquartered in Mumbai, Maharashtra. It is a part of the Tata Group. Wikipedia'''
patt=re.compile(r'is')
matches=patt.finditer(mystr)
for match in matches:
    print(match)