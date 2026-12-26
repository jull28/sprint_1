stroka='1h 45m,360s,25m,30m 120s,2h 60s'
value= stroka.replace(',', ' ').split(' ')

count=0

for i in value:
    if 'h' in i:
        count+=int(i.replace('h',''))*60
    elif 'm' in i:
        count+=int(i.replace('m',''))
    elif 's' in i:
        count+=int(i.replace('s',''))//60

print(f'{count}m')