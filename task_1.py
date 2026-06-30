time = '1h 45m,360s,25m,30m 120s,2h 60s'

time_lst = time.split(',')
minutes = 0

for t in time_lst:
    times = t.split()
    
    for m in times:
        if 'h' in m:
            minutes += int(m.replace('h', '')) * 60
        elif 'm' in m:
            minutes += int(m.replace('m', ''))
        elif 's' in m:
            minutes += int(m.replace('s', '')) // 60

print(minutes)