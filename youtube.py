import urllib.request
import re

html=urllib.request.urlopen("https://www.youtube.com/results?search_query=karpoor+gauram+mantra")
#print(html.read().decode())

video_ids=re.findall(r"watch\?v=(\S{11})",html.read().decode())
print("https://www.youtube.com/results?search_query=karpoor+gauram+mantra"+video_ids[0])