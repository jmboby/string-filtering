from collections import Counter

log_data = """2023-10-10 13:55:36 web01 192.168.1.10 GET /api/users HTTP/1.1 200 2326
2023-10-10 13:55:37 web01 10.0.0.15 POST /login HTTP/1.1 200 532
2023-10-10 13:55:38 web02 192.168.1.10 GET /dashboard HTTP/1.1 200 4521
2023-10-10 13:55:39 web01 203.0.113.45 GET /api/data HTTP/1.1 404 196
2023-10-10 13:55:40 web03 10.0.0.15 GET /profile HTTP/1.1 200 1024
2023-10-10 13:55:41 web01 198.51.100.22 GET / HTTP/1.1 200 3045
2023-10-10 13:55:42 web02 192.168.1.10 POST /api/submit HTTP/1.1 500 0
2023-10-10 13:55:43 web01 203.0.113.45 GET /static/css/main.css HTTP/1.1 200 1543
2023-10-10 13:55:44 web03 198.51.100.22 GET /about HTTP/1.1 200 2187
2023-10-10 13:55:45 web01 10.0.0.15 GET /logout HTTP/1.1 302 0
2023-10-10 13:55:46 web02 192.168.1.10 GET /api/status HTTP/1.1 200 89
2023-10-10 13:55:47 web01 203.0.113.45 POST /contact HTTP/1.1 200 156
2023-10-10 13:55:48 web03 198.51.100.22 GET /services HTTP/1.1 200 2934
2023-10-10 13:55:49 web01 172.16.0.8 GET /admin HTTP/1.1 403 142
2023-10-10 13:55:50 web02 172.16.0.8 GET /admin/login HTTP/1.1 200 876"""

#print(repr(log_data))

# Create a list of strings, one string for each line
lines = log_data.split('\n')

ips=[]
for line in lines:
    ip = line.split()[3]
    #print(line)
    ips.append(ip)

#print(ips)

count = Counter(ips)
#print(filter)

filter = count.most_common(3)
#print(filter)

for ip, count in filter:
    print(f"{ip} - Requests {count}")