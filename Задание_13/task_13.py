from ipaddress import ip_network
# net = ip_network('95.106.135.150/255.255.255.0',0)
# for ip in net:
#     print(ip)

# c = []
# net = ip_network('146.180.173.153/255.192.0.0',0)
# for ip in net:
#     c.append(ip)
# print(c[0],'адрес сети')
# print(c[1],'наименьший')
# print(c[-2],'наибольший')
# print(c[-1],'широковещательный')

# net = ip_network('146.180.173.153/255.192.0.0',0)
# print(list(net.hosts())[-1], 'наибольший')
# print(list(net.hosts())[0], 'наименьший')
#
# print(len(list(net.hosts())), 'СКОЛЬКО ВСЕГО АЙПИ АДРЕСОВ')


# k = 0
# net = ip_network('172.16.160.0/255.255.240.0',0)
# for ip in net:
#     if bin(int(ip))[2:].zfill(32).count('1') % 2 == 0:
#         k = k + 1
# print(k)

# k = 0
# net = ip_network('172.16.160.0/255.255.240.0',0)
# for ip in net:
#     bin_ip = f'{ip:b}'
#     if bin_ip.count('1') % 2 == 0:
#         k = k + 1
# print(k)

# k = 0
# net = ip_network('172.16.160.0/255.255.240.0',0)
# for ip in net:
#     bin_ip = f'{int(ip):032b}'
#     if bin_ip.count('1') % 2 == 0:
#         k = k + 1
# print(k)

# for mask in range(9,31):
#     net = ip_network(f'84.23.84.23/{mask}',0)
#     if str(net.network_address) == '84.23.84.0':
#         print(net.netmask)


for mask in range(5,31):
    net = ip_network(f'192.168.1.160/{mask}',0)
    if str(net.network_address) == '192.168.1.0':
        print(net.netmask)
